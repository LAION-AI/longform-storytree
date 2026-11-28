#!/usr/bin/env python3
"""Build Chunk 5 (Beats 41-52) for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 4 checkpoint (beat_count == 40,
running build_chunk_04.py first if needed), validates every beat with
validate_beat() (asserting 0 errors, 0 warnings, 350-500 visible words, and
>=80% dialogue discipline), folds all inline W/M/N state changes and conditional
triggers, appends a crisp ~120-word chronicle entry to engine.arc_summaries,
and exports:
  - world_state.json (52 cumulative beats)
  - beats.jsonl (52 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 52 beats, zero em-dashes)
  - benchmark_qa.jsonl (185+ multi-hop, trigger-collision, and Beat 1-16 callback QA items)
  - chunk_06_handoff.md (Season 1 Finale handoff pack for Beats 53-64)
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
CHUNK4_SCRIPT = OUT_DIR / "build_chunk_04.py"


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


def ensure_chunk_04_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-40 Chunk 4 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 40:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 4 checkpoint (Beats 1-40) first...")
        subprocess.run([sys.executable, str(CHUNK4_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 40, f"Expected Chunk 4 checkpoint at beat_count==40, got {engine.beat_count}"
    return engine


def build_chunk_05_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 41-44: Alley repair & Beat 4/11 callbacks, Equity lighter archive & Billing Lock, Nadia tape collision, Halvorsen Row Six."""

    # =========================================================================
    # BEAT 41: Sat Nov 14, 2026 - 19:15:00Z (+2 hours 5 minutes)
    # Stage-door alley 45 minutes before Saturday evening preview.
    # Rafael owns his Friday early step to Simone; distant callbacks to Beat 4
    # (11:08 PM freight elevator lighter wager) and Beat 11 (fluorescent run).
    # Simone keeps trg_offstage_parity_vow strictly locked toward Julian.
    # =========================================================================
    p41 = (
        "I jump forward two hours and five minutes to Saturday evening at 7:15 PM in the brick stage-door "
        "alley of St. Mark Repertory, forty-five minutes before evening curtain. Finding Rafael and Simone "
        "finishing a quiet exchange beside the steel delivery rail with Daniel leaning near the callboard door, "
        "I stop six paces back without stepping into Simone's space and hold up a single typed legal memo "
        "for Daniel and Rafael: "
        '"Do not move off the rail on my account. Daniel, my entertainment attorney drafted an irrevocable '
        'co-lead billing addendum putting Rafael above the title beside Simone through every extension week, '
        'plus a permanent Equity archive deed for the brass lighter. Greg Okafor agreed to witness both at '
        'ten-thirty tomorrow morning before Nadia Osei arrives. Take the draft, tear apart any line you distrust, '
        'and tell me plain if Saturday night runs clean without a single word from me."'
    )
    script41 = "\n".join([
        "EXT. ST. MARK REPERTORY - STAGE-DOOR ALLEY - EVENING",
        "",
        "Cold November drizzle mists the yellow security lamp. Rafael and Simone stand beside the wet iron rail while Daniel leans inside the open steel stage door. Julian stops six paces clear, holding up a folded white legal sheet.",
        "",
        "JULIAN",
        "Do not move off the rail on my account. Daniel, my entertainment attorney drafted an irrevocable co-lead billing addendum putting Rafael above the title beside Simone through every extension week, plus a permanent Equity archive deed for the brass lighter. Greg Okafor agreed to witness both at ten-thirty tomorrow morning before Nadia Osei arrives. Take the draft, tear apart any line you distrust, and tell me plain if Saturday night runs clean without a single word from me.",
        "",
        "Daniel takes the folded memo cleanly, angling it under the yellow bulb. Rafael glances once at Simone before speaking straight to Julian.",
        "",
        "RAFAEL",
        "Keep the memo with Daniel until Greg reads every syllable tomorrow, Julian. And before you ask about eight o'clock, Simone and I already cleared our own air five minutes ago without a director refereeing.",
        f"""Last night on page sixty-four I stepped over the wooden sill half a count early because I let Nadia Osei's article rattle my pride. That was weak work, and I owed Simone a plain apology for turning our porch into a fistfight. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "grim_startled_resolve -> grounded_accountable_fire", "social_relational": "repaired_onstage_craft_trust_with_simone_before_saturday_evening"}, "Rafael owned his Friday early step directly to Simone and reclaimed shared onstage craft")}""",
        "Ten nights ago I sat by the freight elevator tying my wet boots at eleven-oh-eight watching you set that tarnished lighter on steel, wondering whether you broke actors or built them. Tomorrow morning at ten-thirty, hand it to Greg Okafor in front of God and everybody, and we will see what is left when the prop dies.",
        "",
        "Simone pulls her wool collar up against the mist, voice crisp, polite, and entirely unsoftened toward Julian.",
        "",
        "SIMONE",
        "Mr. Kaczmarek, Claire already logged my vocal warm-up and Cue Forty-Two lighting check. You will stay out of the wings tonight and let Rafael and me find our own three counts onstage.",
        "Nine mornings ago under bare overhead fluorescents, you told us to play the cut pages like the person across from us was the only witness who could not be bought. Funny how clean that note sounds once you stop trying to sit onstage beside it.",
        f"""Be on time at ten-thirty tomorrow with Greg's archive receipt. Anything personal stays locked behind Friday's door, understood? {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "guarded_unforgiving_clarity -> crisp_unsentimental_discipline", "social_relational": "realigned_with_rafael_while_holding_strict_formality_lock_on_julian"}, "Simone rebuilt onstage trust with Rafael while maintaining strict offstage formality toward Julian")}""",
        "",
        "DANIEL",
        f"""Hold on, both of you. Claire just texted from the lobby: Martha Rosen pulled up in a town car ten minutes early asking house security if Julian left an envelope at the stage door. {sc("M", "person_or_agent", "npc_daniel", 25, {"knowledge_gained": "Learned Martha Rosen arrived early expecting Julian's signed Lindholm rider before Saturday evening curtain"}, "Daniel relayed Claire's lobby alert about Martha Rosen arriving early")}""",
        "She still thinks you spent the afternoon admiring Arthur Lindholm's gold pen, Julian. And she still has zero idea Lindholm comped Peter Halvorsen into row six tomorrow afternoon.",
        "I am reviewing your billing addendum with Guild counsel tonight. See you under the work-lights at ten-thirty sharp.",
    ])

    beat41 = {
        "turn_metadata": {
            "beat_id": 41,
            "scene_title": "The Alley Before Eight",
            "location_id": "stage_alley",
            "in_world_timestamp": "2026-11-14T19:15:00Z",
            "in_world_day_label": "Saturday, Nov 14, 2026 | 7:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 5m from Saturday 17:10:00Z green room to Saturday 19:15:00Z stage-door alley, 45 minutes before Saturday evening preview.",
            "why_cut_here": "Pays off Rafael and Simone's offscreen repair before curtain, weaves concrete Beats 4 and 11 distant callbacks into live dialogue, confirms Julian honors Simone's offstage formality lock without begging, and cuts on Martha arriving early expecting a signed rider.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants concrete legal instruments on the table before Sunday; Rafael wants verifiable billing parity before trusting the room; Simone wants her boundary respected without a single shortcut.",
                    "what_if_they_fail": "Saturday night repeats Friday's knife fight and Martha corners Julian before Sunday's union witness meeting.",
                    "why_now": "Saturday evening curtain rises in 45 minutes and Sunday morning's 10:30 AM union/press gauntlet approaches fast.",
                },
                "value_charge_flip": "ensemble_cohesion: fractured_alley -> rebuilt_onstage_still_guarded_offstage",
                "active_opposition_and_clock": "Martha Rosen arriving early in the lobby expecting Lindholm's signed rider; 42 hours remaining on trg_lindholm_extension_rider.",
                "someone_behaves_badly": "Simone addresses Julian as 'Mr. Kaczmarek' in the rain and quotes his own Beat 11 craft note back at him with cool irony, refusing to let him warm the distance.",
            },
            "core_problem": "IS: Rafael and Simone have begun mending their onstage partnership strictly on their own terms, while Julian remains walled outside Simone's personal boundary and Martha is waiting in the lobby for a signature she will not get. SHOULD: Actions in ink must precede any expectation of restored trust.",
            "pressure_and_dilemma": "Julian must navigate Saturday night completely hands-off while keeping Martha from sabotaging Sunday's 10:30 AM Equity archive and billing-lock signing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel pairs the Guild firewall with Julian's draft billing addendum to prepare Paragraph 7's unified solidarity stand.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Rafael owns breaking count two early Friday night, setting up an honest onstage reset tonight and Sunday.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "42 hours remain before Tuesday freeze; Martha arrives early expecting Julian's signature while unaware Julian is building a legal counter-wall.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone enforces strict formality in the alley, keeping personal proximity locked behind Friday's breach.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Julian's attorney drafted an irrevocable above-the-title co-lead billing addendum and permanent Equity archive deed for the brass lighter",
                        "Greg Okafor is witnessing both Sunday at 10:30 AM",
                        "Martha Rosen just arrived early expecting Julian's signed Lindholm rider",
                    ],
                    "falsely_believes": [
                        "Martha probably already knows about Halvorsen's Sunday seats and is bluffing calmly",
                    ],
                    "hides": [
                        "Quiet relief that Simone accepted his blunt apology without drama",
                    ],
                    "must_not_know": [
                        "Whether Julian will actually survive Nadia Osei's knuckle-tap tape replay Sunday without flinching",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel will spot any hidden loophole in Julian's billing addendum tonight",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Rafael genuinely owned his Friday mistake onstage",
                        "Julian kept six paces back and put billing parity and the lighter deed in writing without asking her for personal mercy",
                    ],
                    "falsely_believes": [
                        "Julian may still try to protect his artistic reputation when Nadia Osei turns the recorder on tomorrow",
                    ],
                    "hides": [
                        "Subtle steadying relief watching Julian respect her physical distance without a flicker of resentment",
                    ],
                    "must_not_know": [
                        "The exact acoustic clarity of Julian's two knuckle-taps on Nadia's laptop waveform",
                    ],
                    "nested_tom": [
                        "Simone believes tomorrow's 10:30 AM Equity handover and 12:15 PM press table will prove whether Julian's change is permanent",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian drafted a co-lead billing lock and lighter archive deed",
                        "Martha Rosen is in the lobby asking if Julian left a signed contract envelope",
                    ],
                    "falsely_believes": [
                        "Martha will fight the billing lock aggressively once she realizes Julian refused Lindholm's bonus",
                    ],
                    "hides": [
                        "Growing conviction that the play itself is finally stronger than every ego in the room",
                    ],
                    "must_not_know": [
                        "How violently Martha will react once she learns Lindholm comped Halvorsen behind her back",
                    ],
                    "nested_tom": [
                        "Daniel believes Greg Okafor taking custody of the lighter kills Lindholm's lobby stunt cold",
                    ],
                },
            },
            "cause_and_effect": "Julian exposed Lindholm's rider and $150K bribe openly in Beat 40 -> Because of that, Rafael and Simone repair their onstage porch trust directly before Saturday night while Julian delivers written legal protections for billing parity and permanent Equity archive custody -> Irreversible consequence: The company enters Sunday's 10:30 AM union witness meeting aligned on craft while Martha waits in the lobby blind to the counter-offensive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Dramatically forgives Julian and hugs Simone in the rain.",
                    "original_chosen_reaction": "Calls back to Beat 4's 11:08 PM freight-elevator lighter scene, owns his Friday mistake without melodrama, and tells Julian to hand the lighter to Greg in daylight.",
                    "new_light_reframe": "Grounds Rafael's growth in concrete long-range memory and earned craft pride.",
                    "voice_fingerprint_check": "Blunt working-actor cadence ('without a director refereeing', 'tying my wet boots at eleven-oh-eight').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Softens immediately because Julian brought a lawyer's draft.",
                    "original_chosen_reaction": "Addresses him as 'Mr. Kaczmarek', quotes his own Beat 11 fluorescent-lights note back at him cleanly, and keeps Friday's door shut.",
                    "new_light_reframe": "Reinforces that genuine adult trust cannot be fast-tracked by one legal gesture.",
                    "voice_fingerprint_check": "Cool, razor-precise theatrical syntax ('Mr. Kaczmarek', 'Funny how clean that note sounds once you stop trying to sit onstage beside it').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old instinct to step closer and read Simone's eyes checked cleanly by disciplined restraint.",
                    "whole_life_pressure": "Paid his entertainment attorney emergency weekend rush fees out of his own savings an hour ago.",
                    "sensory_perceptions": {
                        "sight": "Rain beading on the iron alley rail; Simone's steady unyielding stance under the yellow lamp.",
                        "hearing": "Distant Ninth Avenue sirens and the crisp rustle of legal paper in Daniel's hand.",
                        "touch_and_kinesthetics": "Cold mist settling across his coat shoulders and ungloved wrists.",
                        "smell": "Wet brick, coal-damp alley concrete, faint tobacco from down the block.",
                        "taste": "Cold rain air.",
                    },
                    "triggered_memories": ["Standing under harsh fluorescents nine mornings ago watching Simone and Rafael hit pure flow with zero props."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_restraint",
                        "hidden_underlying_emotion": "quiet_acceptance_of_earned_distance",
                    },
                    "needs": ["Keep Saturday evening clean and lock Greg Okafor's witness signatures at 10:30 AM Sunday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Lingering pride tempered by genuine relief after clearing the air with Simone.",
                    "whole_life_pressure": "Half-hour call hits in fifteen minutes and his stage boots still need fresh heel tape.",
                    "sensory_perceptions": {
                        "sight": "Julian holding six clean paces back instead of crowding the rail.",
                        "hearing": "Rain tapping steadily on the fire-escape awning above.",
                        "touch_and_kinesthetics": "Cold iron rail dry beneath his gloved knuckles.",
                        "smell": "Wet wool and greasepaint drifting out of the stage door.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Tying his boots ten feet from the freight elevator at 11:08 PM on November 4 while brass clinked onto steel."],
                    "emotions": {
                        "surface_emotion": "blunt_measured_resolve",
                        "hidden_underlying_emotion": "fierce_hunger_to_reclaim_thursday_fire_tonight",
                    },
                    "needs": ["Play Saturday evening clean with Simone and verify the billing addendum in ink tomorrow"],
                    "intentions": "Head inside for half-hour call and hold every single beat on page sixty-four without rushing.",
                    "internal_monologue": "Ten nights ago I watched him set that lighter on steel. Tomorrow he hands it to Greg Okafor in daylight. Let us see who he is without a single piece of hardware.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-protection monitoring every millimeter of distance so old attachment cannot bypass judgment.",
                    "whole_life_pressure": "Needs twenty quiet minutes in her dressing room to strip away lobby noise before curtain.",
                    "sensory_perceptions": {
                        "sight": "White legal sheet changing hands between Julian and Daniel under yellow mist.",
                        "hearing": "Rafael's steady breathing beside her again without yesterday's defensive edge.",
                        "touch_and_kinesthetics": "Damp wool scarf pressed snugly along her throat.",
                        "smell": "November rain and cedar soap.",
                        "taste": "Warm honey-lemon tea.",
                    },
                    "triggered_memories": ["Standing under bright loft fluorescents nine mornings ago hearing Julian tell them to play like the other person could not be bought."],
                    "emotions": {
                        "surface_emotion": "cool_formal_poise",
                        "hidden_underlying_emotion": "sharp_watchful_interest_in_tomorrow_morning",
                    },
                    "needs": ["Protect her own sovereignty while restoring genuine ensemble breath onstage tonight"],
                    "intentions": "Walk inside for half-hour call and judge Julian strictly by tomorrow's ink and Nadia's live tape.",
                    "internal_monologue": "Six paces back. No speeches, no softening eye contact, just a lawyer's draft and a ten-thirty Equity appointment. Keep watching, Simone. Tomorrow afternoon tells the whole story.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Contract-lawyer vigilance scanning the billing draft for loopholes while tracking Martha's lobby arrival.",
                    "whole_life_pressure": "Guild attorney promised to return his call at 10:15 PM after evening curtain.",
                    "sensory_perceptions": {
                        "sight": "Crisp laser-printed paragraphs under the alley security light.",
                        "hearing": "Claire's buzz notification fading in his trouser pocket.",
                        "touch_and_kinesthetics": "Stiff bond paper creasing neatly between his thumb and forefinger.",
                        "smell": "Cold draft blowing through the open steel stage door.",
                        "taste": "Stale black coffee.",
                    },
                    "triggered_memories": ["Penciling four quiet words onto page sixty-five at Claire's callboard nine days ago."],
                    "emotions": {
                        "surface_emotion": "dry_tactical_alertness",
                        "hidden_underlying_emotion": "quiet_admiration_for_rafael_and_simone_mending_the_room",
                    },
                    "needs": ["Vet the billing addendum tonight with Guild counsel and lock Paragraph 7 tomorrow"],
                    "intentions": "Watch Saturday night's Act Two from row seven and verify Martha stays out of the wings.",
                    "internal_monologue": "Martha is standing in the lobby expecting Julian's autograph on Lindholm's check. She is about to have the most educational Sunday of her career.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Impatient producer certainty assuming money always closes the deal by Saturday night.",
                    "whole_life_pressure": "Needs to confirm Monday morning's press-art proof deadline with the ad agency before midnight.",
                    "sensory_perceptions": {
                        "sight": "Sold-out lobby crowd pressing warmly through St. Mark's brass doors.",
                        "hearing": "House manager confirming zero empty seats for Saturday evening.",
                        "touch_and_kinesthetics": "Cool crocodile clasp of her folio beneath her palm.",
                        "smell": "Rain-damp wool coats and lobby brass polish.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Arthur Lindholm nudging his gold pen across the navy folder six hours ago."],
                    "emotions": {
                        "surface_emotion": "brisk_executive_impatience",
                        "hidden_underlying_emotion": "growing_unease_at_julian_leaving_nothing_at_the_desk",
                    },
                    "needs": ["Pin Julian down after Saturday's show and get Lindholm's rider signed"],
                    "intentions": "Check with house security for Julian's envelope, then take row four for evening curtain.",
                    "internal_monologue": "Nothing left at the stage door. Fine. Let him hear five hundred more paying customers roar tonight, and tomorrow morning we sign.",
                    "offscreen_activity": "Arrives early at the St. Mark lobby expecting Julian's signed rider envelope, finds nothing at stage security, and takes her row-four seat unaware of Sunday's Equity witness meeting or Halvorsen's row-six comps.",
                },
            ],
        },
        "screenplay_beat": {"script": script41},
        "player_handoff": {
            "active_dilemma": "Rafael and Simone have mended their onstage porch rhythm while keeping you strictly at formal distance, and Martha is already waiting in the lobby expecting your signature on Lindholm's rider.",
            "prompt": "Jump forward to Sunday morning at 10:30 AM under the bare rehearsal-loft fluorescents with Greg Okafor, Daniel, Claire, Simone, and Rafael—how do you execute the billing lock and permanent custody of the brass lighter?",
        },
    }

    # =========================================================================
    # BEAT 42: Sun Nov 15, 2026 - 10:30:00Z (+15 hours 15 minutes, Time Skip #1)
    # Rehearsal loft under flat gray work-lights (echoing Beats 5-11!).
    # NEW TRIGGER #1 PLANTED: trg_billing_parity_lock (Equal-Billing & Zero-Relic Covenant).
    # Julian permanently deeds the retired brass lighter into Actors' Equity archive!
    # Distant Callback to Beat 10 (Nov 6 Equity Rule 54 hearing).
    # =========================================================================
    p42 = (
        "I fast-forward fifteen hours and fifteen minutes past a clean, restored Saturday evening run to Sunday "
        "morning at 10:30 AM in the St. Mark rehearsal loft under stark overhead fluorescents, ninety minutes "
        "before Nadia Osei's follow-up. Standing squarely behind Claire's desk as Greg Okafor opens his yellow "
        "Actors' Equity ledger beside Daniel, Simone, and Rafael, I sign the co-lead billing addendum first, "
        "slide Claire's unopened brown prop envelope across the blotter to Greg without opening it, and lay "
        "down our binding covenant on the open record: "
        '"Log this permanently under Equity and Guild seal, Greg. First, my signed Equal-Billing Covenant binds '
        'Rafael and Simone in permanent above-the-title co-lead parity through every Broadway extension week; '
        'if I or any producer alter that billing or invoke a private prop cue for press leverage, the entire '
        'company automatically triggers a unified Guild and Equity work-stoppage notice. Second, I am deeding '
        'that tarnished brass lighter permanently into Actors\' Equity archived custody as a retired rehearsal '
        'artifact, barring any lobby display case or commercial exhibition forever. My ink is dry. Nobody in '
        'this loft owes me a signature unless you want the shield for yourselves."'
    )
    script42 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL LOFT - MORNING",
        "",
        "Flat Sunday daylight washes across white spike tape. Julian signs the crisp two-page billing addendum behind Claire's desk and slides the unopened brown prop envelope across the blotter toward Equity Deputy Greg Okafor.",
        "",
        "JULIAN",
        f"""Log this permanently under Equity and Guild seal, Greg. First, my signed Equal-Billing Covenant binds Rafael and Simone in permanent above-the-title co-lead parity through every Broadway extension week; if I or any producer alter that billing or invoke a private prop cue for press leverage, the entire company automatically triggers a unified Guild and Equity work-stoppage notice. Second, I am deeding that tarnished brass lighter permanently into Actors' Equity archived custody as a retired rehearsal artifact, barring any lobby display case or commercial exhibition forever. My ink is dry. Nobody in this loft owes me a signature unless you want the shield for yourselves. {sc("N", "rule_or_effect", "trg_billing_parity_lock", 100, {"name": "The Equal-Billing & Zero-Relic Covenant", "activation_status": "active", "condition": "Irrevocably binds above-the-title co-lead billing parity between Simone and Rafael and permanently seals the tarnished brass lighter into Actors' Equity archived custody, barring any velvet lobby display, solo-muse key art, or private prop cues for press leverage; any breach by Julian or a producer automatically triggers a unified Dramatists Guild and Actors' Equity work-stoppage notice.", "exceptions": ["Modifiable only by unanimous written consent of Simone, Rafael, Daniel, and Actors' Equity Deputy Greg Okafor"], "hard_invariants": ["Removes the tarnished brass lighter permanently from Julian's possession and Lindholm's commercial reach while converting billing parity into an enforceable union firewall"], "intensity_driver": "Direct legal counter-weapon colliding with Lindholm's $1.8M Myth-or-Pullback Rider", "cooldown_or_timer_hours": 48.0, "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"]}, "Julian signed the Equal-Billing & Zero-Relic Covenant and deeded the brass lighter permanently into Equity archive custody", trigger_id="trg_billing_parity_lock", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"])}""",
        "",
        "Greg Okafor weighs the sealed brown envelope in one palm, then stamps the transfer receipt with a crisp metallic thud.",
        "",
        "GREG",
        f"""Nine mornings ago you and Daniel sat across this exact blotter taking written Equity Rule Fifty-Four citations over an eleven-oh-eight hallway wager and a pocket voice memo. {sc("W", "object", "obj_brass_lighter", 100, {"spatial_location": "actors_equity_archive_vault", "ownership_possession": "deeded_permanently_to_actors_equity", "physical_condition": "sealed_retired_forever"}, "Greg Okafor officially took permanent Actors' Equity archive custody of Julian's retired brass lighter")}""",
        f"""I have never once had a Broadway director walk in voluntarily, surrender his own legend into an archive vault, and hand his cast an automatic stoppage trigger against himself. Receipt stamped ten-thirty-two AM. {sc("M", "person_or_agent", "npc_greg", 50, {"emotional": "unmistakably_convinced_respect -> grave_unshakeable_backing", "knowledge_gained": "Took permanent Equity custody of Julian's brass lighter and witnessed the Equal-Billing Covenant alongside Paragraph 7's solidarity requirements"}, "Greg Okafor formally stamped the Equity lighter archive receipt and billing covenant")}""",
        "And Claire just handed me verified box-office tallies from Friday and Saturday night: one hundred percent sold out both evenings, standing room packed. Hold above ninety-eight percent through this afternoon's matinee, and Arthur Lindholm's Paragraph Seven escape hatch snaps shut legally by five-thirty.",
        "",
        "Rafael steps up to the blotter without hesitation, uncapping Daniel's black pen to sign neatly beneath Julian's name.",
        "",
        "RAFAEL",
        f"""Last night on that porch felt like Thursday again, Simone. Zero static, zero ego. Putting my name on this sheet is not a favor to Julian; it is putting our house in concrete before Peter Halvorsen sits down in row six. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "grounded_accountable_fire -> fierce_solidarity_command", "social_relational": "signed_equal_billing_covenant_locking_co_lead_parity"}, "Rafael signed the Equal-Billing & Zero-Relic Covenant under Equity seal")}""",
        "",
        "Daniel signs cleanly beneath Rafael, then slides the pen toward Simone.",
        "",
        "DANIEL",
        "Guild counsel approved every comma at ten last night. My signature locks Paragraph Seven's unified Guild stand.",
        "",
        "Simone picks up the pen, signs with steady, unhurried strokes, and caps it cleanly without glancing up at Julian.",
        "",
        "SIMONE",
        f"""Signed for Rafael, for Daniel's play, and for forty union crew members. Not for Friday morning in the mezzanine lounge. {sc("M", "person_or_agent", "npc_simone", 25, {"social_relational": "signed_company_covenant_while_maintaining_personal_boundary"}, "Simone co-signed the Equal-Billing & Zero-Relic Covenant strictly for ensemble sovereignty")}""",
        "Greg, thank you for locking that envelope away. And Claire, check the clock: Nadia Osei walks upstairs with Friday's audio tape in ninety minutes. Let us see what Mr. Kaczmarek says when the red light turns back on.",
        "",
        "CLAIRE",
        "Copy that. Oh, and Greg, box office saved those two personal tickets you asked about for next Thursday night under your wife's name. Try not to let today's fireworks spoil opening week.",
    ])

    beat42 = {
        "turn_metadata": {
            "beat_id": 42,
            "scene_title": "Ink Over Brass",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-15T10:30:00Z",
            "in_world_day_label": "Sunday, Nov 15, 2026 | 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 15 minutes",
            "calendar_check": "Advances monotonically +15h 15m from Saturday 19:15:00Z alley across Saturday evening's sold-out preview to Sunday 10:30:00Z rehearsal loft.",
            "why_cut_here": "Plants New Trigger #1 (trg_billing_parity_lock), permanently removes the tarnished brass lighter into Actors' Equity custody, weaves a crisp Beat 10 Equity Rule 54 callback and Greg's personal-tickets callback, and sets up Nadia Osei's 12:15 PM tape-replay showdown.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to legally disarm Lindholm's lobby-display and billing-demotion clauses in Equity ink; the ensemble wants ironclad institutional protection that cannot be undone by rhetoric.",
                    "what_if_they_fail": "Without stamped union custody of the lighter and unanimous signatures, Lindholm's rider holds legally until Tuesday.",
                    "why_now": "90 minutes before Nadia Osei's Sunday follow-up and 4.5 hours before Peter Halvorsen sits in Row Six.",
                },
                "value_charge_flip": "structural_leverage: lindholm_monopoly -> company_legal_counterwall_armed",
                "active_opposition_and_clock": "Nadia Osei's 12:15 PM knuckle-tap waveform interview; Sunday 3:00 PM matinee box-office threshold (98%+) under Halvorsen's gaze.",
                "someone_behaves_badly": "Simone signs for the crew and Rafael while bluntly reminding Julian aloud that her ink does not erase Friday morning in the lounge.",
            },
            "core_problem": "IS: Julian has now surrendered his iconic brass prop permanently and handed his own cast a work-stoppage weapon against him, yet the public narrative in the New York Times still paints him as a manipulative Svengali. SHOULD: Institutional integrity must be matched by public truth when Nadia Osei replays Friday's audio.",
            "pressure_and_dilemma": "Even with the Equal-Billing & Zero-Relic Covenant signed, Julian still faces Nadia Osei's live waveform replay in ninety minutes where any defensive spin will shred his credibility all over again.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel couples the Dramatists Guild firewall directly to the newly signed Paragraph 7 solidarity dossier.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Rafael confirms Saturday night restored clean Thursday-level breath on the porch ahead of Sunday's 3:00 PM Halvorsen test.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "Directly countered by trg_billing_parity_lock and 100% Friday/Saturday box office; only Sunday's 98%+ matinee remains to trigger Paragraph 7.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Newly planted and unanimously co-signed under Equity seal, permanently removing obj_brass_lighter into Actors' Equity custody.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone keeps her personal boundary sealed while co-signing strictly for company protection.",
                },
            ],
            "who_knows_what": {
                "npc_greg": {
                    "knows": [
                        "Julian voluntarily deeded the tarnished brass lighter permanently into Actors' Equity archived custody",
                        "All four artists signed the Equal-Billing & Zero-Relic Covenant and Paragraph 7 solidarity stand",
                        "Friday and Saturday box office hit 100% sold-out capacity",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm will back down quietly once presented with certified Paragraph 7 paperwork at 5:30 PM",
                    ],
                    "hides": [
                        "Deep personal satisfaction watching a tense rehearsal room choose real accountability over theatrical ego",
                    ],
                    "must_not_know": [
                        "That Lindholm is prepared to yank London West End co-financing and fly Hannah Doyle in if domestic escrow gets locked",
                    ],
                    "nested_tom": [
                        "Greg believes Claire and Daniel have built an airtight legal wall for this afternoon",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "The brass lighter is permanently gone into Equity archive vault",
                        "Rafael's co-lead billing is now legally locked in ink",
                    ],
                    "falsely_believes": [
                        "Julian might still hedge slightly on Nadia Osei's tape to avoid public humiliation",
                    ],
                    "hides": [
                        "Quiet awe watching Julian stamp away the single most famous symbol of his career without flinching",
                    ],
                    "must_not_know": [
                        "What exact acoustic anomaly Nadia Osei isolated on Friday's recording",
                    ],
                    "nested_tom": [
                        "Simone believes Nadia's 12:15 PM follow-up will be the hardest ego test Julian has ever faced",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "His above-the-title co-lead billing is locked by Equity and Guild signatures",
                        "Saturday night's porch run restored his shared breath with Simone",
                    ],
                    "falsely_believes": [
                        "Nadia Osei will probably stay hostile toward the whole company at noon",
                    ],
                    "hides": [
                        "Fierce readiness to put Lindholm's secret demotion offer straight into Nadia's microphone",
                    ],
                    "must_not_know": [
                        "That Martha Rosen has zero idea Halvorsen is coming back into Row Six at 3:00 PM",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian finally earned a fair shot at surviving Tuesday",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Paragraph 7's unified Guild/Equity stand only needs Sunday's certified 98%+ matinee box office to void Lindholm's rider",
                    ],
                    "falsely_believes": [
                        "Voiding Lindholm's rider will give them a calm final run into Critics' Preview",
                    ],
                    "hides": [
                        "Rare, unsentimental pride signing alongside Greg Okafor nine days after his own Rule 54 citation",
                    ],
                    "must_not_know": [
                        "Lindholm's hidden London West End leverage",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha will be blindsided once Rafael talks to Nadia at noon",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Box office is 100% sold out across Friday, Saturday, and Sunday matinee",
                        "Greg's personal tickets for next Thursday are safely held under his wife's name",
                    ],
                    "falsely_believes": [
                        "Martha already authorized Halvorsen's Sunday comps",
                    ],
                    "hides": [
                        "Quiet relief handing the heavy brown lighter envelope out of her drawer forever",
                    ],
                    "must_not_know": [
                        "How Lindholm plans to retaliate once Paragraph 7 closes",
                    ],
                    "nested_tom": [
                        "Claire believes the next seven hours decide everything",
                    ],
                },
            },
            "cause_and_effect": "Julian brought his attorney's draft to the alley in Beat 41 -> Because of that, Greg Okafor witnesses unanimous company signatures on the Equal-Billing & Zero-Relic Covenant and seals the tarnished brass lighter permanently into Actors' Equity archive custody -> Irreversible consequence: Lindholm's lobby-vitrine and billing-demotion gambits are legally neutralized before Nadia Osei arrives with Friday's audio tape.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_greg",
                    "obvious_cliche_reaction": "Gives a sentimental speech praising Julian for becoming a good man.",
                    "original_chosen_reaction": "Recalls Beat 10's Rule 54 citations bluntly, notes the rarity of a director arming a stoppage trigger against himself, and checks box-office math strictly by the book.",
                    "new_light_reframe": "Keeps institutional accountability crisp, unsentimental, and grounded in union procedure.",
                    "voice_fingerprint_check": "Measured Equity official rhythm ('Receipt stamped ten-thirty-two AM', 'Nine mornings ago you and Daniel sat across this exact blotter').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Stays silent in the background as a passive prop handler.",
                    "original_chosen_reaction": "Delivers the clean callback to Greg's private tickets for his wife next week while keeping everyone locked onto the 90-minute countdown to Nadia.",
                    "new_light_reframe": "Rewards long-context world continuity and keeps stage management human.",
                    "voice_fingerprint_check": "Brisk stage-manager practicality ('Copy that. Oh, and Greg, box office saved those two personal tickets').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected lightness watching the brown envelope leave his life forever—stripped of his oldest talisman.",
                    "whole_life_pressure": "Slept barely four hours rehearsing how to answer Nadia Osei cleanly without shielding his ego.",
                    "sensory_perceptions": {
                        "sight": "Four signatures drying dark on crisp white bond paper; Greg's blue Equity archive stamp.",
                        "hearing": "The sharp metallic clack of Greg's date stamp echoing off brick walls.",
                        "touch_and_kinesthetics": "Empty coat pockets hanging noticeably lighter against his hip.",
                        "smell": "Fresh stamp ink and cool loft dust.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Clicking that brass lid on November 4 to stop Simone mid-monologue—feeling how small that trick looks now."],
                    "emotions": {
                        "surface_emotion": "calm_unflinching_clarity",
                        "hidden_underlying_emotion": "braced_readiness_for_public_reckoning",
                    },
                    "needs": ["Walk into Nadia Osei's 12:15 PM follow-up and dismantle the Svengali myth completely on the record"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Deep union veteran pride witnessing genuine structural reform instead of PR theater.",
                    "whole_life_pressure": "Has to drop the sealed archive packet at Equity headquarters on 46th Street before 1:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Four clear signatures lined up cleanly beneath the archive transfer paragraph.",
                        "hearing": "Claire mentioning his Thursday tickets with dry affection.",
                        "touch_and_kinesthetics": "Dense metallic weight of the sealed lighter inside thick kraft paper.",
                        "smell": "Rubber inkpad and tweed wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Signing two stern citations across this exact table nine days ago."],
                    "emotions": {
                        "surface_emotion": "grave_impartial_respect",
                        "hidden_underlying_emotion": "quiet_admiration_for_real_accountability",
                    },
                    "needs": ["Log the archive vault deposit and return by 5:15 PM to certify Paragraph 7"],
                    "intentions": "Secure the brass lighter in the union vault and stand by for Claire's certified Sunday matinee box-office sheet.",
                    "internal_monologue": "Ten years on Broadway and I have never watched a director voluntarily bury his own mystique in a union vault. Let Arthur Lindholm try arguing with this stamp.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated certainty standing on solid contractual ground for the first time in his career.",
                    "whole_life_pressure": "His cousin is texting asking if Sunday matinee still has a standing-room pass.",
                    "sensory_perceptions": {
                        "sight": "His full name printed at identical point-size beside Simone's above the title.",
                        "hearing": "The crisp scratch of Simone's pen signing right beneath Daniel's.",
                        "touch_and_kinesthetics": "Warmth returning cleanly to his shoulders after Friday's freeze.",
                        "smell": "Printer toner and fresh air from the loft stairwell.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Reading StageWire's six-fifteen blind item calling him interchangeable porch furniture two mornings ago."],
                    "emotions": {
                        "surface_emotion": "sharp_focused_resolve",
                        "hidden_underlying_emotion": "fierce_gratitude_and_readiness_for_nadia_mic",
                    },
                    "needs": ["Put Lindholm's secret demotion bribe onto Nadia Osei's live tape at noon"],
                    "intentions": "Walk into the mezzanine lounge beside Simone and Daniel and flip the Times story onto Lindholm and Halvorsen.",
                    "internal_monologue": "Above the title in Equity ink. And Nadia Osei wants a Sunday follow-up? Wait until she hears who tried to buy my billing off the marquee.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Protective boundary holding firm even as Julian's irreversible actions erode her doubt.",
                    "whole_life_pressure": "Needs to conserve vocal warmth for Sunday's 3:00 PM matinee with Halvorsen in Row Six.",
                    "sensory_perceptions": {
                        "sight": "The sealed brown envelope disappearing cleanly into Greg Okafor's leather satchel.",
                        "hearing": "Julian stating flatly that nobody owes him a signature.",
                        "touch_and_kinesthetics": "Smooth metal barrel of Daniel's pen clicking closed.",
                        "smell": "Dry loft plaster and faint lemon tea.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Clicking that brass lighter inches from Julian's wrist on November 6 and saying 'My turn to click it.'"],
                    "emotions": {
                        "surface_emotion": "unyielding_clear_poise",
                        "hidden_underlying_emotion": "quiet_disarmed_respect_watching_the_lighter_vanish",
                    },
                    "needs": ["Watch Julian face Nadia Osei's tape replay without a single parlor trick or defensive spin"],
                    "intentions": "Take her seat at the four-chair table at 12:15 PM and listen carefully to every word Julian speaks into the mic.",
                    "internal_monologue": "He actually gave the lighter to Equity forever. Not in a drawer he can reopen Tuesday—locked in a union vault. Now let us see what happens when Nadia hits play.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Satisfied legal precision knowing Article Eight and Equity now reinforce each other.",
                    "whole_life_pressure": "Left his reading glasses on his kitchen counter and has to squint slightly at small clauses.",
                    "sensory_perceptions": {
                        "sight": "All four artists standing evenly around Claire's blotter under bright work-lights.",
                        "hearing": "Greg confirming 100% sold-out tallies for Friday and Saturday.",
                        "touch_and_kinesthetics": "Thick paper folder tucked neatly beneath his arm.",
                        "smell": "Coffee and ink.",
                        "taste": "Dry toast.",
                    },
                    "triggered_memories": ["Monday night in the West 44th Street diner drafting the Comma Firewall on a paper napkin."],
                    "emotions": {
                        "surface_emotion": "dry_commanding_focus",
                        "hidden_underlying_emotion": "deep_satisfaction_watching_the_company_unite",
                    },
                    "needs": ["Keep Nadia's follow-up focused squarely on the play and Lindholm's interference"],
                    "intentions": "Bring a copy of Paragraph 7 down to the mezzanine lounge and stand by for 12:15 PM.",
                    "internal_monologue": "Four signatures, one stamped archive vault receipt, and 100% houses. Arthur Lindholm just lost the high ground before noon.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp operational momentum coordinating union custody, press seating, and Sunday matinee.",
                    "whole_life_pressure": "Box office needs final house-seat verification before doors open at 2:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Empty corner of her catchall drawer where the brown envelope sat for three days.",
                        "hearing": "Greg's briefcase snapping securely shut.",
                        "touch_and_kinesthetics": "Smooth laminated edge of her master callboard sheet.",
                        "smell": "Ink and faint peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Finding the retired lighter in her prop drawer Thursday evening before First Preview."],
                    "emotions": {
                        "surface_emotion": "brisk_operational_warmth",
                        "hidden_underlying_emotion": "fierce_loyalty_to_this_company",
                    },
                    "needs": ["Get everyone smoothly through Nadia's noon follow-up and into 2:30 PM half-hour call"],
                    "intentions": "Print the official Row Six investor-comp manifest to show Martha before matinee curtain.",
                    "internal_monologue": "The lighter is in Greg's satchel. Wait until Martha sees whose name Arthur Lindholm printed on those row-six comps.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic investigative focus reviewing the exact millisecond gap between Julian's two knuckle-taps and Simone's freeze.",
                    "whole_life_pressure": "Sunday arts desk holds a 3:30 PM update slot for a major follow-up if the tape yields an on-the-record admission.",
                    "sensory_perceptions": {
                        "sight": "Two crisp acoustic spikes glowing on her laptop audio timeline at 00:14:22.",
                        "hearing": "Tap-tap against polished walnut followed by Simone's china cup settling in dead silence.",
                        "touch_and_kinesthetics": "Cool aluminum palm rest of her laptop at a coffee shop across Eighth Avenue.",
                        "smell": "Roasted espresso and damp wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Hannah Doyle telling her by phone Thursday that Julian always tapped twice before stripping an actress's armor."],
                    "emotions": {
                        "surface_emotion": "cool_journalistic_precision",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_actually_broke_friday",
                    },
                    "needs": ["Confront Julian directly with the waveform on the record at 12:15 PM"],
                    "intentions": "Pack her laptop and recorder, walk across to St. Mark's mezzanine lounge, and press play.",
                    "internal_monologue": "Tap-tap on walnut, right before the word vestibule. Either Kaczmarek spins another grand theory and buries himself, or he tells me the ugly truth.",
                    "offscreen_activity": "Queues the exact 00:14:22 knuckle-tap waveform on her laptop across Eighth Avenue and walks toward St. Mark Repertory for the 12:15 PM follow-up.",
                },
            ],
        },
        "screenplay_beat": {"script": script42},
        "player_handoff": {
            "active_dilemma": "The Equal-Billing & Zero-Relic Covenant is signed and the brass lighter is permanently sealed in Actors' Equity archive custody—now Nadia Osei arrives with Friday's knuckle-tap audio tape.",
            "prompt": "Step forward to 12:15 PM at the four-chair walnut table in St. Mark's mezzanine lounge as Nadia Osei sets her laptop beside the blinking red recorder—how do you meet the waveform on the record?",
        },
    }

    # =========================================================================
    # BEAT 43: Sun Nov 15, 2026 - 12:15:00Z (+1 hour 45 minutes)
    # Mezzanine lounge walnut table.
    # MULTI-RULE COLLISION: trg_ensemble_press_parity (suppressed -> active) x
    # trg_billing_parity_lock (active) x trg_lindholm_extension_rider (active).
    # Nadia plays back Friday's two knuckle-taps; Julian publicly dismantles
    # his own Svengali myth at massive personal ego cost; Rafael exposes
    # Lindholm's $150K billing-demotion bribe on the record while Martha listens!
    # Distant Callback: Beat 12 (Daniel's four words "You knew I would").
    # =========================================================================
    p43 = (
        "I step forward one hour and forty-five minutes to Sunday at 12:15 PM at the walnut table in St. Mark's "
        "mezzanine lounge, seated beside Simone, Rafael, and Daniel with Martha Rosen standing stiffly inside the "
        "tall glass doors while Nadia Osei presses spacebar on her laptop and replays the exact two sharp "
        "knuckle-taps from Friday morning into the silent room. Keeping both hands open and still on the wood "
        "without glancing toward Simone for mercy or reaching for a clever defense, I speak straight into Nadia's "
        "blinking red recorder: "
        '"You heard right, Nadia. Print this verbatim on page one if you want. Those two knuckle-taps Friday '
        'were not avant-garde method and they were not some secret craft cue. Arthur Lindholm stepped through '
        'those glass doors, my vanity wanted to look like the smartest genius in Manhattan, and I stole an '
        'intimate emotional register I had no right to touch so I could win your tape. It was cheap ego, it '
        'violated our own Four-Chair Press Compact, and I hurt the best actress and co-lead I have ever worked '
        'with. Ninety minutes ago I permanently deeded my brass lighter to Actors\' Equity archive vault and '
        'locked equal co-lead billing in ink. The stillness on page sixty-five belongs strictly to Daniel\'s '
        'four words, Rafael\'s breath, and Simone\'s craft. Now ask Rafael what Arthur Lindholm offered me '
        'yesterday afternoon to erase him from the marquee."'
    )
    script43 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - DAY",
        "",
        "Tap-tap. Two crisp knuckle strikes echo off Nadia Osei's laptop speakers across the silent walnut table, followed by Julian's Friday vestibule quote. Martha Rosen stands rigid inside the glass doors. Julian keeps both palms flat and still facing Nadia's red recorder.",
        "",
        "JULIAN",
        f"""You heard right, Nadia. Print this verbatim on page one if you want. Those two knuckle-taps Friday were not avant-garde method and they were not some secret craft cue. Arthur Lindholm stepped through those glass doors, my vanity wanted to look like the smartest genius in Manhattan, and I stole an intimate emotional register I had no right to touch so I could win your tape. It was cheap ego, it violated our own Four-Chair Press Compact, and I hurt the best actress and co-lead I have ever worked with. Ninety minutes ago I permanently deeded my brass lighter to Actors' Equity archive vault and locked equal co-lead billing in ink. The stillness on page sixty-five belongs strictly to Daniel's four words, Rafael's breath, and Simone's craft. Now ask Rafael what Arthur Lindholm offered me yesterday afternoon to erase him from the marquee. {sc("N", "rule_or_effect", "trg_ensemble_press_parity", 75, {"activation_status": "suppressed -> active", "intensity_level": "restored_by_public_on_record_ego_dismantling"}, "Julian publicly confessed his Friday knuckle-tap breach on Nadia Osei's live tape and restored the Four-Chair Press Compact", trigger_id="trg_ensemble_press_parity", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"])}""",
        "",
        "Silence settles clean and electric across the table. By the glass doors, Martha Rosen's fingers tighten sharply around her leather folio as Nadia Osei pauses mid-note, eyes lifting in genuine astonishment.",
        "",
        "NADIA",
        f"""Hold everything. You are telling the New York Times on the record that the Architect of Silence myth was ego theater, and that you handed your famous London lighter to Actors' Equity permanently ninety minutes ago? {sc("M", "person_or_agent", "npc_nadia", 75, {"emotional": "electrified_journalistic_clarity -> stunned_investigative_pivot", "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth", "knowledge_gained": "Learned Julian permanently surrendered the brass lighter to Equity archive, confessed Friday's knuckle-tap vanity on record, and refused Lindholm's $150K billing-demotion rider"}, "Julian's unvarnished confession shattered Nadia Osei's Svengali thesis and pivoted her investigation onto Lindholm and Halvorsen")}""",
        "And Mr. Vega, what exactly did lead investor Arthur Lindholm offer yesterday afternoon?",
        "",
        "MARTHA",
        f"""Nadia, off the record for one second, internal syndicate contract negotiations are strictly confidential! {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "clipped_combative_calculation -> blindsided_executive_alarm", "knowledge_gained": "Discovered Julian exposed Lindholm's $150K extension rider to the cast, deeded the lighter to Equity, and let Rafael put the billing demotion on Nadia Osei's live tape"}, "Martha was blindsided as Julian and Rafael put Lindholm's rider onto the Times record")}""",
        "",
        "RAFAEL",
        "Stay in the doorway, Martha. Four chairs, on the record. Yesterday Arthur Lindholm offered Julian a one-hundred-fifty-thousand-dollar bonus on three terms: lean into your Svengali profile, display that lighter under lobby glass, and demote me off above-the-title billing.",
        "Julian threw the unsigned rider face-up in our green room and refused every dime. And Ms. Osei, ask your unnamed Chicago consultant why he flew back on Lindholm's comps for row six at three o'clock today.",
        "",
        "Martha freezes dead still inside the glass doors, color draining from her face.",
        "",
        "MARTHA",
        "Wait. Row six? Today at three? What are you talking about, Rafael?",
        "",
        "SIMONE",
        f"""Read Greg Okafor's stamped Equity receipt right there on the wood, Ms. Osei. My work on Daniel's four words, 'You knew I would,' never belonged to a brass click or a lobby case. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "crisp_unsentimental_discipline -> startled_deep_recognition", "knowledge_gained": "Witnessed Julian publicly dismantle his own Svengali ego on live New York Times tape without trying to shield himself"}, "Simone witnessed Julian pay genuine public ego cost on Nadia's live tape")}""",
        "And yes, Martha. Ask Arthur Lindholm whose name he printed on row six before curtain.",
        "",
        "Nadia Osei snaps her spiral pad shut, eyes blazing with crisp editorial clarity.",
        "",
        "NADIA",
        "Thank you all. Forget the Architect of Silence. My Sunday follow-up has a much better headline, and I am buying a standing-room ticket for your three o'clock matinee.",
    ])

    beat43 = {
        "turn_metadata": {
            "beat_id": 43,
            "scene_title": "Two Taps on Walnut",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-15T12:15:00Z",
            "in_world_day_label": "Sunday, Nov 15, 2026 | 12:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Sunday 10:30:00Z rehearsal loft to Sunday 12:15:00Z mezzanine lounge.",
            "why_cut_here": "Collides three active/suppressed triggers live on tape (trg_ensemble_press_parity x trg_billing_parity_lock x trg_lindholm_extension_rider), pays off Nadia's knuckle-tap waveform with genuine irreversible ego cost from Julian, shatters Martha's ignorance about both the exposed rider and Halvorsen's row-six comps, and flips Nadia Osei's Sunday follow-up headline.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia wants Julian to explain the Friday knuckle-tap audio on record; Julian wants to kill the Svengali myth even at massive personal humiliation; Martha wants to stop Lindholm's rider from hitting print.",
                    "what_if_they_fail": "Any defensive spin confirms Nadia's Svengali piece and fractures the company permanently before 3:00 PM.",
                    "why_now": "Nadia's recorder is live and her 3:30 PM Sunday Arts update slot closes right after matinee.",
                },
                "value_charge_flip": "press_narrative: svengali_scandal -> financier_sabotage_exposed",
                "active_opposition_and_clock": "Live NYT tape + Martha Rosen's shock + 2 hours 45 minutes until Peter Halvorsen takes Row Six at 3:00 PM.",
                "someone_behaves_badly": "Martha lunges in trying to declare syndicate terms 'off the record' mid-interview, only for Rafael and Simone to expose Lindholm's secret Row Six comps straight in front of the Times.",
            },
            "core_problem": "IS: Julian just burned down his own legendary mystique on tape in front of the New York Times, flipping Nadia onto Arthur Lindholm while accidentally blindsiding Martha with Halvorsen's secret Row Six return. SHOULD: Truth in daylight strips away every hollow shield and forces everyone's real loyalties into the open.",
            "pressure_and_dilemma": "Julian has won back the room's press parity at real personal cost, yet Martha is now furious and cornered two hours before Halvorsen walks down St. Mark's aisle.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel sits squarely at chair four backing Rafael and Simone's authored text against Lindholm's commercial spin.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Nadia buys a standing-room ticket to witness Cue Forty-Two live alongside Halvorsen at 3:00 PM.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "Collides head-on with trg_ensemble_press_parity and trg_billing_parity_lock as Rafael puts the $150K demotion bribe onto the NYT record.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Simone places Greg's stamped Equity archive receipt directly onto the walnut table in front of Nadia Osei.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Restored from suppressed to active as Julian publicly confesses his Friday breach and hands the floor cleanly to Rafael and Simone.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Still formally locked offstage, yet Simone unmistakably registers Julian putting his ego on the blade in public.",
                },
            ],
            "who_knows_what": {
                "npc_nadia": {
                    "knows": [
                        "Julian confessed Friday's two knuckle-taps were cheap ego rather than a hypnotic cue",
                        "Julian permanently deeded his tarnished brass lighter into Actors' Equity archive custody",
                        "Arthur Lindholm offered $150,000 to demote Rafael and display the lighter under glass",
                        "Peter Halvorsen claimed row-six comps for today's 3:00 PM matinee without Martha's knowledge",
                    ],
                    "falsely_believes": [
                        "Martha Rosen may try to pull the interview quotes through her publicist before evening",
                    ],
                    "hides": [
                        "Genuine editorial respect for a director who dismantled his own lucrative myth straight into a live mic",
                    ],
                    "must_not_know": [
                        "Simone's private Boston wedding history behind Friday's vestibule phrasing",
                    ],
                    "nested_tom": [
                        "Nadia believes Martha is about to explode at Arthur Lindholm before three o'clock curtain",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Julian refused Lindholm's $150K bonus, exposed the rider to the cast, and deeded the lighter to Equity",
                        "Rafael just told the New York Times that Peter Halvorsen is sitting in row six at 3:00 PM under Lindholm's investor comps",
                    ],
                    "falsely_believes": [
                        "Rafael might be exaggerating Halvorsen's row-six comp manifest until she verifies it with Claire",
                    ],
                    "hides": [
                        "Cold, white-hot fury at Arthur Lindholm bypassing her in her own theater a second time",
                    ],
                    "must_not_know": [
                        "That Lindholm is already preparing to yank London West End co-financing if Paragraph 7 triggers",
                    ],
                    "nested_tom": [
                        "Martha believes Julian and the cast just boxed her into choosing between her financier and her own authority as lead producer",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Julian just ate public humiliation on the record without spinning a single syllable or dragging Boston into print",
                        "Nadia Osei is watching today's 3:00 PM matinee live from standing room",
                    ],
                    "falsely_believes": [
                        "Martha will still side with Lindholm's checkbook when Halvorsen walks through the lobby doors",
                    ],
                    "hides": [
                        "A sharp, undeniable thaw beneath her armor watching Julian protect her privacy and Rafael's name simultaneously",
                    ],
                    "must_not_know": [
                        "What Julian feels behind his calm posture at the table",
                    ],
                    "nested_tom": [
                        "Simone believes Martha's shocked face in the doorway proves Lindholm kept Halvorsen's seats secret from her",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Nadia Osei now has Lindholm's demotion offer and Halvorsen's row-six comps on tape",
                        "Martha was genuinely blindsided by Halvorsen's seats",
                    ],
                    "falsely_believes": [
                        "This story guarantees Lindholm will withdraw his threats quietly",
                    ],
                    "hides": [
                        "Pure electric vindication claiming the microphone at four chairs",
                    ],
                    "must_not_know": [
                        "How Lindholm plans to retaliate during Critics' Week",
                    ],
                    "nested_tom": [
                        "Rafael believes Halvorsen is walking into a buzzsaw at three o'clock",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian restored Four-Chair Press Parity cleanly and Simone cited his exact four words ('You knew I would') on record",
                    ],
                    "falsely_believes": [
                        "Martha is now furious enough to fracture permanently with Lindholm before five o'clock",
                    ],
                    "hides": [
                        "Quiet awe watching Julian swallow his own legend alive without blinking",
                    ],
                    "must_not_know": [
                        "Lindholm's West End threat",
                    ],
                    "nested_tom": [
                        "Daniel believes Nadia's follow-up will turn St. Mark into the most talked-about ethical showdown on Broadway",
                    ],
                },
            },
            "cause_and_effect": "Greg Okafor sealed the brass lighter and billing lock in Beat 42 -> Because of that, when Nadia Osei replays Friday's knuckle-tap waveform, Julian confesses his vanity outright on the record and hands the floor to Rafael and Simone to expose Lindholm's rider and Halvorsen's secret row-six comps -> Irreversible consequence: Nadia pivots her entire Times story onto financier sabotage, Martha realizes Lindholm went behind her back again, and the Four-Chair Press Compact fires back to life.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia",
                    "obvious_cliche_reaction": "Stays skeptical and insists Julian is still secretly manipulating the cast.",
                    "original_chosen_reaction": "Instantly recognizes genuine news gold—a director killing his own lucrative myth on tape while a financier tries to buy out his cast—and buys a standing-room matinee ticket.",
                    "new_light_reframe": "Rewards Julian's costly honesty with real journalistic integrity rather than cartoon cynicism.",
                    "voice_fingerprint_check": "Crisp investigative NYT rhythm ('Hold everything', 'Forget the Architect of Silence').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Screams at Julian and fires him immediately in front of the press.",
                    "original_chosen_reaction": "Tries to shut down confidential contract talk cleanly, then freezes cold the instant she hears 'row six today at three', realizing Lindholm humiliated her too.",
                    "new_light_reframe": "Sets up Martha's realistic producer pivot driven by fierce territorial dignity rather than sudden saintliness.",
                    "voice_fingerprint_check": "Sharp Broadway producer cadence ('Nadia, off the record for one second', 'Row six? Today at three?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Strange, clean exhale beneath the public burn—speaking the worst truth about himself aloud removes every handle anyone could ever pull against him.",
                    "whole_life_pressure": "Two hours and forty-five minutes until Peter Halvorsen takes Row Six.",
                    "sensory_perceptions": {
                        "sight": "Red LED blinking steady beside Nadia's laptop; Martha frozen pale in the glass doorway.",
                        "hearing": "The two dry knuckle-taps replaying from Friday, followed by Simone citing Daniel's four words.",
                        "touch_and_kinesthetics": "Warm walnut tabletop steady under both open palms.",
                        "smell": "Fresh tea and floor wax.",
                        "taste": "Dry mouth from speaking straight into the mic.",
                    },
                    "triggered_memories": ["Sitting in this exact chair forty-nine hours ago tapping walnut twice to win Arthur Lindholm's smile."],
                    "emotions": {
                        "surface_emotion": "stripped_unflinching_candor",
                        "hidden_underlying_emotion": "fierce_relief_killing_the_svengali_mask_for_good",
                    },
                    "needs": ["Intercept Martha cleanly before 3:00 PM matinee and keep the cast steady as Halvorsen arrives"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Journalist's blood racing at spotting a far bigger, truer Broadway power story.",
                    "whole_life_pressure": "Needs to call her arts editor immediately on the marble stairs to hold space for Sunday evening online.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's crisp blue Equity vault stamp resting on polished walnut.",
                        "hearing": "Martha's startled stammer proving Lindholm bypassed his own lead producer.",
                        "touch_and_kinesthetics": "Spiral notebook snapping neatly closed between her fingers.",
                        "smell": "Warm coffee steam.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["The smug certainty in the anonymous Chicago consultant's voice on Thursday afternoon."],
                    "emotions": {
                        "surface_emotion": "cool_electrified_focus",
                        "hidden_underlying_emotion": "triumphant_editorial_clarity",
                    },
                    "needs": ["Witness Sunday's 3:00 PM matinee live from standing room and watch Halvorsen in Row Six"],
                    "intentions": "Buy a standing-room pass downstairs and verify every detail of Lindholm's rider and Halvorsen's seats.",
                    "internal_monologue": "He actually killed his own myth straight into my mic, and Martha Rosen had no idea Halvorsen was comped into row six. Wait until my editor hears this tape.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Territorial producer fury overriding financial caution—nobody smuggles a replacement director into her house behind her back.",
                    "whole_life_pressure": "Must check the box-office VIP manifest immediately before Lindholm steps out of his town car.",
                    "sensory_perceptions": {
                        "sight": "Rafael pointing squarely toward the glass doors while Nadia's recorder catches every syllable.",
                        "hearing": "The exact words 'Arthur Lindholm's investor comps' ringing clear across the lounge.",
                        "touch_and_kinesthetics": "Hard leather spine of her folio digging into her knuckles.",
                        "smell": "Cold draft from the marble stairwell.",
                        "taste": "Bitter bile of being blindsided.",
                    },
                    "triggered_memories": ["Lindholm smiling smoothly Thursday lobby when he casually dropped Halvorsen's name from the St. Regis."],
                    "emotions": {
                        "surface_emotion": "stiff_controlled_shock",
                        "hidden_underlying_emotion": "volcanic_betrayed_rage_at_lindholm",
                    },
                    "needs": ["Verify the Row Six box-office manifest with Claire right now"],
                    "intentions": "March straight downstairs to box office and confront Claire for the signed comp sheet before Halvorsen arrives.",
                    "internal_monologue": "First the St. Regis behind my back, and now Arthur Lindholm hands Peter Halvorsen row-six seats in my theater without a phone call? Over my dead body.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Protective wall trembling half an inch under the sheer weight of Julian's unsparing honesty—held back only by steady self-discipline.",
                    "whole_life_pressure": "Half-hour matinee call arrives in two hours and fifteen minutes.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping his eyes dead level on Nadia without looking once at her for praise.",
                        "hearing": "His flat, unvarnished confession stripping away twenty years of director armor.",
                        "touch_and_kinesthetics": "Warm china saucer steady under her fingertips.",
                        "smell": "Clean walnut polish.",
                        "taste": "Warm water.",
                    },
                    "triggered_memories": ["Standing in the brick stairwell Friday swearing she would watch what he did when his own neck was on the block."],
                    "emotions": {
                        "surface_emotion": "poised_razor_clarity",
                        "hidden_underlying_emotion": "deep_unmistakable_stirring_of_trust",
                    },
                    "needs": ["Stay grounded through Sunday matinee and hold Cue Forty-Two clean under Halvorsen's gaze"],
                    "intentions": "Head downstairs for lunch with Rafael and prepare for 3:00 PM curtain.",
                    "internal_monologue": "He did not dodge a single inch of that tape. He put his whole reputation on the wood, protected Boston without naming it, and handed Rafael the mic. Do not soften yet, Simone. Watch three o'clock first.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure adrenaline surge finally speaking as an equal co-lead on the New York Times record.",
                    "whole_life_pressure": "Needs real protein before matinee curtain.",
                    "sensory_perceptions": {
                        "sight": "Martha Rosen going dead pale inside the glass doors.",
                        "hearing": "Nadia's pen flying across paper as he names Lindholm's $150,000 bribe.",
                        "touch_and_kinesthetics": "Forearms resting solid and relaxed along the walnut table.",
                        "smell": "Fresh coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Being shrunk down to two sentences in Nadia's Friday column."],
                    "emotions": {
                        "surface_emotion": "sharp_fearless_command",
                        "hidden_underlying_emotion": "deep_solidarity_with_julian_and_simone",
                    },
                    "needs": ["Eat cleanly and nail Cue Forty-Two in front of Halvorsen and Nadia at 3:00 PM"],
                    "intentions": "Grab lunch with Simone and walk onto the porch at 3:00 PM completely unshakeable.",
                    "internal_monologue": "Wait until Peter Halvorsen realizes Nadia Osei is standing in the back of the house watching him try to rattle us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Aristocratic anticipation enjoying the theater of returning to St. Mark's sixth row.",
                    "whole_life_pressure": "Town car is inching down Eighth Avenue toward West 44th Street.",
                    "sensory_perceptions": {
                        "sight": "Midtown traffic crawling past theater marquees.",
                        "hearing": "Arthur Lindholm's smooth voice checking his watch beside him in the back seat.",
                        "touch_and_kinesthetics": "Heavy silver fountain pen resting cool inside his breast pocket.",
                        "smell": "Leather upholstery and cedar cologne.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Listening to Julian's cast hold silence through his chair scrape on Wednesday night."],
                    "emotions": {
                        "surface_emotion": "suave_confident_amusement",
                        "hidden_underlying_emotion": "sharp_curiosity_testing_whether_julian_cracked",
                    },
                    "needs": ["Walk down St. Mark's center aisle at 2:40 PM and watch the cast tighten"],
                    "intentions": "Take Row Six beside Arthur Lindholm and gauge whether Friday's onstage crack widens today.",
                    "internal_monologue": "Arthur thinks five hundred seats and a row-six shadow will break Kaczmarek by five o'clock. Let us see whether the boy still has nerves.",
                    "offscreen_activity": "Rides down Eighth Avenue beside Arthur Lindholm toward St. Mark Repertory for the 3:00 PM matinee, completely unaware Julian just confessed on Nadia's tape and vaulted the brass lighter at Equity.",
                },
            ],
        },
        "screenplay_beat": {"script": script43},
        "player_handoff": {
            "active_dilemma": "You dismantled your own Svengali myth on Nadia Osei's live tape and Martha just learned Lindholm comped Peter Halvorsen into Row Six behind her back.",
            "prompt": "Jump forward to 2:40 PM at St. Mark's rear aisle twenty minutes before Sunday matinee curtain as Claire hands Martha the verified VIP manifest and Peter Halvorsen walks through the brass lobby doors beside Arthur Lindholm.",
        },
    }

    # =========================================================================
    # BEAT 44: Sun Nov 15, 2026 - 14:40:00Z (+2 hours 25 minutes)
    # Rear auditorium aisle & stage-left crossover, 20 minutes to Sunday 3:00 PM curtain.
    # Claire hands Martha the box-office VIP manifest proving Halvorsen's row-six comps.
    # Arthur Lindholm and Peter Halvorsen walk straight down the center aisle!
    # =========================================================================
    p44 = (
        "I step forward two hours and twenty-five minutes to Sunday afternoon at 2:40 PM beside the velvet "
        "rear-aisle rope of St. Mark Repertory as five hundred matinee patrons stream into the orchestra and "
        "Nadia Osei slips quietly into the rear standing rail with her spiral pad. When Martha Rosen storms up "
        "clutching Claire's printed VIP box-office manifest just as the brass lobby doors swing wide for Arthur "
        "Lindholm and Peter Halvorsen, I keep my hands lightly in my coat pockets without raising my voice and "
        "say straight to Martha and Arthur alike: "
        '"Save the fireworks for five-thirty, Martha. Claire already verified every single seat: five hundred '
        'of five hundred sold out, zero empty rows, and two investor comps in row six claimed directly under '
        'Arthur\'s signature without a call to your office. Welcome back to Forty-Fourth Street, Peter. Enjoy '
        'your seats, keep your phones off, and do not touch a single chair leg when Act Two goes quiet."'
    )
    script44 = "\n".join([
        "INT. ST. MARK REPERTORY - REAR AUDITORIUM AISLE - AFTERNOON",
        "",
        "Chandelier light warms five hundred filing patrons. Beside the rear standing rail, Nadia Osei watches silently with her spiral pad. Martha Rosen grips Claire's printed VIP comp sheet as the brass doors swing open for Arthur Lindholm and Peter Halvorsen.",
        "",
        "JULIAN",
        "Save the fireworks for five-thirty, Martha. Claire already verified every single seat: five hundred of five hundred sold out, zero empty rows, and two investor comps in row six claimed directly under Arthur's signature without a call to your office. Welcome back to Forty-Fourth Street, Peter. Enjoy your seats, keep your phones off, and do not touch a single chair leg when Act Two goes quiet.",
        "",
        "Arthur Lindholm pauses effortlessly beside the velvet rope, brushing one speck of rain off his camel cuff while offering Martha a smooth, unhurried smile.",
        "",
        "LINDHOLM",
        "Easy, Martha. An investor is entitled to two house comps to watch his own equity perform, and Peter happened to have a free Sunday layover. No need to look dramatic in front of the ticket holders.",
        f"""Though I did hear you held an unscheduled coffee chat with Nadia Osei upstairs at noon, Julian. Bold move trying to renegotiate my syndicate rider through the arts section before Monday morning. {sc("M", "person_or_agent", "npc_lindholm", 50, {"emotional": "confident_transactional_leverage -> cool_cutting_displeasure", "knowledge_gained": "Heard Julian spoke to Nadia Osei at noon and realized Martha discovered Halvorsen's row-six comps"}, "Arthur Lindholm arrived at St. Mark with Halvorsen and registered Martha's cold fury")}""",
        "",
        "Martha steps one crisp pace into Lindholm's path, voice dropping low enough that only the four of them and Claire's headset catch its steel edge.",
        "",
        "MARTHA",
        f"""Do not patronize me in my own aisle, Arthur. You met Peter at the St. Regis Thursday behind my back, and today you printed his name on row-six comps without clearing my box office. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "blindsided_executive_alarm -> icy_territorial_revolt", "social_relational": "openly_challenged_lindholm_over_bypassing_producer_authority"}, "Martha Rosen confronted Arthur Lindholm openly in the St. Mark aisle over Halvorsen's secret comps")}""",
        "We discuss your investor manners onstage at five-twenty sharp after curtain. Take your seats before my house manager calls five minutes.",
        "",
        "Peter Halvorsen lifts his gaze smoothly past Martha toward Julian, his dry half-smile lingering with genuine curiosity.",
        "",
        "HALVORSEN",
        f"""Relax, Julian. I am not scraping a single chair leg today. I paid my own airfare back from Chicago strictly because Arthur swore your cast cracked on Friday night and wanted a second look. {sc("M", "person_or_agent", "npc_halvorsen", 25, {"location": "row_six_auditorium", "emotional": "icy_aristocratic_exit -> poised_predatory_curiosity"}, "Peter Halvorsen arrived in the St. Mark auditorium to test the cast from row six")}""",
        "Let us see whether you actually put the mirror back together, or whether five hundred people are about to watch another knife fight.",
        "",
        "Lindholm and Halvorsen glide smoothly down the crimson center aisle toward row six. Beside Julian, Claire taps her headset mic as Simone's clear voice drifts softly across the stage-management channel.",
        "",
        "CLAIRE",
        "Fifteen minutes to curtain, Julian. Box office just locked final count: five hundred paid plus sixteen standing room, one hundred point zero percent capacity. And Simone just asked me to relay one line from the wings before house goes to half: keep your hands off the console, stay in the booth, and watch us handle row six.",
    ])

    beat44 = {
        "turn_metadata": {
            "beat_id": 44,
            "scene_title": "Row Six Walks In",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-15T14:40:00Z",
            "in_world_day_label": "Sunday, Nov 15, 2026 | 2:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from Sunday 12:15:00Z mezzanine lounge to Sunday 14:40:00Z rear auditorium aisle, 20 minutes before 3:00 PM matinee curtain.",
            "why_cut_here": "Brings Peter Halvorsen and Arthur Lindholm physically into Row Six, triggers Martha's fierce territorial break with Lindholm right in front of Julian and Nadia Osei, verifies 100.0% Sunday matinee capacity toward Paragraph 7, and cuts right on Simone's confident backstage message before Cue Forty-Two.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Lindholm and Halvorsen want to intimidate the house from Row Six; Martha wants to reassert sovereignty over her own theater; Simone and Rafael want Julian strictly hands-off while they reclaim the porch live.",
                    "what_if_they_fail": "If the cast tightens under Halvorsen's gaze, Lindholm argues the company is unstable regardless of ticket sales.",
                    "why_now": "Fifteen minutes until Sunday's decisive 3:00 PM matinee curtain rises.",
                },
                "value_charge_flip": "producer_alliance: martha_and_lindholm_united -> visibly_cracked_in_aisle",
                "active_opposition_and_clock": "Arthur Lindholm and Peter Halvorsen seated center-left in Row Six; Nadia Osei watching live from the rear standing rail.",
                "someone_behaves_badly": "Arthur Lindholm dismisses Martha's authority as 'looking dramatic in front of ticket holders,' while Halvorsen needles Julian aloud about Friday's onstage knife fight.",
            },
            "core_problem": "IS: All four rival camps—Lindholm/Halvorsen in Row Six, Martha in Row Four, Nadia at the rail, and the cast backstage—are now locked inside one sold-out theater for two hours. SHOULD: Live unassisted craft must settle what contracts and press statements cannot.",
            "pressure_and_dilemma": "Julian cannot step onstage or speak a word to Simone and Rafael before curtain; everything now hangs on whether their restored trust holds straight through Halvorsen's live Row-Six presence.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Armed in Claire's binder as Halvorsen takes Row Six, blocking any post-matinee timing edits.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Counting down toward live Act Two Cue Forty-Two directly in front of Peter Halvorsen and Nadia Osei.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "Box office confirms 100.0% Sunday matinee capacity—the exact final requirement to void this rider under Paragraph 7 at 5:20 PM.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Silently armed behind Claire's desk; Lindholm still does not know the brass lighter is already inside Actors' Equity archive vault.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei observes live from the standing rail after the restored four-chair interview.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone relays her crisp message strictly through Claire's headset—zero personal softening yet, total artistic focus.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Claire's box-office manifest proves Arthur Lindholm comped Halvorsen into Row Six without telling her",
                        "Sunday matinee is 100.0% sold out plus sixteen standing-room tickets",
                    ],
                    "falsely_believes": [
                        "She can still make Lindholm apologize privately at 5:20 PM and keep his West End money intact",
                    ],
                    "hides": [
                        "Cold fury preparing to put Lindholm in his place onstage after curtain",
                    ],
                    "must_not_know": [
                        "That Greg Okafor is already returning at 5:15 PM with Daniel's Paragraph 7 solidarity filing",
                    ],
                    "nested_tom": [
                        "Martha believes Julian is quietly enjoying watching her fight Lindholm",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "Julian met with Nadia Osei upstairs at noon",
                        "Martha is visibly furious over Halvorsen's row-six seats",
                    ],
                    "falsely_believes": [
                        "Julian still holds the brass lighter in Claire's drawer and lacks unified company signatures for Paragraph 7",
                    ],
                    "hides": [
                        "Contingency plan to pull London West End co-financing if Julian somehow blocks the domestic rider",
                    ],
                    "must_not_know": [
                        "That Greg Okafor already archived the brass lighter permanently at 10:32 AM and Rafael put the $150K bribe on Nadia's tape",
                    ],
                    "nested_tom": [
                        "Lindholm believes Halvorsen's visible presence in Row Six will rattle Rafael into another early step",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Friday night's Cue Forty-Two fractured into a brittle five-count clash",
                        "Nadia Osei is watching from the back standing rail",
                    ],
                    "falsely_believes": [
                        "One subtle acoustic nudge on count two from Row Six will expose whether Rafael and Simone are still fragile",
                    ],
                    "hides": [
                        "Genuine artistic itch to test whether Julian's cast actually conquered the porch honestly",
                    ],
                    "must_not_know": [
                        "That Julian permanently buried the brass lighter and confessed his Friday vanity on Nadia's live tape",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian is sweating behind the rear booth glass right now",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Box office locked 100.0% capacity (500 seats + 16 standing room)",
                        "Martha just snapped openly at Lindholm in the aisle",
                    ],
                    "falsely_believes": [
                        "Halvorsen will sit quietly in Row Six after Julian warned him off chair legs",
                    ],
                    "hides": [
                        "Electric anticipation calling a show with this much raw history sitting inside the room",
                    ],
                    "must_not_know": [
                        "That Halvorsen has a heavy silver click-pen tucked inside his breast pocket",
                    ],
                    "nested_tom": [
                        "Claire believes Simone and Rafael are locked in cleaner than Thursday night",
                    ],
                },
            },
            "cause_and_effect": "Rafael exposed Halvorsen's secret row-six comps on Nadia's tape in Beat 43 -> Because of that, Martha confronts Lindholm directly in the rear aisle when he and Halvorsen arrive while Claire certifies 100.0% Sunday matinee capacity -> Irreversible consequence: The producer-financier front cracks publicly minutes before curtain as Halvorsen takes Row Six to test Simone and Rafael live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Sneers like a cartoon villain promising to steal Julian's job by five o'clock.",
                    "original_chosen_reaction": "Admits cleanly he paid his own airfare back from Chicago purely to see if Julian fixed Friday's mirror or if five hundred people are about to watch another knife fight.",
                    "new_light_reframe": "Makes Halvorsen a formidable, cultured rival whose artistic test feels genuinely dangerous.",
                    "voice_fingerprint_check": "Polished Chicago-aristocrat irony ('I am not scraping a single chair leg today', 'put the mirror back together').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Meekly defers to her lead financier in the aisle.",
                    "original_chosen_reaction": "Steps straight into Lindholm's path, refuses to be patronized in her own house, and summons him onstage at 5:20 PM sharp.",
                    "new_light_reframe": "Honors Martha's 25-year Broadway producer pride and sets up a fierce three-way showdown after curtain.",
                    "voice_fingerprint_check": "Commanding executive snap ('Do not patronize me in my own aisle, Arthur', 'before my house manager calls five minutes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Calm detachment watching Lindholm and Halvorsen play an old power script while the floor has already shifted beneath them.",
                    "whole_life_pressure": "Two hours until the biggest single Act Two silence of his career.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen's tailored camel coat gliding down the crimson aisle toward Row Six; Nadia Osei motionless at the rail.",
                        "hearing": "House murmur swelling under the St. Mark chandelier; Claire reading Simone's crisp message.",
                        "touch_and_kinesthetics": "Hands resting warm and steady inside his wool coat pockets.",
                        "smell": "Velvet drapery, faint rain, lobby brass polish.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Halvorsen's chair scraping across rehearsal wood during Greg's Wednesday inspection."],
                    "emotions": {
                        "surface_emotion": "cool_unhurried_composure",
                        "hidden_underlying_emotion": "quiet_faith_in_simone_and_rafael",
                    },
                    "needs": ["Stand silent in Claire's booth and let Simone and Rafael own Cue Forty-Two completely"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Pride stung raw by Lindholm talking down to her in front of Julian and Nadia Osei.",
                    "whole_life_pressure": "Must hold her composure through two hours of theater before tearing into Lindholm at 5:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Arthur's smooth, dismissive smile beside the velvet rope.",
                        "hearing": "Claire confirming 100.0% paid capacity behind her.",
                        "touch_and_kinesthetics": "Printed box-office manifest crumpled neatly inside her right palm.",
                        "smell": "Lindholm's cedar cologne.",
                        "taste": "Bitter mint.",
                    },
                    "triggered_memories": ["Building her reputation on 44th Street twenty years before Lindholm ever bought a theater share."],
                    "emotions": {
                        "surface_emotion": "clipped_executive_frost",
                        "hidden_underlying_emotion": "white_hot_territorial_resolve",
                    },
                    "needs": ["Watch whether the cast holds Act Two clean, then reclaim total command of her theater at 5:20 PM"],
                    "intentions": "Take row four and watch both the porch and row six like a hawk.",
                    "internal_monologue": "Look dramatic in front of ticket holders? Wait until five-twenty, Arthur. Nobody brings a replacement director into my aisle behind my back.",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Mild annoyance at Martha's flare-up offset by confidence in his $1.8M leverage.",
                    "whole_life_pressure": "Syndicate partners expect a brief Monday morning update on extension terms.",
                    "sensory_perceptions": {
                        "sight": "Packed crimson orchestra rows confirming massive ticket demand.",
                        "hearing": "Julian sounding eerily calm for a man facing a Tuesday deadline.",
                        "touch_and_kinesthetics": "Smooth wool lapel resting crisp under his cuff.",
                        "smell": "Old theater cedar and perfume.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Julian refusing to touch the gold pen yesterday afternoon."],
                    "emotions": {
                        "surface_emotion": "suave_unruffled_polish",
                        "hidden_underlying_emotion": "sharp_suspicion_julian_built_a_hidden_counterplay",
                    },
                    "needs": ["See how the cast reacts to Halvorsen in Row Six and assess Martha's mood at 5:20 PM"],
                    "intentions": "Take Row Six beside Halvorsen and watch Act Two closely.",
                    "internal_monologue": "Too calm. Julian is never this quiet unless he thinks he found a clause. Fine—we read the fine print together at five-twenty.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Artistic rivalry mixed with cool experimental curiosity.",
                    "whole_life_pressure": "Booked on the 8:40 PM return flight from LaGuardia unless Martha changes her mind tonight.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei standing intently at the rear rail with her pad ready.",
                        "hearing": "Julian's quiet jab about chair legs landing neatly.",
                        "touch_and_kinesthetics": "Cool weight of his heavy silver pen inside his breast pocket.",
                        "smell": "Warm house velvet.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching five hundred empty seats go electric Wednesday night when Simone refused to blink."],
                    "emotions": {
                        "surface_emotion": "dry_cultured_amusement",
                        "hidden_underlying_emotion": "genuine_curiosity_testing_real_vs_brittle_craft",
                    },
                    "needs": ["Test the live silence in Act Two with one quiet acoustic pulse from Row Six"],
                    "intentions": "Sit center-left in Row Six and see whether Simone and Rafael hold genuine flow or shatter.",
                    "internal_monologue": "No chair legs, Julian. Just two clean clicks of a silver pen on count two. If they hold through that without turning to ice, you actually beat me fair.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Peak game-day command locking every detail in sync.",
                    "whole_life_pressure": "House manager signaling twelve minutes to curtain.",
                    "sensory_perceptions": {
                        "sight": "Every single orchestra and balcony seat filling clean to capacity.",
                        "hearing": "Simone's steady voice over headset channel two.",
                        "touch_and_kinesthetics": "Headset wire tucked cleanly behind her collar.",
                        "smell": "Warm bulb dust and fresh Playbills.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Calling Thursday's First Preview curtain when five hundred voices dropped silent."],
                    "emotions": {
                        "surface_emotion": "crisp_confident_focus",
                        "hidden_underlying_emotion": "fierce_pride_in_her_company",
                    },
                    "needs": ["Get up to the booth and call a spotless Sunday matinee"],
                    "intentions": "Lock house doors at 3:00 PM sharp and log certified 100.0% capacity for Greg Okafor.",
                    "internal_monologue": "Five hundred sixteen bodies in the house, Nadia at the rail, Halvorsen in row six, and Martha ready to bite Lindholm's head off. Places, everybody.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure competitive flow rising clean above personal ache.",
                    "whole_life_pressure": "Adjusting her black shawl pin before five-minute call.",
                    "sensory_perceptions": {
                        "sight": "Rafael flexing his wrists quietly across the stage-left wing.",
                        "hearing": "House murmur swelling warm behind the heavy gold curtain.",
                        "touch_and_kinesthetics": "Smooth wooden porch rail solid beneath her left palm.",
                        "smell": "Stage rosin and warm wood.",
                        "taste": "Warm water.",
                    },
                    "triggered_memories": ["Standing under bright loft fluorescents nine mornings ago with zero tricks left in the room."],
                    "emotions": {
                        "surface_emotion": "serene_focused_readiness",
                        "hidden_underlying_emotion": "electric_anticipation_to_reclaim_the_porch_clean",
                    },
                    "needs": ["Hold shared, unforced breath with Rafael straight through whatever Halvorsen tries in Row Six"],
                    "intentions": "Step onto her opening mark and trust Rafael completely.",
                    "internal_monologue": "Let Peter Halvorsen watch from row six. Today is not Friday's knife fight; today is the real play.",
                    "offscreen_activity": "Takes her opening wing mark beside Rafael before five-minute call, exchanging one calm, grounded nod ahead of curtain.",
                },
            ],
        },
        "screenplay_beat": {"script": script44},
        "player_handoff": {
            "active_dilemma": "Arthur Lindholm and Peter Halvorsen have taken Row Six, Martha is simmering in Row Four, Nadia Osei stands at the rear rail, and certified box office sits at 100.0% capacity.",
            "prompt": "Jump forward to 4:48 PM inside Claire's dark lighting booth as Act Two reaches Cue Forty-Two live in front of five hundred sixteen witnesses—how do you hold the line from the booth?",
        },
    }

    return [
        (p41, beat41),
        (p42, beat42),
        (p43, beat43),
        (p44, beat44),
    ]


def build_chunk_05_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 45-48: Live Cue 42 under Halvorsen's Row-Six test, Paragraph 7 Rider Voiding + West End counter-bomb, Monday NYT & Hannah Doyle reveal, Surrender of the God-Mic."""

    # =========================================================================
    # BEAT 45: Sun Nov 15, 2026 - 16:48:00Z (+2 hours 8 minutes)
    # Rear lighting booth during Sunday Matinee Act Two Cue Forty-Two.
    # MULTI-RULE COLLISION: trg_three_count_porch_silence FIRES live x
    # trg_guild_comma_firewall x trg_lindholm_extension_rider (100% Sunday box office).
    # Halvorsen clicks his heavy silver pen twice on count two from Row Six!
    # Simone & Rafael hold genuine living flow together (not Friday's brittle freeze).
    # =========================================================================
    p45 = (
        "I fast-forward two hours and eight minutes to Sunday afternoon at 4:48 PM inside Claire's dark "
        "lighting booth as five hundred sixteen people sit breathless under Amber Nine for Act Two's porch "
        "climax, with Peter Halvorsen and Arthur Lindholm centered in row six, Martha motionless in row four, "
        "and Nadia Osei gripping her spiral pad at the standing rail. Standing two feet behind Claire's console "
        "with both hands clasped quietly behind my back so I cannot touch a single slider, I murmur softly "
        "beside Daniel as Rafael steps cleanly to the wooden sill: "
        '"Watch row six on count two, Daniel. Peter did not fly back from Chicago just to applaud polite '
        'blocking. Whatever noise comes out of seat six-oh-four, nobody in this booth moves a millimeter."'
    )
    script45 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & BOOTH - AFTERNOON",
        "",
        "Amber Nine narrows onto the clapboard porch. Five hundred sixteen silhouettes lean forward in velvet dark. Inside the rear booth, Julian stands two feet behind Claire's console beside Daniel, hands clasped behind his back.",
        "",
        "JULIAN",
        "Watch row six on count two, Daniel. Peter did not fly back from Chicago just to applaud polite blocking. Whatever noise comes out of seat six-oh-four, nobody in this booth moves a millimeter.",
        "",
        "Down on the apron, Rafael halts clean at the painted wooden sill, voice resonant, unhurried, and completely open toward Simone.",
        "",
        "RAFAEL",
        f"""You left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye. {sc("N", "rule_or_effect", "trg_three_count_porch_silence", 75, {"activation_status": "active -> firing", "intensity_level": "healed_sunday_matinee_flow_through_halvorsen_pen_click"}, "Rafael delivered the porch-light line live on Sunday matinee, firing the Three-Count Porch Threshold Pact before Halvorsen, Lindholm, and Nadia Osei", trigger_id="trg_three_count_porch_silence", targets=["npc_simone", "npc_rafael", "pc_julian"])}""",
        "",
        "Count one drops warm and deep across the entire house. Halfway through count two, two sharp metallic pen clicks snap crisp from row six, seat four, where Peter Halvorsen rests his silver pen against his Playbill.",
        "",
        "Up on the wood, neither Rafael nor Simone shifts an inch toward row six or hardens into Friday's ice. Rafael breathes evenly, shoulders soft and present; Simone holds his gaze with quiet, devastating communion as count three finishes clean and unhurried.",
        "",
        "SIMONE",
        f"""No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would. {sc("M", "person_or_agent", "npc_simone", 75, {"artistic_flow": "brittle_weaponized_precision -> luminous_shared_ensemble_flow", "emotional": "startled_deep_recognition -> transcendent_grounded_command"}, "Simone and Rafael absorbed Halvorsen's double pen-click in living communion, fully healing Friday's fracture")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Blackout. Sound out.",
        "",
        "Pitch darkness holds five hundred sixteen strangers completely motionless for six full seconds before the entire auditorium climbs upward in a thunderous, sustained ovation.",
        "",
        "In the rising house lights, Peter Halvorsen slips his silver pen slowly back into his jacket and offers one quiet, involuntary nod toward the apron before turning cool eyes up toward the rear booth. Beside him, Arthur Lindholm sits motionless, applauding not once.",
        "",
        "DANIEL",
        f"""Two metallic clicks right on count two, just like your old brass lighter, and they did not even turn cold. They breathed straight through him like he was a draft under a door. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "sharp_unsentimental_scrutiny -> fierce_vindicated_triumph", "social_relational": "fully_restored_solidarity_ahead_of_paragraph_seven_showdown"}, "Daniel witnessed Simone and Rafael conquer Halvorsen's live row-six provocation in pure artistic flow")}""",
        "And look at the rear rail, Julian: Nadia Osei is not writing anymore. She is clapping.",
        "",
        "CLAIRE",
        f"""House manager just transmitted certified Sunday matinee grosses to my console phone: five hundred sixteen tickets, one hundred point zero percent capacity across all four weekend shows. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "fierce_solidarity_command -> incandescent_unshakeable_flow", "social_relational": "fully_restored_onstage_brotherhood_with_simone"}, "Rafael held exact three-count breath through Halvorsen's live provocation")}""",
        "Greg Okafor just texted from Forty-Fourth Street: he is walking through the stage door now with stamped union copies of Paragraph Seven. Martha wants everybody on the mainstage at five-twenty sharp.",
    ])

    beat45 = {
        "turn_metadata": {
            "beat_id": 45,
            "scene_title": "Three Counts in Front of Chicago",
            "location_id": "lighting_booth",
            "in_world_timestamp": "2026-11-15T16:48:00Z",
            "in_world_day_label": "Sunday, Nov 15, 2026 | 4:48 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 8 minutes",
            "calendar_check": "Advances monotonically +2h 8m from Sunday 14:40:00Z aisle through Act One, intermission, and Act Two Cue Forty-Two live climax at 16:48:00Z.",
            "why_cut_here": "Delivers the live theatrical payoff to both Rafael's Friday fracture and Halvorsen's row-six return—Halvorsen tests them with a double metallic pen-click echoing Julian's old lighter/knuckle cues, Simone and Rafael conquer it in warm, living ensemble flow rather than brittle combat, Nadia Osei actually applauds, and Claire locks 100.0% certified Sunday box office as Greg arrives for the 5:20 PM Paragraph 7 showdown.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen wants to expose brittle control behind Julian's silence; Simone and Rafael want to prove their shared craft needs neither a lighter nor a director; Claire and Greg need certified 98%+ Sunday grosses to trigger Paragraph 7.",
                    "what_if_they_fail": "Any crack under Halvorsen's double click hands Lindholm ammunition to claim the company cannot survive Critics' Week.",
                    "why_now": "Live Sunday matinee Cue Forty-Two before Halvorsen, Lindholm, Martha, and Nadia Osei has zero retakes.",
                },
                "value_charge_flip": "onstage_artistic_truth: brittle_friday_combat -> transcendent_living_communion",
                "active_opposition_and_clock": "Halvorsen's deliberate double pen-click on count two from Row Six; 5:20 PM onstage reckoning with Lindholm and Martha arriving in 32 minutes.",
                "someone_behaves_badly": "Peter Halvorsen deliberately clicks his heavy silver pen twice on count two from seat 604—mimicking Julian's old lighter and knuckle cues to try to snap Simone back into defensive ice.",
            },
            "core_problem": "IS: Pure uncoerced artistic flow just defeated every psychological trigger and rival distraction in the room, locking 100.0% Sunday capacity. SHOULD: Earning real artistic communion beats every parlor trick ever invented, yet Arthur Lindholm is still sitting stone-faced in Row Six with a multi-million-dollar syndicate.",
            "pressure_and_dilemma": "The company now holds every legal piece needed to trigger Paragraph 7 in thirty-two minutes, yet forcing a proud financier like Arthur Lindholm to swallow defeat in public will invite his sharpest counter-blow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Vindicated live in front of Halvorsen; Daniel's registered three-count silence just held 516 people through a deliberate double pen-click.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Fired live on Sunday matinee; completely healed Friday's fracture as Rafael and Simone absorbed Halvorsen's double click in warm shared communion.",
                },
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "active_latent",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "100.0% certified Sunday capacity officially clears the >98% box-office gate of Paragraph 7, priming formal voiding at 5:20 PM.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Greg Okafor arrives at stage door with stamped copies ready to present beside Paragraph 7 at 5:20 PM.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei witnesses live unassisted ensemble brilliance from the standing rail and puts down her pen to clap.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Still locked offstage; onstage, Simone's warmth and trust in Rafael shine completely unforced.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Halvorsen clicked his silver pen twice on count two and Simone and Rafael breathed right through it",
                        "Nadia Osei clapped from the standing rail",
                        "Box office certified 100.0% capacity across the weekend and Greg Okafor just arrived at stage door",
                    ],
                    "falsely_believes": [
                        "Paragraph 7 will force Lindholm to concede gracefully and leave them alone for Critics' Week",
                    ],
                    "hides": [
                        "Deep quiet joy watching his four words hit the cleanest stillness of the entire run",
                    ],
                    "must_not_know": [
                        "Lindholm's hidden plan to pull London West End co-financing and fly Hannah Doyle in from London",
                    ],
                    "nested_tom": [
                        "Daniel believes Halvorsen's single involuntary nod means Chicago is finally stepping off the board",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Certified Sunday matinee gross hit 100.0% (516 patrons) clearing Paragraph 7's 98% requirement",
                        "Greg Okafor is already backstage with stamped Equity paperwork",
                    ],
                    "falsely_believes": [
                        "The 5:20 PM meeting will end the financial crisis cleanly",
                    ],
                    "hides": [
                        "Unmistakable goosebumps after calling a six-second stunned blackout",
                    ],
                    "must_not_know": [
                        "Lindholm's West End co-financing escape hatch",
                    ],
                    "nested_tom": [
                        "Claire believes Martha is ready to side with the company against Lindholm's overreach",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "His double pen-click on count two failed completely to rattle Rafael or freeze Simone",
                        "The company's stillness is genuine living craft rather than a brittle conditioning trick",
                    ],
                    "falsely_believes": [
                        "Julian will savor gloating over him onstage at 5:20 PM",
                    ],
                    "hides": [
                        "Unwilling, deep craftsman's respect for what Julian and his actors actually achieved",
                    ],
                    "must_not_know": [
                        "That Julian permanently buried the brass lighter in Equity vault this morning",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Arthur Lindholm is about to overplay his hand against a unified room",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "The audience erupted after six dead seconds and Halvorsen himself nodded once in defeat",
                        "Martha is about to confront him onstage at 5:20 PM",
                    ],
                    "falsely_believes": [
                        "Even with a standing ovation, he can still coerce Julian with extension escrow",
                    ],
                    "hides": [
                        "Cold readiness to yank his international West End syndicate guarantee and summon London's sharpest ghost if boxed in",
                    ],
                    "must_not_know": [
                        "That Greg Okafor is already backstage carrying Paragraph 7's unanimous signatures and certified 100% weekend grosses",
                    ],
                    "nested_tom": [
                        "Lindholm believes Martha will calm down the second money is actually threatened",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen and Lindholm took Row Six in Beat 44 -> Because of that, Halvorsen tests Cue Forty-Two live with a deliberate double pen-click on count two, which Simone and Rafael absorb in transcendent living communion while certifying 100.0% Sunday box office -> Irreversible consequence: Halvorsen concedes artistic respect from Row Six, Nadia Osei applauds, and Greg Okafor arrives backstage to spring Paragraph 7 at 5:20 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Storms out angrily muttering curses when his trick fails.",
                    "original_chosen_reaction": "Tucks his silver pen calmly back inside his coat and offers one quiet, involuntary nod of pure craftsman respect before lifting cool eyes to the booth.",
                    "new_light_reframe": "Elevates Halvorsen from petty saboteur to a worthy rival who recognizes genuine art when it beats him.",
                    "voice_fingerprint_check": "Silent physical elegance matching his aristocratic Chicago bearing.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Shouts 'Yes! We did it!' inside the quiet booth.",
                    "original_chosen_reaction": "Pinpoints the exact psychology of Halvorsen's double click ('just like your old brass lighter') and notes quietly that Nadia Osei put down her pen to clap.",
                    "new_light_reframe": "Ties the live theatrical triumph straight back to Julian's abandoned lighter habit and the press pivot.",
                    "voice_fingerprint_check": "Dry observant playwright phrasing ('like he was a draft under a door', 'Nadia Osei is not writing anymore').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet awe—for the first time in his life, watching two artists outgrow every tool he ever used feels infinitely richer than owning them.",
                    "whole_life_pressure": "Thirty-two minutes until the 5:20 PM confrontation with Lindholm and Martha.",
                    "sensory_perceptions": {
                        "sight": "Six seconds of velvet pitch black followed by 516 silhouettes rising as one; Halvorsen's single slow nod from Row Six.",
                        "hearing": "Two metallic pen clicks swallowed effortlessly by living human breath.",
                        "touch_and_kinesthetics": "Hands steady and warm behind his back, never touching the dimmer console.",
                        "smell": "Warm electronics and dry cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in row four under bare fluorescents nine days ago watching raw truth beat every trick."],
                    "emotions": {
                        "surface_emotion": "still_luminous_composure",
                        "hidden_underlying_emotion": "profound_unselfish_meaning_in_pure_ensemble_flow",
                    },
                    "needs": ["Walk downstairs cleanly with Daniel, Claire, and Greg to invoke Paragraph 7 at 5:20 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative vindication sweeping away ten days of bruised authorial armor.",
                    "whole_life_pressure": "Needs to verify his Paragraph 7 folder sits neatly in Greg Okafor's hands before Martha opens the floor.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei clapping warmly at the standing rail; Lindholm frozen in Row Six.",
                        "hearing": "Six full seconds of absolute awe before the house broke.",
                        "touch_and_kinesthetics": "Uncapped red pen clicking shut neatly against his palm.",
                        "smell": "Booth warmth and old wool.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Fighting Julian over three dead pages of exposition eleven nights ago."],
                    "emotions": {
                        "surface_emotion": "dry_electrified_triumph",
                        "hidden_underlying_emotion": "deep_gratitude_for_every_artist_on_that_stage",
                    },
                    "needs": ["Spring Paragraph 7 legally on Arthur Lindholm at 5:20 PM"],
                    "intentions": "Walk down the booth stairs with Julian and meet Greg Okafor backstage.",
                    "internal_monologue": "Six full seconds of silence after a double pen click. Nobody in Manhattan can buy that with a syndicate check.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated professional pride seamlessly managing curtain call and legal logistics.",
                    "whole_life_pressure": "Must coordinate curtain-call lighting cues cleanly before clearing the house for the 5:20 PM showdown.",
                    "sensory_perceptions": {
                        "sight": "Glowing certified gross sheet reading 100.0% across all four shows.",
                        "hearing": "Roaring orchestra ovation bleeding cleanly past the booth glass.",
                        "touch_and_kinesthetics": "Warm plastic headset resting snug at her cheek.",
                        "smell": "Peppermint and warm console dust.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Calling Friday night's hollow roar when five hundred people cheered a knife fight."],
                    "emotions": {
                        "surface_emotion": "crisp_radiant_command",
                        "hidden_underlying_emotion": "fierce_joy_hearing_real_music_return_to_the_house",
                    },
                    "needs": ["Clear the auditorium promptly after bows so Greg, Martha, and the company meet at 5:20 PM"],
                    "intentions": "Call curtain bows, bring up house lights, and bring certified box-office sheets to row ten.",
                    "internal_monologue": "That was music, not a knife fight. One hundred point zero percent capacity. Your move, Arthur Lindholm.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative ecstasy sharing genuine unforced breath with Rafael after beating Halvorsen's test clean.",
                    "whole_life_pressure": "Curtain call bows starting in ten seconds; heavy 5:20 PM meeting right behind them.",
                    "sensory_perceptions": {
                        "sight": "Rafael grinning breathless beside her in the blackout glow.",
                        "hearing": "Five hundred sixteen people roaring onto their feet.",
                        "touch_and_kinesthetics": "Rafael's warm hand catching hers cleanly for their shared bow.",
                        "smell": "Warm stage dust and amber lamps.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Turning down the Vermont streaming pilot nine days ago—knowing in her bones she made the right bet."],
                    "emotions": {
                        "surface_emotion": "incandescent_grounded_joy",
                        "hidden_underlying_emotion": "quiet_certainty_that_julian_truly_trusted_them_today",
                    },
                    "needs": ["Take her shared bow with Rafael and stand beside the company at 5:20 PM"],
                    "intentions": "Walk out onto the apron in street clothes at 5:20 PM to watch Lindholm's rider die.",
                    "internal_monologue": "Halvorsen clicked twice like a lighter and we breathed right through him. That belonged to us—and Julian never touched a dimmer.",
                    "offscreen_activity": "Clasps Rafael's hand cleanly for an electric shared curtain call as five hundred sixteen patrons roar, then heads straight to dress for the 5:20 PM mainstage showdown.",
                },
            ],
        },
        "screenplay_beat": {"script": script45},
        "player_handoff": {
            "active_dilemma": "Simone and Rafael just conquered Halvorsen's double pen-click in living ensemble flow, certified Sunday grosses hit 100.0% capacity, and Greg Okafor is backstage with stamped Paragraph 7 paperwork.",
            "prompt": "Step forward thirty-four minutes to 5:22 PM on the empty St. Mark mainstage under full house lights as Martha, Lindholm, Halvorsen, Greg Okafor, Daniel, Claire, Simone, and Rafael converge at row ten—how do you spring Paragraph Seven?",
        },
    }

    # =========================================================================
    # BEAT 46: Sun Nov 15, 2026 - 17:22:00Z (+34 minutes)
    # Empty St. Mark mainstage under full house lights.
    # MULTI-RULE COLLISION: trg_lindholm_extension_rider EXPLICITLY VOIDED/EXPIRED
    # via Paragraph 7 + trg_billing_parity_lock + trg_guild_comma_firewall!
    # Halvorsen bows out with sharp parting warning; Lindholm retaliates by
    # yanking London West End co-financing and warning about Tuesday's Critics'
    # Preview (Robert Gallagher + unannounced London guest in Row Four!).
    # =========================================================================
    p46 = (
        "I step forward thirty-four minutes to Sunday at 5:22 PM on the empty St. Mark mainstage under full "
        "overhead work-lights as Martha Rosen stands taut beside row ten's tech console opposite Arthur Lindholm "
        "and Peter Halvorsen while Simone, Rafael, Daniel, Claire, and Equity Deputy Greg Okafor form a quiet "
        "semicircle behind the wooden porch. Placing Greg's stamped Equity archive receipt for the retired brass "
        "lighter cleanly beside Daniel's signed Paragraph Seven solidarity dossier and Claire's certified one "
        "hundred percent weekend gross sheet, I do not gloat or raise my voice: "
        '"Read paragraph seven of your own navy binder, Arthur. One hundred point zero percent verified box '
        'office across all four weekend houses, unanimous Dramatists Guild and Actors\' Equity company '
        'solidarity signed in ink, Rafael\'s co-lead billing locked permanently, and my tarnished brass lighter '
        'deeded into Actors\' Equity archive vault as of ten-thirty-two this morning. Your Myth-or-Pullback '
        'Rider just voided clean under its own terms, leaving your domestic six-month extension escrow bound '
        'without a lobby glass case or a billing demotion. Tell Martha whether you are honoring your Broadway '
        'covenant like a grown-up."'
    )
    script46 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON",
        "",
        "Full house fluorescents flood the deserted auditorium. Julian lays Greg Okafor's blue-stamped Equity receipt, Daniel's signed solidarity dossier, and Claire's certified gross ledger cleanly across row ten's console in front of Arthur Lindholm, Martha Rosen, and Peter Halvorsen.",
        "",
        "JULIAN",
        f"""Read paragraph seven of your own navy binder, Arthur. One hundred point zero percent verified box office across all four weekend houses, unanimous Dramatists Guild and Actors' Equity company solidarity signed in ink, Rafael's co-lead billing locked permanently, and my tarnished brass lighter deeded into Actors' Equity archive vault as of ten-thirty-two this morning. Your Myth-or-Pullback Rider just voided clean under its own terms, leaving your domestic six-month extension escrow bound without a lobby glass case or a billing demotion. Tell Martha whether you are honoring your Broadway covenant like a grown-up. {sc("N", "rule_or_effect", "trg_lindholm_extension_rider", 100, {"activation_status": "active -> expired", "intensity_level": "voided_legally_under_paragraph_seven_solidarity_and_100pct_gross"}, "Paragraph 7's unified Guild/Equity solidarity stand and certified 100.0% Sunday box office legally voided Lindholm's Myth-or-Pullback Rider", trigger_id="trg_lindholm_extension_rider", targets=["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"])}""",
        "",
        "Greg Okafor sets his yellow clipboard flat beside the ledger, voice calm and unyielding.",
        "",
        "GREG",
        "All five signatures witnessed under Equity and Dramatists Guild seal, Mr. Lindholm. Domestic extension escrow stands legally clear of publicity riders as of five-twenty-two PM.",
        "",
        "Peter Halvorsen lets out a quiet, genuinely appreciative breath, buttoning his camel overcoat neatly before offering Julian one crisp nod.",
        "",
        "HALVORSEN",
        f"""Magnificent checkmate, Julian. You actually killed the brass lighter and handed the floor to your actors; I heard them breathe straight through my pen on count two. {sc("M", "person_or_agent", "npc_halvorsen", 75, {"location": "exiting_broadway_to_chicago_permanently", "emotional": "poised_predatory_curiosity -> dry_respectful_concession", "social_relational": "conceded_defeat_cleanly_and_withdrew_from_st_mark"}, "Peter Halvorsen conceded artistic defeat cleanly after witnessing Sunday's live flow and Paragraph 7")}""",
        "Enjoy your triumph, though a word from an older shark before I catch my eight-forty flight back to Chicago: good luck surviving Tuesday night when the myth is no longer standing in front of you.",
        "",
        "Halvorsen walks calmly up the crimson aisle and pushes out through the brass lobby doors. Arthur Lindholm does not follow him. Instead, Lindholm slips his leather gloves neatly from his pocket, eyes ice-cold and razor steady.",
        "",
        "LINDHOLM",
        f"""Well played, Daniel. Well played, Julian. My attorneys honor domestic paper to the penny: your six-month Broadway escrow stays locked, and Martha gets to keep her little union democracy. {sc("M", "person_or_agent", "npc_lindholm", 100, {"emotional": "cool_cutting_displeasure -> glacial_vindictive_precision", "social_relational": "withdrew_london_west_end_co_financing_escalating_critics_preview_stakes"}, "Arthur Lindholm conceded domestic escrow under Paragraph 7 while pulling London West End co-financing and arming Tuesday's Critics' Preview")}""",
        "Now let us talk about the paper you did not lock. As of five-twenty-five PM, my syndicate withdraws its two-point-two-million-dollar London West End co-financing floor effective immediately. Without that international cushion, Martha, St. Mark's Broadway solvency depends one hundred percent on Tuesday night's Critics' Preview reviews.",
        "And since you all love unvarnished truth so much, I took the liberty of confirming two VIP house seats in row four for Tuesday at eight sharp: senior theater critic Robert Gallagher, and a dear old friend of yours flying overnight from London who knows every trick you ever used before Broadway.",
        "",
        "MARTHA",
        f"""Arthur, you vindictive bastard: pulling West End co-financing forty-eight hours before Critics' Freeze puts our entire spring capitalization on Robert Gallagher's single review! {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "icy_territorial_revolt -> grim_battle_hardened_alliance", "knowledge_gained": "Learned Lindholm withdrew $2.2M in London West End co-financing and seated Robert Gallagher plus an unnamed London guest in Row Four for Tuesday Critics' Preview"}, "Martha realized St. Mark's entire Broadway solvency now depends strictly on Tuesday night's Critics' Preview reviews")}""",
        "",
        "LINDHOLM",
        "Forty-eight hours to Tuesday curtain, Julian. No lighter, no lobby myth, no international safety net. Let us see what pure craft buys when London sits in row four.",
    ])

    beat46 = {
        "turn_metadata": {
            "beat_id": 46,
            "scene_title": "Paragraph Seven in Daylight",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-15T17:22:00Z",
            "in_world_day_label": "Sunday, Nov 15, 2026 | 5:22 PM",
        },
        "author_simulation": {
            "time_step_duration": "34 minutes",
            "calendar_check": "Advances monotonically +34m from Sunday 16:48:00Z Cue Forty-Two climax to Sunday 17:22:00Z mainstage showdown.",
            "why_cut_here": "Pays off Paragraph 7 by explicitly expiring trg_lindholm_extension_rider under union seal, gives Peter Halvorsen a classy, memorable exit, and immediately executes a devastating 'yes, but worse' counter-escalation as Lindholm yanks $2.2M in West End co-financing and plants senior critic Robert Gallagher plus an unnamed London ghost in Row Four for Tuesday's Critics' Preview.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and the company want to void Lindholm's coercive rider cleanly under Paragraph 7; Lindholm wants to prove that stripping away his commercial myth exposes St. Mark to lethal critical judgment.",
                    "what_if_they_fail": "Without the $2.2M West End cushion, a single lukewarm or hostile Critics' Preview review from Robert Gallagher sinks spring solvency.",
                    "why_now": "Sunday 5:22 PM legally locks Paragraph 7, leaving exactly 50 hours until Tuesday's 8:00 PM Critics' Preview curtain.",
                },
                "value_charge_flip": "domestic_contract_war: won_legally -> existential_critics_preview_cliff",
                "active_opposition_and_clock": "Lindholm's $2.2M West End withdrawal + senior critic Robert Gallagher and an unnamed London guest booked into Row Four for Tuesday at 8:00 PM.",
                "someone_behaves_badly": "Arthur Lindholm retaliates smoothly the instant Paragraph 7 binds him, yanking $2.2M in London co-financing and flying someone from Julian's 2023 London past straight into Row Four beside the city's deadliest critic.",
            },
            "core_problem": "IS: Winning Paragraph 7 cleanly defeated Halvorsen and killed the Svengali rider, yet stripped away the show's international financial floor right before Critics' Preview. SHOULD: Victory over manipulation does not grant immunity from the past or from real critical stakes.",
            "pressure_and_dilemma": "Julian and Martha are now forced into a stark, unsentimental survival alliance with zero financial margin for error on Tuesday night—while Julian's London history is flying across the Atlantic to sit beside Robert Gallagher.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lindholm_extension_rider",
                    "status": "expired_explicitly",
                    "targets": ["npc_martha", "npc_lindholm", "pc_julian", "npc_rafael"],
                    "interaction_or_collision": "Explicitly voided and expired under Paragraph 7 via unified Guild/Equity signatures and certified 100.0% Sunday box office.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Locked intact as Halvorsen exits Broadway for good; now guards Daniel's text heading into Tuesday's Critics' Freeze.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Vindicated cleanly by Halvorsen's own concession; next faces Robert Gallagher and London in Row Four Tuesday.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Collided directly with Lindholm's rider and defeated it, cementing equal billing and permanent Equity custody of the lighter.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Active ahead of Nadia Osei's Monday follow-up column.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone stands squarely beside Julian on the apron in company solidarity while her offstage lock remains untouched.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Paragraph 7 legally locked Lindholm's domestic $1.8M escrow without billing demotion or lobby display",
                        "Lindholm retaliated by pulling $2.2M in London West End co-financing",
                        "Robert Gallagher and an unnamed London guest from Julian's past are seated in Row Four for Tuesday Critics' Preview",
                    ],
                    "falsely_believes": [
                        "Running one last surgical Monday/Tuesday brush-up with Julian tightening Act Two can bulletproof the show for Gallagher",
                    ],
                    "hides": [
                        "Sharp executive dread knowing St. Mark now hangs purely on Tuesday's critical reception",
                    ],
                    "must_not_know": [
                        "Until she checks the VIP seating sheet Monday morning, that the unnamed London guest is specifically Hannah Doyle",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will panic slightly once he realizes his London past is sitting beside Robert Gallagher",
                    ],
                },
                "npc_lindholm": {
                    "knows": [
                        "Domestic escrow is bound under Paragraph 7 and Halvorsen has withdrawn gracefully",
                        "Pulling West End co-financing puts maximum pressure directly onto Tuesday night's Critics' Preview",
                    ],
                    "falsely_believes": [
                        "Putting Hannah Doyle beside Robert Gallagher in Row Four will push Julian back into his old controlling panic before Tuesday freeze",
                    ],
                    "hides": [
                        "Quiet satisfaction that he forced Julian to prove his purity in the harshest critical arena in New York",
                    ],
                    "must_not_know": [
                        "That Nadia Osei is already filing a Monday column dismantling Halvorsen's St. Regis campaign and praising the company's honesty",
                    ],
                    "nested_tom": [
                        "Lindholm believes Julian cannot sit through Monday freeze without grabbing the god-mic once Hannah Doyle's name surfaces",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Julian surrendered the brass lighter permanently and his actors breathed clean through the double pen-click",
                        "His Broadway transfer angle at St. Mark is over",
                    ],
                    "falsely_believes": [
                        "Julian might still get bruised badly by whoever Lindholm flew in from London",
                    ],
                    "hides": [
                        "Genuine parting respect for a younger director who actually outgrew his own cage",
                    ],
                    "must_not_know": [
                        "That Lindholm's London guest is Hannah Doyle",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian's real test begins now that the myth is gone",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "Paragraph 7 legally voided Lindholm's coercive terms on the record at 5:22 PM",
                    ],
                    "falsely_believes": [
                        "Union work here is safely finished until opening week",
                    ],
                    "hides": [
                        "Deep satisfaction closing a messy Broadway power grab cleanly inside the rules",
                    ],
                    "must_not_know": [
                        "The identity of Lindholm's London guest",
                    ],
                    "nested_tom": [
                        "Greg believes this company has the spine to survive Robert Gallagher too",
                    ],
                },
            },
            "cause_and_effect": "Sunday matinee hit 100.0% certified capacity under Halvorsen's gaze in Beat 45 -> Because of that, Julian, Greg, and Daniel legally void trg_lindholm_extension_rider under Paragraph 7, prompting Halvorsen to bow out cleanly and Lindholm to retaliate by yanking $2.2M in London West End co-financing -> Irreversible consequence: Domestic billing and the lighter are safe, but St. Mark's entire Broadway solvency now rests on Tuesday night's Critics' Preview with Robert Gallagher and a ghost from Julian's 2023 London past in Row Four.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Tears up the contract illegally and threatens to sue everyone.",
                    "original_chosen_reaction": "Honors domestic paper to the penny like a real financier, then surgically withdraws uncontracted West End co-financing and seats senior critic Robert Gallagher beside a figure from Julian's London past.",
                    "new_light_reframe": "Keeps Act III lethal, realistic, and deeply tied to the play's core moral test without breaking legal logic.",
                    "voice_fingerprint_check": "Ice-smooth financier precision ('My attorneys honor domestic paper to the penny', 'your little union democracy').",
                },
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Slams the door swearing revenge.",
                    "original_chosen_reaction": "Calls it 'magnificent checkmate', admits he heard them breathe through his pen, and leaves Julian with a prophetic warning about surviving without the myth.",
                    "new_light_reframe": "Completes Halvorsen's arc with HBO-grade dignity and sharper thematic resonance.",
                    "voice_fingerprint_check": "Urbane rival cadence ('Magnificent checkmate, Julian', 'a word from an older shark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of who Lindholm means from London—Hannah Doyle—tightening his focus without tempting him back to manipulation.",
                    "whole_life_pressure": "Fifty hours until Critics' Preview curtain with zero financial net left.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen's camel coat disappearing cleanly out the brass doors; Lindholm pulling on black leather gloves.",
                        "hearing": "Martha snapping 'two-point-two-million-dollar West End co-financing' across the empty velvet house.",
                        "touch_and_kinesthetics": "Cool laminated edge of Claire's gross ledger under his fingertips.",
                        "smell": "Dry house dust and cool lobby draft.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Hannah Doyle walking out of his London rehearsal room in 2023 telling him his lighter worked right up until people stopped trusting the dark."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_grit",
                        "hidden_underlying_emotion": "sharp_awareness_that_london_is_coming_home_to_roost",
                    },
                    "needs": ["Read Nadia Osei's Monday column and face Tuesday's Critics' Freeze without relapsing into control"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Survival instinct instantly fusing her back into fierce alliance with Julian and Daniel now that Lindholm tried to gut her spring capitalization.",
                    "whole_life_pressure": "Must call her lead general manager before 6:00 PM to re-run weekly operating break-even numbers without West End cash.",
                    "sensory_perceptions": {
                        "sight": "Arthur Lindholm turning cleanly up the aisle with zero apology.",
                        "hearing": "The heavy brass lobby door thudding behind two departing sharks.",
                        "touch_and_kinesthetics": "Folio clasped tight against her ribs.",
                        "smell": "Cold air from Forty-Fourth Street.",
                        "taste": "Bitter adrenaline.",
                    },
                    "triggered_memories": ["Surviving a brutal 2015 capitalization drop by betting everything on a single Tuesday Critics' Night."],
                    "emotions": {
                        "surface_emotion": "fierce_combative_alarm",
                        "hidden_underlying_emotion": "grudging_respect_for_how_cleanly_julian_fought_today",
                    },
                    "needs": ["Identify Lindholm's London guest immediately and make sure Tuesday's run is bulletproof for Robert Gallagher"],
                    "intentions": "Pull the VIP seating manifest first thing Monday morning and lean hard on Julian to polish Act Two before freeze.",
                    "internal_monologue": "Arthur pulled two point two million to punish me for letting a cast win. Fine. We bury him in Tuesday night rave reviews—assuming Gallagher does not smell blood from London.",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded financier pride channeled into cold, surgical counter-leverage.",
                    "whole_life_pressure": "Car waiting at the West 44th curb to take him uptown.",
                    "sensory_perceptions": {
                        "sight": "Five artists standing shoulder to shoulder on the wooden porch behind Greg Okafor's clipboard.",
                        "hearing": "Martha cursing him smoothly across the empty orchestra.",
                        "touch_and_kinesthetics": "Soft black calfskin gloves tightening over his knuckles.",
                        "smell": "Dry cedar and autumn cold.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Signing off on Hannah Doyle's British Airways first-class ticket an hour ago just in case."],
                    "emotions": {
                        "surface_emotion": "glacial_aristocratic_calm",
                        "hidden_underlying_emotion": "cold_determination_to_test_julian_to_breaking",
                    },
                    "needs": ["Ensure Hannah Doyle lands smoothly at JFK Tuesday morning and sits beside Gallagher at 8:00 PM"],
                    "intentions": "Walk out to his town car and let the 48-hour pressure cooker work on Julian and Martha.",
                    "internal_monologue": "Enjoy your union democracy, Julian. Wait until Tuesday morning when Martha finds out whose name is sitting next to Robert Gallagher.",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Calm institutional certainty logging the exact timestamp of Paragraph 7.",
                    "whole_life_pressure": "Wants to catch the 6:10 PM express train back to Brooklyn to have dinner with his wife.",
                    "sensory_perceptions": {
                        "sight": "Blue ink stamp crisp across the rider release line.",
                        "hearing": "Lindholm conceding domestic escrow aloud in front of six witnesses.",
                        "touch_and_kinesthetics": "Yellow clipboard tucked cleanly beneath his arm.",
                        "smell": "Old wool and theater dust.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Seeing producers and investors try far dirtier games in the nineties."],
                    "emotions": {
                        "surface_emotion": "steady_procedural_calm",
                        "hidden_underlying_emotion": "genuine_hope_they_knock_gallagher_flat_tuesday",
                    },
                    "needs": ["File the signed Paragraph 7 notice at Equity Monday morning"],
                    "intentions": "Wish Claire and the cast a clean week and head for the subway.",
                    "internal_monologue": "Domestic escrow is locked, Rafael keeps his billing, and the lighter is in our vault. Good luck Tuesday night, kids.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Electrified journalist flow typing the strongest Broadway piece of her year.",
                    "whole_life_pressure": "Arts desk editor wants final copy locked by 9:00 AM Monday for the early digital front page.",
                    "sensory_perceptions": {
                        "sight": "Cursor blinking briskly beneath her new headline: 'The Lighter Leaves the Room'.",
                        "hearing": "Soft hum of her Midtown newsroom cubicle.",
                        "touch_and_kinesthetics": "Warm keyboard keys clicking steady under her fingertips.",
                        "smell": "Stale newsroom coffee.",
                        "taste": "Cold mint tea.",
                    },
                    "triggered_memories": ["Six full seconds of absolute hush in St. Mark after Halvorsen clicked his pen twice."],
                    "emotions": {
                        "surface_emotion": "focused_editorial_fire",
                        "hidden_underlying_emotion": "deep_satisfaction_writing_the_truer_story",
                    },
                    "needs": ["Fact-check Greg Okafor's archive receipt and file 'The Lighter Leaves the Room' before morning"],
                    "intentions": "Publish the follow-up Monday morning exposing Halvorsen's St. Regis campaign and Julian's unvarnished on-record honesty.",
                    "internal_monologue": "Six seconds of silence after Chicago clicked his pen twice. Wait until Arthur Lindholm reads tomorrow morning's Arts page.",
                    "offscreen_activity": "Drafts and fact-checks her Monday follow-up column 'The Lighter Leaves the Room' at the Times desk after witnessing Sunday matinee's six-second blackout.",
                },
            ],
        },
        "screenplay_beat": {"script": script46},
        "player_handoff": {
            "active_dilemma": "Paragraph Seven voided Lindholm's domestic rider and sent Halvorsen back to Chicago, but Lindholm retaliated by pulling $2.2M in London West End co-financing and seating senior critic Robert Gallagher beside a mysterious figure from your London past in Row Four tomorrow night.",
            "prompt": "Jump forward to Monday morning at 11:10 AM in St. Mark's mezzanine lounge right after Nadia Osei's follow-up column 'The Lighter Leaves the Room' hits print and Martha uncovers the name printed beside Robert Gallagher on the Row Four seating sheet.",
        },
    }

    # =========================================================================
    # BEAT 47: Mon Nov 16, 2026 - 11:10:00Z (+17 hours 48 minutes, Time Skip #2)
    # Mezzanine lounge Monday morning, 24 hours before Critics' Preview freeze.
    # Nadia Osei's column "The Lighter Leaves the Room" hits print praising
    # the ensemble & exposing Halvorsen; Martha reveals Lindholm's Row Four guest
    # beside Robert Gallagher is HANNAH DOYLE (flying in from London)!
    # Martha presses Julian to run a micromanaged "surgical polish" before freeze.
    # =========================================================================
    p47 = (
        "I fast-forward seventeen hours and forty-eight minutes to Monday morning at 11:10 AM in St. Mark's "
        "mezzanine lounge as rain clears off West 44th Street and Nadia Osei's front-page Arts follow-up, "
        "'The Lighter Leaves the Room,' sits open beside Martha Rosen's steaming coffee cup with Daniel and "
        "Claire across the walnut table. Looking straight at the printed seating chart Martha just slammed "
        "face-up beside the newspaper without flinching, I say evenly: "
        '"Save the suspense, Martha. Arthur Lindholm did not fly a random London investor across the Atlantic '
        'to sit beside Robert Gallagher in row four tomorrow night. Read the name in seat four-oh-two out loud '
        'so Daniel and Claire hear it plain, and tell me right now whether you are asking me to fix a play '
        'that just stopped five hundred sixteen people dead, or whether you are panicking because my 2023 '
        'ghost just bought a plane ticket."'
    )
    script47 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "Crisp Monday sunlight cuts across the walnut table. A folded New York Times Arts section reading 'The Lighter Leaves the Room' lies beside a printed Tuesday seating manifest. Martha Rosen faces Julian across the wood with Daniel and Claire seated beside them.",
        "",
        "JULIAN",
        "Save the suspense, Martha. Arthur Lindholm did not fly a random London investor across the Atlantic to sit beside Robert Gallagher in row four tomorrow night. Read the name in seat four-oh-two out loud so Daniel and Claire hear it plain, and tell me right now whether you are asking me to fix a play that just stopped five hundred sixteen people dead, or whether you are panicking because my 2023 ghost just bought a plane ticket.",
        "",
        "Martha taps one sharp manicured nail straight onto seat 402 on the seating manifest.",
        "",
        "MARTHA",
        f"""Hannah Doyle. British Airways overnight out of Heathrow, landing JFK six AM tomorrow, staying at the Carlyle on Arthur Lindholm's corporate card, seated in row four, seat two, right beside Robert Gallagher for Critics' Preview. {sc("M", "person_or_agent", "npc_martha", 50, {"knowledge_gained": "Confirmed Lindholm's Row Four guest beside Robert Gallagher is Julian's 2023 London lead actress Hannah Doyle", "emotional": "grim_battle_hardened_alliance -> sharp_high_wire_pressure"}, "Martha confirmed Hannah Doyle is flying in from London to sit beside senior critic Robert Gallagher")}""",
        f"""Yes, Nadia Osei's column this morning is a gift from heaven: advance sales jumped four hundred thousand dollars since eight AM and Peter Halvorsen looks like a back-alley gossip. {sc("M", "person_or_agent", "pc_julian", 50, {"knowledge_gained": "Confirmed Hannah Doyle is flying in from London on Lindholm's corporate card to sit beside senior critic Robert Gallagher in Row Four tomorrow night"}, "Julian confirmed Hannah Doyle is Arthur Lindholm's Row Four guest for Tuesday Critics' Preview")}""",
        "None of that saves our spring capitalization if Robert Gallagher leans over at intermission, asks Hannah Doyle whether Julian Kaczmarek's famous silence is hollow cruelty dressed up as high art, and files a pan Wednesday morning.",
        "We have one final brush-up at three-thirty before six o'clock Critics' Freeze. I want you on the tech-table god-mic tightening Act Two's pacing by ten percent so Gallagher cannot call that three-count pause pretentious.",
        "",
        "Daniel uncapps his red pen slowly, laying it straight across Martha's seating chart.",
        "",
        "DANIEL",
        f"""Touch one tenth of a second on Cue Forty-Two without my signature, Martha, and my Dramatists Guild Comma Firewall freezes Tuesday's curtain myself. {sc("M", "person_or_agent", "npc_daniel", 25, {"knowledge_gained": "Learned Hannah Doyle is sitting beside Robert Gallagher in Row Four tomorrow night"}, "Daniel warned Martha off tampering with Act Two pacing under the Guild Comma Firewall")}""",
        "And listen to yourself: Arthur Lindholm spent fifteen thousand dollars flying Hannah Doyle across an ocean specifically hoping Julian panics, grabs that microphone at three-thirty, and starts barking adjustments like the old Svengali right before Critics' Freeze.",
        "",
        "CLAIRE",
        f"""Daniel is right, Martha. Simone and Rafael already read Nadia's column downstairs ten minutes ago, and box office already told Simone about seat four-oh-two. {sc("M", "person_or_agent", "npc_claire", 25, {"knowledge_gained": "Learned Simone and Rafael already heard Hannah Doyle is seated in Row Four tomorrow night"}, "Claire warned Julian and Martha that Simone already knows Hannah Doyle is coming")}""",
        "Simone is walking onto the mainstage at three-thirty waiting to see whether you reach for the god-mic the minute Hannah Doyle's name hits the room, Julian. You might want to decide before afternoon call who actually owns this porch.",
    ])

    beat47 = {
        "turn_metadata": {
            "beat_id": 47,
            "scene_title": "The Lighter Leaves the Room",
            "location_id": "mezzanine_lounge",
            "in_world_timestamp": "2026-11-16T11:10:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026 | 11:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 48 minutes",
            "calendar_check": "Advances monotonically +17h 48m from Sunday 17:22:00Z mainstage to Monday 11:10:00Z mezzanine lounge, 24 hours before Tuesday Critics' Preview.",
            "why_cut_here": "Pays off Nadia Osei's updated Monday NYT column ('The Lighter Leaves the Room'), reveals that Arthur Lindholm's Row Four guest beside Robert Gallagher is Julian's 2023 London actress Hannah Doyle, and puts Julian in a razor-sharp trap as Martha pressures him to grab the god-mic at 3:30 PM while Simone watches to see if he relapses into control.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to tighten Act Two on the god-mic at 3:30 PM to bulletproof the show against Gallagher and Hannah Doyle; Daniel wants the registered silence untouched; Simone wants to see if Julian breaks under London's shadow.",
                    "what_if_they_fail": "Grabbing the god-mic triggers Daniel's Guild firewall and proves to Simone that Julian's restraint evaporates under fear; doing nothing leaves $2.2M of missing capitalization exposed to Gallagher's pen.",
                    "why_now": "Four hours until Monday's 3:30 PM final pre-freeze brush-up and seven hours until 6:00 PM Critics' Freeze.",
                },
                "value_charge_flip": "morning_press_triumph: buoyant -> shadowed_by_hannah_doyle_and_god_mic_trap",
                "active_opposition_and_clock": "Hannah Doyle landing JFK 6:00 AM Tuesday to sit in Seat 402 beside senior critic Robert Gallagher; Martha pushing a 3:30 PM pacing cut.",
                "someone_behaves_badly": "Martha tries to bully Julian back onto the god-mic to trim Act Two by ten percent despite Daniel's Guild firewall sitting right across the walnut table.",
            },
            "core_problem": "IS: Nadia Osei's Monday column vindicated the ensemble and jumped advances by $400K, yet Hannah Doyle's arrival beside Robert Gallagher tempts Martha—and Julian's oldest instincts—back toward anxious micromanagement. SHOULD: True mastery means trusting the living craft you built even when your worst past witness sits in Row Four.",
            "pressure_and_dilemma": "At 3:30 PM Julian must answer both Martha's commercial fear and Simone's silent test—either grabbing control of the room one last time or surrendering directorial override completely before 6:00 PM Critics' Freeze.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel explicitly reminds Martha that any unauthorized trim on Cue Forty-Two triggers an immediate Guild freeze before Tuesday curtain.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Directly targeted by Martha's nervous request to shave ten percent off Act Two pacing.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Cited positively in Nadia Osei's Monday morning column 'The Lighter Leaves the Room', lifting advance sales $400K.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Fully vindicated by Monday's front-page Arts update elevating all four voices equally.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Claire warns Julian that Simone already knows Hannah Doyle is coming and is watching 3:30 PM closely to see if Julian relapses into god-mic control.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Nadia Osei's Monday column lifted advances by $400,000 and vindicated the cast",
                        "Hannah Doyle is flying in overnight from London on Lindholm's card to sit in Seat 402 beside Robert Gallagher",
                        "Daniel will freeze Tuesday curtain under Guild law if anyone trims Cue Forty-Two",
                    ],
                    "falsely_believes": [
                        "Julian will privately agree to give Simone and Rafael subtle tightening notes at 3:30 PM",
                    ],
                    "hides": [
                        "Genuine respect for Julian's nerve mixed with terror over losing spring solvency",
                    ],
                    "must_not_know": [
                        "That Julian is about to unplug the tech-table god-mic permanently at 3:30 PM",
                    ],
                    "nested_tom": [
                        "Martha believes Hannah Doyle will tell Robert Gallagher harsh stories about Julian's 2023 London staging at intermission",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Hannah Doyle is seated beside Robert Gallagher in Row Four tomorrow night",
                        "Lindholm wants to spook Julian into micromanaging right before Critics' Freeze",
                    ],
                    "falsely_believes": [
                        "Julian might waver briefly at 3:30 PM under Martha's financial panic",
                    ],
                    "hides": [
                        "Quiet curiosity over how deeply Hannah Doyle's shadow still haunts Julian",
                    ],
                    "must_not_know": [
                        "Whether Hannah Doyle will actually reach out to Julian directly once she lands at JFK",
                    ],
                    "nested_tom": [
                        "Daniel believes Simone will respect Julian forever if he hands the actors total freeze sovereignty at 3:30 PM",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Simone and Rafael already heard Hannah Doyle is in Seat 402 tomorrow night",
                        "Simone is quietly watching whether Julian reaches for the god-mic at 3:30 PM",
                    ],
                    "falsely_believes": [
                        "Julian has not decided yet how to handle afternoon call",
                    ],
                    "hides": [
                        "Protective admiration for how steady Julian looks staring down London's ghost",
                    ],
                    "must_not_know": [
                        "What Julian actually said to Hannah Doyle when she walked out in London in 2023",
                    ],
                    "nested_tom": [
                        "Claire believes 3:30 PM is the final personal test standing between Julian and Simone's trust",
                    ],
                },
            },
            "cause_and_effect": "Lindholm warned about an unnamed London guest beside Robert Gallagher in Beat 46 -> Because of that, Martha checks the Tuesday VIP manifest Monday morning and identifies Hannah Doyle in Seat 402 while pressuring Julian to tighten Act Two at 3:30 PM -> Irreversible consequence: Daniel blocks any trim with his Guild firewall and Claire warns Julian that Simone already knows Hannah is coming and is watching whether he grabs the god-mic.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Gives up hope or asks Julian to bribe Robert Gallagher.",
                    "original_chosen_reaction": "Cites the exact $400K advance bounce from Nadia's column, names Hannah Doyle's Heathrow flight and Carlyle hotel room crisply, and pushes for a 10% Act Two tightening out of pure producer survival instinct.",
                    "new_light_reframe": "Keeps Martha fiercely practical, sharp-eyed, and grounded in Broadway capitalization math.",
                    "voice_fingerprint_check": "Executive precision ('British Airways overnight out of Heathrow', 'staying at the Carlyle on Arthur Lindholm's corporate card').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Gossips nervously about Julian's past romance or feud in London.",
                    "original_chosen_reaction": "Gives Julian one clean, unsentimental heads-up that Simone already heard about Seat 402 and is watching 3:30 PM to see who actually owns the porch.",
                    "new_light_reframe": "Sets up Beat 48's irreversible surrender of the god-mic with laser precision.",
                    "voice_fingerprint_check": "Plainspoken stage-manager clarity ('already told Simone about seat four-oh-two', 'decide before afternoon call who actually owns this porch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old London guilt resurfacing cleanly—not as panic, but as iron clarity that he can never again confuse controlling an actress with serving a play.",
                    "whole_life_pressure": "Four hours and twenty minutes until afternoon brush-up.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle's name printed crisp beside Robert Gallagher on the seating manifest; Nadia's bright headline beside Martha's cup.",
                        "hearing": "Martha's brisk cadence laying out the Carlyle hotel room and Heathrow arrival.",
                        "touch_and_kinesthetics": "Warm sunlight resting across his wrist on the walnut table.",
                        "smell": "Fresh newspaper ink and roasted coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Hannah Doyle telling him in 2023 London: 'You build a cage out of quiet, Julian, and call it honesty.'"],
                    "emotions": {
                        "surface_emotion": "cool_unflinching_focus",
                        "hidden_underlying_emotion": "quiet_determination_to_prove_he_outgrew_london_for_good",
                    },
                    "needs": ["Walk onto the 3:30 PM mainstage and surrender directorial override cleanly before 6:00 PM Critics' Freeze"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Commercial adrenaline pushing her to control every variable she can still reach.",
                    "whole_life_pressure": "Needs to finalize Wednesday morning ad-quote layouts contingent on Gallagher's review.",
                    "sensory_perceptions": {
                        "sight": "Daniel's red pen resting flat across her seating manifest like a barrier.",
                        "hearing": "Claire reporting that the cast already knows about Seat 402.",
                        "touch_and_kinesthetics": "Warm ceramic coffee handle steady against her thumb.",
                        "smell": "Dark roast and morning wool.",
                        "taste": "Espresso.",
                    },
                    "triggered_memories": ["Reading Robert Gallagher's legendary two-paragraph takedown of a pretentious West End transfer in 2019."],
                    "emotions": {
                        "surface_emotion": "sharp_combative_urgency",
                        "hidden_underlying_emotion": "unwilling_admiration_for_how_calm_julian_remains",
                    },
                    "needs": ["See how Julian handles 3:30 PM brush-up without fracturing the company"],
                    "intentions": "Sit in row six at 3:30 PM and watch whether Julian folds or commands the room.",
                    "internal_monologue": "Four hundred thousand in fresh advances by eleven AM, and Arthur still finds a way to fly London straight into row four. Show me something steady at three-thirty, Julian.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Protective playwright vigilance guarding both his text and Julian's hard-won restraint.",
                    "whole_life_pressure": "Dramatists Guild office emailed final locked copy for Critics' Freeze signature by 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Nadia's headline praising the four-chair ensemble lying open on the walnut.",
                        "hearing": "Martha demanding ten percent off his porch silence out of sheer nerves.",
                        "touch_and_kinesthetics": "Plastic barrel of his red pen smooth beneath his knuckle.",
                        "smell": "Morning coffee and sunlight on wood.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Telling Julian Friday morning in the brick hall that his Guild shield stays up only while the head-games stay dead."],
                    "emotions": {
                        "surface_emotion": "dry_formidable_calm",
                        "hidden_underlying_emotion": "quiet_bet_that_julian_will_surprise_martha_at_three_thirty",
                    },
                    "needs": ["Protect Cue Forty-Two cleanly into 6:00 PM Critics' Freeze"],
                    "intentions": "Sit in row seven at 3:30 PM and lock his Guild freeze stamp by 6:00 PM.",
                    "internal_monologue": "Hannah Doyle in seat four-oh-two. Lindholm really does read the old clippings. Let us see whether Julian Kaczmarek passes his last exam at three-thirty.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Steady protective radar reading the unspoken tension between Julian and Simone.",
                    "whole_life_pressure": "Lighting crew finishing dimmer checks onstage before 3:30 PM call.",
                    "sensory_perceptions": {
                        "sight": "Julian's eyes completely calm reading Hannah Doyle's name.",
                        "hearing": "Distant stagehands rolling the porch steps cleanly into place downstairs.",
                        "touch_and_kinesthetics": "Cool paper edge of her freeze checklist.",
                        "smell": "Fresh air and coffee.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Watching Julian hand over the brown lighter envelope yesterday morning without hesitation."],
                    "emotions": {
                        "surface_emotion": "frank_unsentimental_clarity",
                        "hidden_underlying_emotion": "quiet_rooting_for_julian_to_hand_over_the_mic",
                    },
                    "needs": ["Keep afternoon brush-up clean and lock 6:00 PM Critics' Freeze on schedule"],
                    "intentions": "Prep the tech table for 3:30 PM and keep Martha out of the wings.",
                    "internal_monologue": "Give them the porch at three-thirty, Julian. That is the only note left that matters.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp alertness testing whether the man who buried the lighter can also survive his London past walking into Row Four.",
                    "whole_life_pressure": "Running quiet vocal warm-ups in her dressing room while reading Nadia's morning column.",
                    "sensory_perceptions": {
                        "sight": "Nadia's line praising her and Rafael as equals glowing on her tablet screen.",
                        "hearing": "Quiet hum of the dressing-room radiator.",
                        "touch_and_kinesthetics": "Warm mug cradled cleanly between both palms.",
                        "smell": "Lemon tea and clean cotton.",
                        "taste": "Honey and lemon.",
                    },
                    "triggered_memories": ["Reading Hannah Doyle's quote about Julian's brass lighter three mornings ago at Julian's kitchen counter."],
                    "emotions": {
                        "surface_emotion": "composed_watchful_poise",
                        "hidden_underlying_emotion": "quiet_hope_that_julian_will_not_reach_for_the_mic",
                    },
                    "needs": ["See who Julian chooses to be at 3:30 PM with Hannah Doyle's shadow hanging over row ten"],
                    "intentions": "Take the porch at 3:30 PM and challenge him directly before freeze.",
                    "internal_monologue": "Hannah Doyle is flying in from London to sit beside Robert Gallagher. If you reach for that god-mic at three-thirty, Julian, we know who you really are. If you do not... well, let us see.",
                    "offscreen_activity": "Reads Nadia Osei's Monday column in her dressing room after learning Hannah Doyle is in Seat 402, bracing to test Julian's restraint at the 3:30 PM brush-up.",
                },
            ],
        },
        "screenplay_beat": {"script": script47},
        "player_handoff": {
            "active_dilemma": "Arthur Lindholm flew Julian's 2023 London actress Hannah Doyle overnight to sit beside senior critic Robert Gallagher in Row Four tomorrow night, Martha wants you on the god-mic tightening Act Two at 3:30 PM, and Simone is watching to see if you relapse into control.",
            "prompt": "Step forward to Monday afternoon at 3:30 PM on the St. Mark mainstage as Martha sits in row six and Simone challenges you straight from the wooden porch—what irreversible rule do you lock in before 6:00 PM Critics' Freeze?",
        },
    }

    # =========================================================================
    # BEAT 48: Mon Nov 16, 2026 - 15:30:00Z (+4 hours 20 minutes)
    # St. Mark mainstage final pre-freeze brush-up.
    # NEW TRIGGER #2 PLANTED: trg_critics_freeze_silence_oath ("The Critics' Freeze
    # No-Note Moratorium"). Julian unplugs the row-ten god-mic in plain sight and
    # surrenders all directorial veto/notes over Cue 42 from 6:00 PM freeze through
    # Opening Night curtain! Distant callback to Beat 7 & Beat 12 (Simone passing on
    # the Vermont-house streaming pilot).
    # =========================================================================
    p48 = (
        "I jump forward four hours and twenty minutes to Monday afternoon at 3:30 PM on the St. Mark mainstage "
        "under crisp pre-freeze work-lights, with Martha Rosen sitting tight-lipped in row six beside her "
        "alligator folio, Daniel in row seven, and Simone and Rafael standing squarely beside the wooden porch "
        "sill. Walking calmly to row ten's tech console without touching a script page, I reach down in full "
        "view of the entire house, unplug the heavy XLR cable of the director's god-mic cleanly from Claire's "
        "desk, coil it neatly beside her open master logbook, and speak clearly across the open house without "
        "amplification: "
        '"Log one final binding rule into your book before six o\'clock Critics\' Freeze, Claire. From six PM '
        'tonight until Opening Night curtain falls, I surrender every directorial veto, backstage note, and '
        'row-ten override over Act Two\'s porch climax. Live rhythmic sovereignty on Cue Forty-Two belongs '
        'exclusively to Simone, Rafael, and your stamped cue book. If I step onto that apron or speak a single '
        'adjustment to page sixty-four or sixty-five during Critics\' Previews, Daniel immediately dissolves '
        'his Guild Comma Firewall and Simone locks her offstage boundary permanently past Opening Night. Only '
        'a physical safety hold from Claire overrides it. Martha, keep your folio closed; Hannah Doyle and '
        'Robert Gallagher can watch a play that nobody behind a desk is steering."'
    )
    script48 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "Bright work-lights illuminate the wooden porch. Martha Rosen sits taut in row six with her alligator folio closed across her lap; Daniel watches from row seven. At row ten, Julian unplugs the god-mic XLR cable cleanly from Claire's console and coils it neatly beside her open book.",
        "",
        "JULIAN",
        f"""Log one final binding rule into your book before six o'clock Critics' Freeze, Claire. From six PM tonight until Opening Night curtain falls, I surrender every directorial veto, backstage note, and row-ten override over Act Two's porch climax. Live rhythmic sovereignty on Cue Forty-Two belongs exclusively to Simone, Rafael, and your stamped cue book. If I step onto that apron or speak a single adjustment to page sixty-four or sixty-five during Critics' Previews, Daniel immediately dissolves his Guild Comma Firewall and Simone locks her offstage boundary permanently past Opening Night. Only a physical safety hold from Claire overrides it. Martha, keep your folio closed; Hannah Doyle and Robert Gallagher can watch a play that nobody behind a desk is steering. {sc("N", "rule_or_effect", "trg_critics_freeze_silence_oath", 100, {"name": "The Critics' Freeze No-Note Moratorium", "activation_status": "active", "condition": "From Monday 6:00 PM Critics' Freeze until Opening Night curtain falls, Julian surrenders all directorial veto, backstage notes, and row-ten microphone overrides over Act Two's porch climax, transferring full live rhythmic sovereignty on Cue Forty-Two exclusively to Simone, Rafael, and Claire's stamped book; any verbal adjustment or onstage intrusion by Julian immediately dissolves Daniel's Guild Comma Firewall and locks Simone's offstage boundary permanently beyond Opening Night.", "exceptions": ["Physical stage safety, electrical, or rigging emergencies called exclusively by stage manager Claire"], "hard_invariants": ["Strips Julian of every last vestige of directorial control during the highest-stakes nights of the run, proving genuine trust in unassisted ensemble flow over Svengali mastery"], "intensity_driver": "Maximum vulnerability entering Tuesday Critics' Preview with Robert Gallagher and Hannah Doyle seated in Row Four", "cooldown_or_timer_hours": 36.0, "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"]}, "Julian unplugged the row-ten god-mic and bound himself to the Critics' Freeze No-Note Moratorium", trigger_id="trg_critics_freeze_silence_oath", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"])}""",
        "",
        "Dead quiet hangs over five hundred empty crimson seats. Claire picks up the coiled black cable, drops it neatly into her lockable flight case, and stamps the margin of her master logbook.",
        "",
        "CLAIRE",
        "Unplugged, stowed, and witnessed at three-thirty-two PM. Zero directorial mic, zero Cue Forty-Two notes through Opening Night.",
        "",
        "In row six, Martha Rosen stares at the empty socket on Claire's desk for three long beats before letting out a short, rough exhale.",
        "",
        "MARTHA",
        f"""You are either the bravest fool on Forty-Fourth Street or you finally learned something I spent twenty years missing, Julian. Fine. My folio stays shut. Just pray Robert Gallagher respects silence more than fireworks. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "sharp_high_wire_pressure -> stark_respectful_surrender", "social_relational": "dropped_demands_for_pacing_trim_trusting_ensemble_sovereignty"}, "Martha Rosen accepted Julian's Critics' Freeze Moratorium and closed her folio")}""",
        "",
        "On the wooden apron, Rafael lets out a low whistle, glancing straight across at Simone with bright, unguarded grit.",
        "",
        "RAFAEL",
        "Unplugged the god-mic in front of Martha and handed us the whole porch before Critics' Night. All right, Kaczmarek. Put your feet up in row ten and watch us run your freeze clean.",
        "",
        "Simone stands motionless beside the porch sill, looking straight down the aisle at Julian. For the first time since Friday morning, the cold polish leaves her eyes entirely, replaced by quiet, unmistakable depth.",
        "",
        "SIMONE",
        f"""Ten days ago I walked away from a streaming deal that would have bought my mother a house in Vermont because I wanted one room in New York where nobody pulls wires behind the glass. {sc("M", "person_or_agent", "npc_simone", 75, {"emotional": "startled_deep_recognition -> unguarded_luminous_respect", "social_relational": "wall_cracking_organically_after_julian_surrendered_final_directorial_control"}, "Simone recognized Julian's irreversible surrender of the god-mic and recalled her Beat 7/12 Vermont-pilot wager")}""",
        "You buried the lighter, you ate Friday's tape alive in the Times, and you just cut your own microphone thirty hours before Hannah Doyle walks into row four. Call places for freeze run, Claire. Let us show them what lives on this wood.",
    ])

    beat48 = {
        "turn_metadata": {
            "beat_id": 48,
            "scene_title": "Surrender of the God-Mic",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-16T15:30:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026 | 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 20 minutes",
            "calendar_check": "Advances monotonically +4h 20m from Monday 11:10:00Z lounge to Monday 15:30:00Z mainstage final pre-freeze brush-up.",
            "why_cut_here": "Plants New Trigger #2 (trg_critics_freeze_silence_oath) via a stark, unforgettable physical gesture (unplugging and locking away the row-ten god-mic), weaves a rich Beat 7/12 distant callback to Simone's Vermont-house streaming deal, disarms Martha's panic, and earns the first authentic crack in Simone's armor without breaking her boundary prematurely.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to prove irrevocably that the play belongs to the ensemble rather than his ego; Martha wants commercial safety before Gallagher arrives; Simone wants final proof Julian will not reach for control under London's shadow.",
                    "what_if_they_fail": "If Julian clings to the mic, Simone's trust stays dead and Daniel's Guild firewall locks against him; by unplugging it, Julian accepts total helplessness during tomorrow's existential Critics' Preview.",
                    "why_now": "Two and a half hours before 6:00 PM Critics' Freeze locks the production permanently.",
                },
                "value_charge_flip": "directorial_control: surrendered_permanently -> earned_ensemble_trust_ignited",
                "active_opposition_and_clock": "30 hours until Robert Gallagher and Hannah Doyle sit in Row Four; 2.5 hours until 6:00 PM Critics' Freeze.",
                "someone_behaves_badly": "Martha initially sits primed to police every beat with her alligator folio, forcing Julian to call her out gently aloud in front of the entire company.",
            },
            "core_problem": "IS: To kill the Svengali myth completely and earn real human parity, Julian has just stripped away the last mechanical lever of his own job thirty hours before Critics' Preview. SHOULD: Real creative leadership peaks the exact second you can hand the instrument to free people and walk away from the controls.",
            "pressure_and_dilemma": "Julian is now bound by a strict no-note moratorium through Opening Night—meaning whatever happens when Hannah Doyle sits beside Robert Gallagher tomorrow night, he cannot intervene.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Explicitly wired as the enforcement penalty inside trg_critics_freeze_silence_oath if Julian ever breaks moratorium.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Full rhythmic sovereignty over Cue Forty-Two is now formally transferred to Simone and Rafael through Opening Night.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Reinforced by unplugging the god-mic; Simone explicitly cites the archived lighter alongside Julian's public honesty.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Aligned with Julian's public ego surrender in Nadia Osei's Monday column.",
                },
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Newly planted and logged by Claire at 3:32 PM; locks Julian's god-mic inside the flight case through Opening Night curtain.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Still formally locked offstage, yet Julian's voluntary coupling of its permanent lock to his freeze moratorium visibly moves Simone.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian just unplugged and locked away his own god-mic ahead of Hannah Doyle and Robert Gallagher",
                        "Julian voluntarily tied permanent offstage exile and Daniel's Guild shield to keeping his hands off Cue Forty-Two",
                    ],
                    "falsely_believes": [
                        "Julian might still try to catch her in the corridor after 6:00 PM freeze to see if her boundary softened",
                    ],
                    "hides": [
                        "A warm, fierce certainty rising cleanly beneath her guard that Julian finally proved his change in irreversible acts",
                    ],
                    "must_not_know": [
                        "That Julian intends to walk straight out the stage door at 6:10 PM without asking her for a single word",
                    ],
                    "nested_tom": [
                        "Simone believes how Julian leaves the building after six o'clock freeze will decide whether she knocks on his Hell's Kitchen door tonight",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Julian unplugged the god-mic and surrendered final control to Simone, Rafael, and Claire",
                        "The entire company is locked together tighter than any Broadway show she has produced in a decade",
                    ],
                    "falsely_believes": [
                        "Hannah Doyle is purely coming to New York to attack Julian on Arthur Lindholm's behalf",
                    ],
                    "hides": [
                        "Startled, genuine respect watching Julian bet his entire career on pure unassisted craft",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle will text Julian privately tomorrow morning asking for coffee on Ninth Avenue before curtain",
                    ],
                    "nested_tom": [
                        "Martha believes this gamble either wins a Pulitzer-level rave or burns them down cleanly with their dignity intact",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Julian gave him and Simone complete live ownership of Cue Forty-Two through Opening Night",
                    ],
                    "falsely_believes": [
                        "Simone and Julian might stay strictly professional forever after Friday's lounge",
                    ],
                    "hides": [
                        "Fierce brotherhood and electric confidence entering freeze run",
                    ],
                    "must_not_know": [
                        "Simone's private internal debate over walking to Hell's Kitchen tonight",
                    ],
                    "nested_tom": [
                        "Rafael believes Robert Gallagher is about to walk into the best Act Two on Broadway",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "The god-mic cable is locked inside her flight case and logged at 3:32 PM",
                    ],
                    "falsely_believes": [
                        "The rest of Monday evening will be quiet once 6:00 PM freeze signs off",
                    ],
                    "hides": [
                        "Deep quiet joy witnessing Simone's eyes soften for the first time since Friday morning",
                    ],
                    "must_not_know": [
                        "Whether Simone will lift her offstage lock tonight",
                    ],
                    "nested_tom": [
                        "Claire believes Julian just passed the hardest test of his life",
                    ],
                },
            },
            "cause_and_effect": "Martha pressured Julian to use the god-mic to trim Act Two in Beat 47 -> Because of that, Julian physically unplugs the god-mic in front of the whole house and binds himself to trg_critics_freeze_silence_oath, transferring complete rhythmic sovereignty to Simone and Rafael -> Irreversible consequence: Martha closes her folio in startled respect, Simone recalls her Beat 7/12 Vermont sacrifice with unmistakable warmth, and the company launches into its 6:00 PM freeze run wholly united.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Runs down the steps and kisses Julian onstage in front of the cast.",
                    "original_chosen_reaction": "Stays cleanly on the wooden porch, recalls her Beat 7/12 Vermont streaming sacrifice, lists his three irreversible actions plainly, and calls places for freeze run.",
                    "new_light_reframe": "Keeps her dignity and adult pacing immaculate—she registers the earned shift without collapsing her boundary onstage.",
                    "voice_fingerprint_check": "Grounded, unsentimental cadence ('a house in Vermont', 'cut your own microphone thirty hours before Hannah Doyle walks into row four').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Throws a tantrum and storms out threatening to close the theater.",
                    "original_chosen_reaction": "Stares at the empty mic socket for three beats, exhales roughly, concedes he may have learned something she missed for twenty years, and shuts her folio.",
                    "new_light_reframe": "Deepens Martha into a seasoned Broadway veteran who recognizes authentic lightning when she sees it.",
                    "voice_fingerprint_check": "Weathered Broadway wit ('bravest fool on Forty-Fourth Street', 'respects silence more than fireworks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure calm—unplugging that cable felt less like losing power than stepping out of a suit of armor ten sizes too heavy.",
                    "whole_life_pressure": "Two and a half hours until freeze locks cleanly at 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Simone's clear eyes softening cleanly down the center aisle; Martha shutting her alligator folio.",
                        "hearing": "The crisp metallic latch of Claire's flight case locking over the coiled XLR cable.",
                        "touch_and_kinesthetics": "Empty hands resting warm and light along the rail of row ten.",
                        "smell": "Clean stage wood and warm work-lights.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Hearing Simone ask on November 6 whether he could survive one hour without pulling a string."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_freedom",
                        "hidden_underlying_emotion": "deep_unforced_belonging_in_shared_craft",
                    },
                    "needs": ["Watch the 6:00 PM freeze run cleanly in silence and respect Simone's space completely afterward"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Long-held guard easing naturally—not through persuasion, but through undeniable, repeated character proof.",
                    "whole_life_pressure": "Needs to give one spotless freeze run before 6:00 PM so tomorrow night's lighting and sound lock cleanly.",
                    "sensory_perceptions": {
                        "sight": "The dark empty XLR socket on Claire's desk; Julian standing still in row ten without looking for applause.",
                        "hearing": "Rafael exhaling a bright whistle beside her on the wood.",
                        "touch_and_kinesthetics": "Solid clapboard rail steady beneath her fingertips.",
                        "smell": "Warm pine rosin and work-light dust.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing on this floor nine days ago choosing live truth over a Vermont streaming paycheck."],
                    "emotions": {
                        "surface_emotion": "luminous_grounded_clarity",
                        "hidden_underlying_emotion": "deep_rising_desire_to_see_julian_tonight_on_her_own_terms",
                    },
                    "needs": ["Nail the 6:00 PM freeze run and watch how Julian handles leaving the theater afterward"],
                    "intentions": "Take her mark beside Rafael and give Claire the cleanest freeze run of the week.",
                    "internal_monologue": "He buried the lighter, burned his own myth on Nadia's tape, and just locked his god-mic in a flight case with Hannah Doyle flying in tomorrow. Let us see if he lets me walk out alone at six.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative exhilaration owning his co-lead mark without a shadow of doubt.",
                    "whole_life_pressure": "Needs to pick up his pressed suit for opening-week photos after 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Claire's black flight case snapping shut over the god-mic cord.",
                        "hearing": "Simone calling places with that unmistakable Thursday-night fire back in her voice.",
                        "touch_and_kinesthetics": "Steady grounded stance along the painted wooden sill.",
                        "smell": "Fresh stage wood.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Feeling like a coat rack on November 4 compared to standing here as equal owner of Act Two."],
                    "emotions": {
                        "surface_emotion": "bright_unshakeable_command",
                        "hidden_underlying_emotion": "genuine_brotherhood_toward_julian",
                    },
                    "needs": ["Lock a flawless freeze run by 6:00 PM"],
                    "intentions": "Step onto stage right and deliver the sharpest run of his career.",
                    "internal_monologue": "Unplugged the mic in front of Martha Rosen. Hell of a move, Julian. Let us burn the floor down for freeze.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Rare awe momentarily eclipsing twenty years of commercial cynicism.",
                    "whole_life_pressure": "Needs to confirm final critics' comp seats with house management before 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "All five artists standing in effortless, unforced alignment under raw work-lights.",
                        "hearing": "The quiet snap of her own folio clasp closing.",
                        "touch_and_kinesthetics": "Warm leather folio resting flat across her knees.",
                        "smell": "Old velvet and wool.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Producing her very first off-Broadway hit thirty years ago when nobody had money and everybody trusted the room."],
                    "emotions": {
                        "surface_emotion": "dry_wry_surrender",
                        "hidden_underlying_emotion": "fierce_hope_they_conquer_gallagher_tomorrow",
                    },
                    "needs": ["Watch the freeze run silently and hold her nerve until Tuesday night"],
                    "intentions": "Sit back in row six without writing a single note.",
                    "internal_monologue": "God help me, I actually missed watching real theater. Do not let me down tomorrow night, kids.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Deep operational pride sealing the moratorium in ink.",
                    "whole_life_pressure": "Freeze cue sheet needs final timecode signatures at 6:00 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Coiled XLR cord tucked cleanly inside black foam.",
                        "hearing": "Simone calling places with complete vocal steadiness.",
                        "touch_and_kinesthetics": "Headset clicking comfortably over her ear.",
                        "smell": "Gaffer tape and warm dimmer dust.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Logging Julian's very first whisper-debt compact twelve nights ago—marvelling how far this room traveled."],
                    "emotions": {
                        "surface_emotion": "crisp_steady_warmth",
                        "hidden_underlying_emotion": "deep_pride_in_every_person_onstage",
                    },
                    "needs": ["Run a spotless freeze dress and sign the locked book by 6:00 PM"],
                    "intentions": "Call Lights One and lock every single technical cue for Tuesday Critics' Preview.",
                    "internal_monologue": "Twelve days from a brass lighter click to unplugging the god-mic. Places, everybody. Freeze run, go.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, profound vindication watching Julian wire the Guild firewall directly into his own self-restraint.",
                    "whole_life_pressure": "Has a 6:30 PM Guild courier waiting at the lobby desk for final frozen script pages.",
                    "sensory_perceptions": {
                        "sight": "Simone and Rafael stepping cleanly onto center marks from row seven.",
                        "hearing": "Claire calling Lights One across the quiet auditorium.",
                        "touch_and_kinesthetics": "Capped red pen tucked deep inside his jacket pocket.",
                        "smell": "Old velvet seats.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Deleting his Tuesday voice memo at Greg's desk nine days ago."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_pride",
                        "hidden_underlying_emotion": "unmistakable_respect_for_julian_kaczmarek",
                    },
                    "needs": ["Lock his frozen script at 6:00 PM sharp"],
                    "intentions": "Watch the entire freeze run in row seven without lifting his pen once.",
                    "internal_monologue": "Not a single note left in the room. Just the play. Good work, Julian.",
                    "offscreen_activity": "Watches the freeze run silently from row seven with his red pen capped, preparing to hand his final locked script to the Dramatists Guild courier at 6:00 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script48},
        "player_handoff": {
            "active_dilemma": "You unplugged the god-mic and locked yourself into the Critics' Freeze No-Note Moratorium, Martha closed her folio, and Simone's eyes finally thawed—now 6:00 PM Critics' Freeze locks in the green room.",
            "prompt": "Jump forward to Monday evening at 6:10 PM in the backstage green room right after the spotless freeze run locks—how do you handle leaving the room without crowding Simone's boundary?",
        },
    }

    return [
        (p45, beat45),
        (p46, beat46),
        (p47, beat47),
        (p48, beat48),
    ]


def build_chunk_05_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 49-52: Six O'Clock Freeze clean exit, Beat 50 consensual adult intimacy & fade-to-black, Beat 51 morning reckoning & Hannah Doyle text, Beat 52 Critics' Preview threshold cliffhanger."""

    # =========================================================================
    # BEAT 49: Mon Nov 16, 2026 - 18:10:00Z (+2 hours 40 minutes)
    # Backstage green room right after 6:00 PM Critics' Freeze locks cleanly.
    # Julian gives zero notes, receives earned solidarity from Daniel & Rafael,
    # and walks cleanly out the stage door without asking Simone for anything.
    # =========================================================================
    p49 = (
        "I step forward two hours and forty minutes to Monday evening at 6:10 PM in the warm backstage green "
        "room ten minutes after Claire stamped Critics' Freeze across her master book following a spotless, "
        "zero-note Act Two run. Pulling on my wool overcoat beside the corkboard without hovering near Simone's "
        "chair or fishing for a single private glance from her, I set my house keys cleanly in my pocket and "
        "speak briefly to the entire room before turning toward the stage door: "
        '"Freeze is stamped, the god-mic stays locked in Claire\'s flight case, and neither of you needs a '
        'single syllable from me between now and tomorrow night\'s eight o\'clock curtain. Daniel, thank you for '
        'holding the ink steady; Rafael, get real sleep tonight; Claire, see you at five-thirty tomorrow for '
        'half-hour prep. Goodnight, everybody."'
    )
    script49 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - EVENING",
        "",
        "Soft yellow lamps warm the cluttered green room. Claire clips her stamped Critics' Freeze call sheet onto the corkboard as Daniel slips his locked script into a Guild courier pouch. Julian buttons his dark wool overcoat neatly by the doorway without crossing toward Simone.",
        "",
        "JULIAN",
        "Freeze is stamped, the god-mic stays locked in Claire's flight case, and neither of you needs a single syllable from me between now and tomorrow night's eight o'clock curtain. Daniel, thank you for holding the ink steady; Rafael, get real sleep tonight; Claire, see you at five-thirty tomorrow for half-hour prep. Goodnight, everybody.",
        "",
        "Rafael steps over from the kettle, catching Julian's forearm once in a brief, solid grip with dry, unsentimental warmth.",
        "",
        "RAFAEL",
        f"""Hold up one second before you hit the alley, Kaczmarek. Ten days ago I thought you only knew how to rig a room from behind glass. You stood between my name and a hundred-fifty grand, put my billing in Equity ink, and just sat through freeze without grabbing the mic once. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "bright_unshakeable_command -> grounded_brotherhood_trust", "social_relational": "forged_unconditional_craft_brotherhood_with_julian"}, "Rafael gave Julian blunt, earned comradeship after the 6:00 PM Critics' Freeze run")}""",
        "Tomorrow night Robert Gallagher and Arthur Lindholm can bring the whole West End into row four. Simone and I are holding that porch clean.",
        "",
        "Daniel seals the heavy Guild envelope and lifts two fingers in a crisp, dry salute from beside the coffee counter.",
        "",
        "DANIEL",
        f"""Not a comma moves between now and Tuesday blackout, Julian. Guild courier takes the master copy in ten minutes. Go home, eat a real dinner, and leave your phone off until sunrise. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "quiet_grounded_pride -> genuine_unsentimental_kinship", "social_relational": "fully_reconciled_creative_partnership_entering_critics_week"}, "Daniel sealed the frozen Guild script and extended genuine creative comradeship to Julian")}""",
        "",
        "CLAIRE",
        "Callboard locked for Tuesday: company call six-thirty, Critics' Preview curtain eight sharp, zero backstage visitors permitted until after bows. Goodnight, Julian.",
        "",
        "Julian opens the heavy steel alley door and steps cleanly out into the cold November dusk without looking back once. The latch clicks shut behind him.",
        "",
        "Across the room by the mirror, Simone slowly lifts her dark wool coat off the hook, pausing two quiet seconds as she watches the closed steel door before speaking softly to Claire.",
        "",
        "SIMONE",
        f"""Did you see that, Claire? Not one lingering look in the doorway, not one clever line asking if Friday is forgiven. He just locked his mic in your case and walked straight out into the cold. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "unguarded_luminous_respect -> clear_autonomous_decision", "social_relational": "decided_freely_without_pressure_to_cross_back_to_julian_tonight"}, "Simone observed Julian honoring her boundary completely at 6:10 PM and made her own unpressured choice")}""",
        "Tell Rafael I am skipping diner dumplings tonight, Claire. I need a long walk down West Forty-Fourth to clear my head before I decide where I am knocking at eleven.",
    ])

    beat49 = {
        "turn_metadata": {
            "beat_id": 49,
            "scene_title": "Six O'Clock Freeze",
            "location_id": "green_room",
            "in_world_timestamp": "2026-11-16T18:10:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026 | 6:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m from Monday 15:30:00Z mainstage across the spotless 6:00 PM freeze run to Monday 18:10:00Z green room.",
            "why_cut_here": "Pays off Julian's discipline under both trg_critics_freeze_silence_oath and trg_offstage_parity_vow: Rafael and Daniel offer real, earned comradeship, Julian leaves cleanly without pushing Simone an inch, and Simone—completely unpressured—decides on her own adult terms to walk down West 44th and weigh knocking on his door at eleven.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to leave the company free and uncrowded after locking Critics' Freeze; Simone wants to know for certain whether Julian's respect for her boundary holds when there is no audience left to impress.",
                    "what_if_they_fail": "One manipulative glance or plea in the doorway would prove he was still waiting for a transactional reward.",
                    "why_now": "Freeze just stamped at 6:00 PM, closing the last rehearsal room before Tuesday's existential Critics' Preview.",
                },
                "value_charge_flip": "company_belonging: professional_truce -> authentic_chosen_kinship",
                "active_opposition_and_clock": "25 hours 50 minutes until Robert Gallagher and Hannah Doyle sit in Row Four for Tuesday's 8:00 PM Critics' Preview.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Everything institutional is now locked in ink and the company stands genuinely united, yet personal repair between Julian and Simone can only happen if Simone walks through the door completely uncoerced. SHOULD: Authentic belonging is given freely, never extracted.",
            "pressure_and_dilemma": "Julian leaves the theater empty-handed and alone—knowing he has done everything within his integrity and cannot force Simone to lift Friday's lock.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Locked into Daniel's final Dramatists Guild freeze master copy going out by courier at 6:20 PM.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Spotless freeze run confirmed; Rafael vows cleanly to hold the porch against Row Four tomorrow.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Cited warmly by Rafael as the irreversible turning point that cemented brotherhood.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Active ahead of Tuesday's Critics' Preview press coverage.",
                },
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Now officially live as 6:00 PM Critics' Freeze locks; Julian honored it cleanly through the final run and exited without a single note.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian honors the offstage boundary completely by leaving without a glance; paradoxically, that zero-pressure exit opens the door for Simone's free choice tonight.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian honored Critics' Freeze completely and walked straight out the stage door without asking her for forgiveness or attention",
                    ],
                    "falsely_believes": [
                        "Julian probably expects her boundary to stay shut until after Opening Night next week",
                    ],
                    "hides": [
                        "Deep, quiet certainty that she wants to walk up four flights in Hell's Kitchen tonight on completely rebuilt adult terms",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle's British Airways flight is already boarding at Heathrow to land JFK at 6:00 AM",
                    ],
                    "nested_tom": [
                        "Simone believes Claire noticed the exact second her mind settled on going to Julian's loft tonight",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Julian risked $150K to protect his billing, archived the lighter, and unplugged the god-mic cleanly",
                        "Freeze is stamped and locked for Tuesday",
                    ],
                    "falsely_believes": [
                        "Simone is going home early to rest alone tonight",
                    ],
                    "hides": [
                        "Real pride clasping Julian's arm as an equal partner",
                    ],
                    "must_not_know": [
                        "Simone's plan to knock on Julian's door around eleven tonight",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel finally likes Julian almost as much as he respects the play",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His Guild script is frozen in ink and Julian stayed silent through the entire final run",
                    ],
                    "falsely_believes": [
                        "Julian will actually keep his phone powered off until sunrise",
                    ],
                    "hides": [
                        "Warm, unsentimental gratitude for how this stormy rehearsal room turned into real art",
                    ],
                    "must_not_know": [
                        "That Simone is heading toward Hell's Kitchen tonight or that Hannah Doyle will text Julian at 7:50 AM",
                    ],
                    "nested_tom": [
                        "Daniel believes Tuesday's Critics' Preview will speak louder than anything Arthur Lindholm can stage in Row Four",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Critics' Freeze is stamped cleanly at 6:00 PM and Simone just hinted she may knock on Julian's door at eleven",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning will be calm until company call at 6:30 PM",
                    ],
                    "hides": [
                        "Quiet smile knowing Simone only opens doors she wants open",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle will ask Julian for noon coffee on Ninth Avenue tomorrow",
                    ],
                    "nested_tom": [
                        "Claire believes Julian earned tonight honestly",
                    ],
                },
            },
            "cause_and_effect": "Julian unplugged the god-mic and surrendered Cue Forty-Two sovereignty in Beat 48 -> Because of that, the 6:00 PM freeze run locks spotless with zero directorial interference, earning open brotherhood from Rafael and Daniel, and Julian walks straight out into the alley without asking Simone for mercy -> Irreversible consequence: Seeing zero manipulation or expectation left in him, Simone freely decides to walk West 44th and weigh crossing back over his Hell's Kitchen threshold tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gives a tearful speech calling Julian the greatest director alive.",
                    "original_chosen_reaction": "Grips Julian's forearm once briefly, lists the concrete receipts ($150K, Equity ink, unplugged mic), and vows cleanly to hold the porch tomorrow.",
                    "new_light_reframe": "Keeps male comradeship unsentimental, grounded, and earned through verifiable deeds.",
                    "voice_fingerprint_check": "Direct, rhythmic working-actor warmth ('Hold up one second before you hit the alley, Kaczmarek').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Chases Julian into the alley shouting his name.",
                    "original_chosen_reaction": "Lets the steel door latch completely shut without calling after him, remarks quietly to Claire on his total restraint, and decides to take a clear-headed evening walk before choosing on her own clock.",
                    "new_light_reframe": "Protects Simone's full adult agency and builds genuine HBO anticipation for Beat 50.",
                    "voice_fingerprint_check": "Unrushed, self-possessed clarity ('skipping diner dumplings tonight', 'before I decide where I am knocking at eleven').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet stillness walking into the cold alley—zero hunger to pull a wire, zero resentment over leaving alone.",
                    "whole_life_pressure": "Has not cooked a real meal in his loft since Thursday morning.",
                    "sensory_perceptions": {
                        "sight": "Claire's stamped Critics' Freeze sheet pinned straight on the corkboard; Rafael's steady, unguarded smile.",
                        "hearing": "The heavy steel alley door clicking clean behind his coat.",
                        "touch_and_kinesthetics": "Brief solid warmth of Rafael's grip on his forearm before cold November air hits his cheeks.",
                        "smell": "Green-room coffee fading into crisp Hell's Kitchen dusk.",
                        "taste": "Cold evening air.",
                    },
                    "triggered_memories": ["Standing in the same brick corridor Friday morning accepting Simone's lock without arguing."],
                    "emotions": {
                        "surface_emotion": "steady_unburdened_calm",
                        "hidden_underlying_emotion": "quiet_pride_in_earning_genuine_belonging",
                    },
                    "needs": ["Go home to Hell's Kitchen, eat cleanly, and let tomorrow arrive without forcing anything tonight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Long-guarded warmth finally aligning with clear-eyed rational judgment.",
                    "whole_life_pressure": "Needs real sleep before tomorrow's 8:00 PM Critics' Preview, yet knows she will not sleep until she faces Julian honestly.",
                    "sensory_perceptions": {
                        "sight": "The closed steel stage door holding steady after Julian stepped through without glancing back.",
                        "hearing": "Daniel sealing the Guild courier pouch beside the kettle.",
                        "touch_and_kinesthetics": "Heavy wool coat settling warmly across her shoulders.",
                        "smell": "Clean wool and faint stage tea.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Standing beside Julian's scarred oak table ten nights ago telling him she liked the man who did not try to win the room."],
                    "emotions": {
                        "surface_emotion": "composed_deliberate_calm",
                        "hidden_underlying_emotion": "charged_unmistakable_readiness_to_reopen_the_threshold",
                    },
                    "needs": ["Walk clear through the November air and meet Julian at eleven strictly on equal adult terms"],
                    "intentions": "Walk West 44th alone, eat something light, and buzz his Hell's Kitchen loft late tonight.",
                    "internal_monologue": "He did not even look back at the door. Not once. Ten nights ago I told him to keep the man who did not try to win the room. Looks like he finally listened.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded pride standing as co-lead of a frozen Broadway hit.",
                    "whole_life_pressure": "Dry cleaner on Ninth Avenue closes at 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Claire pinning the locked Tuesday call sheet to the corkboard.",
                        "hearing": "The stage door clicking neatly behind Julian.",
                        "touch_and_kinesthetics": "Backpack strap resting comfortably over one shoulder.",
                        "smell": "Warm coffee and cotton.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Walking out of this same room Friday evening ready to tear Julian's head off over two sentences in the Times."],
                    "emotions": {
                        "surface_emotion": "warm_blunt_resolve",
                        "hidden_underlying_emotion": "fierce_excitement_for_critics_preview",
                    },
                    "needs": ["Grab his pressed suit and get nine hours of sleep before Tuesday"],
                    "intentions": "Head down Ninth Avenue and rest up for tomorrow night's 8:00 PM curtain.",
                    "internal_monologue": "Wait until Robert Gallagher sees what we built on that porch. Not a nervous bone left in this building.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Rare authorial peace seeing his play frozen at its absolute sharpest.",
                    "whole_life_pressure": "Guild courier is waiting downstairs by the brass lobby doors.",
                    "sensory_perceptions": {
                        "sight": "Sealed Guild envelope resting crisp across his palms.",
                        "hearing": "Simone's quiet remark to Claire across the room.",
                        "touch_and_kinesthetics": "Smooth paper gum sealed tightly along the flap.",
                        "smell": "Paper and roasted coffee.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Standing in row four eleven nights ago convinced Julian was destroying his second act."],
                    "emotions": {
                        "surface_emotion": "dry_contented_steadiness",
                        "hidden_underlying_emotion": "deep_affection_for_this_improbable_ensemble",
                    },
                    "needs": ["Hand off the frozen script to the Guild courier and take his sister to dinner"],
                    "intentions": "Walk out to the lobby desk and leave the theater behind until Tuesday evening.",
                    "internal_monologue": "Eleven days ago I recorded him in secret to get him fired. Tonight I am handing the Dramatists Guild the best play I will ever write.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet warmth watching both the production and its people settle into true alignment.",
                    "whole_life_pressure": "Closing security checklist takes fifteen more minutes before she locks the loft.",
                    "sensory_perceptions": {
                        "sight": "Simone's calm, unmistakable gaze fixed briefly on the closed steel door.",
                        "hearing": "Quiet evening hum of the theater ventilation.",
                        "touch_and_kinesthetics": "Cool brass pushpins pressing clean into cork.",
                        "smell": "Old cedar and peppermint.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Handing Julian two coffees on November 6 while the whole production hung by a thread."],
                    "emotions": {
                        "surface_emotion": "steady_wry_warmth",
                        "hidden_underlying_emotion": "genuine_happiness_for_simone_and_julian",
                    },
                    "needs": ["Lock up St. Mark cleanly and get real rest before Critics' Preview"],
                    "intentions": "Finish the lockup sheet and head home to Queens by seven.",
                    "internal_monologue": "Walk slow down Forty-Fourth, Simone. He earned an honest door tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Rare stillness replacing weeks of frantic producer maneuvering.",
                    "whole_life_pressure": "Reviewing final Critics' Preview press seating chart one last time in her 45th Street office.",
                    "sensory_perceptions": {
                        "sight": "Robert Gallagher and Hannah Doyle's names side by side in Row Four on her desk monitor.",
                        "hearing": "Quiet midtown traffic four floors down.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting between both palms.",
                        "smell": "Fresh tea and leather.",
                        "taste": "Chamomile.",
                    },
                    "triggered_memories": ["Watching Julian unplug the god-mic three hours ago and feeling her own shoulders finally drop."],
                    "emotions": {
                        "surface_emotion": "grave_steady_resolve",
                        "hidden_underlying_emotion": "fierce_pride_backing_her_company_into_fire",
                    },
                    "needs": ["Ensure house hospitality and press protocol run spotless tomorrow night"],
                    "intentions": "Sign off the Tuesday press-list email and go home early for once.",
                    "internal_monologue": "Freeze run was transcendent. Tomorrow night Arthur Lindholm finds out whether two point two million buys more weight than truth.",
                    "offscreen_activity": "Finalizes Tuesday Critics' Preview press seating in her 45th Street office, quietly backing Julian's freeze moratorium ahead of Gallagher and Hannah Doyle's arrival.",
                },
            ],
        },
        "screenplay_beat": {"script": script49},
        "player_handoff": {
            "active_dilemma": "You honored both the Critics' Freeze No-Note Moratorium and Simone's offstage boundary completely, walking home alone into Hell's Kitchen—now five hours later your loft buzzer rings once at 11:20 PM.",
            "prompt": "Jump forward five hours and ten minutes to Monday night at 11:20 PM in your Hell's Kitchen loft as Simone steps off the elevator landing in the amber streetlamp light—how do you meet her at the oak table?",
        },
    }

    # =========================================================================
    # BEAT 50: Mon Nov 16, 2026 - 23:20:00Z (+5 hours 10 minutes, Time Skip #3)
    # Julian's Hell's Kitchen loft (mirroring Beats 13-14!).
    # CONSENSUAL ADULT INTIMACY (50% non-graphic soft-erotic prose + 50% crisp
    # HBO FADE TO BLACK). Strictly consenting adults (Simone 28, Julian 34).
    # MULTI-RULE COLLISION: trg_offstage_parity_vow (suppressed -> active) x
    # trg_critics_freeze_silence_oath (active). Zero cheap forgiveness—earned
    # through 15 beats of costly, irreversible choices!
    # =========================================================================
    p50 = (
        "I fast-forward five hours and ten minutes to Monday night at 11:20 PM in my quiet Hell's Kitchen loft, "
        "tall factory windows streaked with cold November wind while one low amber lamp lights the scarred oak "
        "table holding only two glasses of cold water and zero scripts, zero brass lighter, and zero stage notes. "
        "When the street buzzer chimes once and Simone steps off the landing in her dark wool coat, I leave two "
        "clean paces of open floor between us without presuming a single thing and say softly: "
        '"You do not owe me a word inside this door, Simone. No lighter on the oak table, no god-mic in the '
        'theater, no clever speech waiting to disarm you. If you walked up four flights to tell me Friday stays '
        'closed for good, say it straight and I will walk you to a cab. If you came back on your own terms, tell '
        'me the exact rule standing between us tonight."'
    )
    script50 = "\n".join([
        "INT. JULIAN'S HELL'S KITCHEN LOFT - NIGHT",
        "",
        "Amber streetlamp glow slants across tall factory glass and the scarred oak dining table, empty save for two glasses of cold water. Simone steps inside, slipping her chilled wool scarf off her shoulders as Julian holds two quiet paces back.",
        "",
        "JULIAN",
        "You do not owe me a word inside this door, Simone. No lighter on the oak table, no god-mic in the theater, no clever speech waiting to disarm you. If you walked up four flights to tell me Friday stays closed for good, say it straight and I will walk you to a cab. If you came back on your own terms, tell me the exact rule standing between us tonight.",
        "",
        "Simone sets her coat neatly over an oak chair, pausing beside the table where the tarnished lighter once sat ten nights ago. Her gaze stays dry, luminous, and completely unguarded.",
        "",
        "SIMONE",
        "Ten nights ago I stood beside this wood and told you to keep the man who did not try to win the room. Friday you forgot him in front of Lindholm, and I slammed the door hard because I will never be somebody's trophy.",
        "Zero cheap forgiveness on discount, Julian. You buried that lighter in Equity ink, took Nadia Osei's tape straight in the chest, protected Rafael at a hundred-fifty-thousand-dollar loss, unplugged your god-mic before Hannah Doyle arrives, and walked out at six without asking for grace.",
        f"""So Offstage Parity stands back on this oak table strictly on my clock: zero director armor, zero hidden cues, and break this table twice and there is no third door. Clear? {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 100, {"activation_status": "suppressed -> active", "intensity_level": "rebuilt_on_irreversible_costly_parity_no_third_door"}, "Simone freely lifted her offstage formality lock after Julian's irreversible sacrifices, restoring the Offstage Parity Rule with a strict zero-third-door invariant", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        f"""Now stop standing six feet away like you are waiting for Claire to call places. Come here. {sc("M", "person_or_agent", "npc_simone", 75, {"emotional": "clear_autonomous_decision -> deeply_charged_unmasked_intimacy", "social_relational": "rebuilt_earned_adult_parity_choosing_julian_freely"}, "Simone crossed the distance on rebuilt adult parity, choosing Julian freely without illusions")}""",
        "",
        "Simone closes the remaining floor herself, catching the collar of his dark wool shirt with warm, unhurried certainty and drawing his mouth down onto hers. Her lips part softly against his in a slow, deep kiss filled with quiet heat and equal command.",
        "",
        "Warm palms glide upward along his jawline and into his hair as his hands settle steadily at her waist, pulling her flush against his chest beside the amber-lit window. Breath mingles warm and unhurried between them while his lips trace slowly from the corner of her mouth along the delicate warmth beneath her ear and down the smooth line of her throat and collarbone.",
        "",
        "SIMONE",
        "Not a single wire left in the dark tonight. Just your pulse, my breath, and nobody keeping score until sunrise. Stay right there and let me feel you without the armor.",
        "",
        "Silk slips smoothly off her shoulder beneath warm fingertips caressing skin heated by close proximity, kissing slow and deep as she guides him backward across the quiet oak floor into the darkened bedroom doorway.",
        "",
        "FADE TO BLACK.",
    ])

    beat50 = {
        "turn_metadata": {
            "beat_id": 50,
            "scene_title": "The Threshold Unlocked",
            "location_id": "julian_loft",
            "in_world_timestamp": "2026-11-16T23:20:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026 | 11:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h 10m from Monday 18:10:00Z green room to Monday 23:20:00Z Hell's Kitchen loft.",
            "why_cut_here": "Pays off fifteen full beats of locked formality since Beat 35 without cheap forgiveness—Simone lifts trg_offstage_parity_vow strictly on her own adult terms after auditing every irreversible sacrifice Julian made, mirroring Beat 13/14's scarred oak table, and delivers a charged consensual adult sensual sequence (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants unmasked adult parity with zero illusions or second breaches; Julian wants to meet her completely stripped of director armor.",
                    "what_if_they_fail": "Any trace of Svengali status-play or self-congratulation kills their rebuilt trust permanently.",
                    "why_now": "Late on Critics' Preview Eve after Critics' Freeze locked and Julian walked away without asking for anything.",
                },
                "value_charge_flip": "personal_trust: locked_in_exile -> rebuilt_in_earned_unmasked_parity",
                "active_opposition_and_clock": "Less than twenty-one hours until Tuesday's Critics' Preview curtain with Hannah Doyle landing at JFK at 6:00 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Genuine connection can only return when both adults stand wholly equal with zero leverage left between them—and tomorrow morning Hannah Doyle arrives from London to test whether this change holds in daylight. SHOULD: Earned intimacy is quiet, unforced, and fiercely honest about its boundaries.",
            "pressure_and_dilemma": "Simone opens the door again with one razor-sharp invariant ('no third door'), placing real emotional stakes directly alongside tomorrow night's career-defining Critics' Preview.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Explicitly restored from suppressed to active by Simone's free adult choice on the scarred oak table, hardened with a permanent zero-third-door invariant.",
                },
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Collides constructively with trg_offstage_parity_vow: Julian's voluntary surrender of the god-mic directly enabled Simone's trust tonight, and any break tomorrow destroys both.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Locked safely in Daniel's frozen script while Julian and Simone step completely off theater property.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Left entirely behind on West 44th Street; zero rehearsal craft enters the loft tonight.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Simone explicitly cites the permanent Equity custody of the brass lighter and Rafael's locked billing as decisive proof behind her return.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Simone cites Julian's unsparing public confession on Nadia Osei's tape as the moment she knew he chose honesty over ego.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian honored every single boundary, buried the lighter permanently, confessed on Nadia's tape, protected Rafael, unplugged the god-mic, and walked away cleanly at 6:10 PM",
                        "She is lifting the offstage lock completely of her own free will with zero third chances",
                    ],
                    "falsely_believes": [
                        "They will have a quiet Tuesday morning together before evening call at St. Mark",
                    ],
                    "hides": [
                        "Deep, unguarded tenderness mingling with sharp awareness of how much tomorrow night matters to both of them",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle is already in the air over the Atlantic preparing to text Julian at 7:50 AM",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally understands that real closeness requires relinquishing every subtle form of control",
                    ],
                },
            },
            "cause_and_effect": "Julian honored Simone's boundary completely by walking out alone at 6:10 PM in Beat 49 -> Because of that, Simone comes freely to his Hell's Kitchen loft at 11:20 PM, recalls Beat 13/14's oak table, restores trg_offstage_parity_vow with a zero-third-door invariant, and meets him in unmasked consensual closeness -> Irreversible consequence: Rebuilt adult parity is sealed before sunrise—setting the emotional stakes sky-high when Hannah Doyle lands at JFK tomorrow morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Weeps 'I forgive you for everything' and erases Friday's breach.",
                    "original_chosen_reaction": "Audits every irreversible proof Julian paid ('not giving you cheap forgiveness on discount'), sets an explicit zero-third-door rule across the scarred oak table, and then claims the kiss with equal adult command.",
                    "new_light_reframe": "Turns intimacy into earned, razor-clear adult partnership rather than melodramatic amnesia.",
                    "voice_fingerprint_check": "Commanding, unsentimental warmth ('cheap forgiveness on discount', 'no third door', 'Come here').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total stillness replacing every old strategist impulse—present completely in warmth, breath, and genuine human connection.",
                    "whole_life_pressure": "Phone sits face-down across the kitchen counter on silent until sunrise.",
                    "sensory_perceptions": {
                        "sight": "Amber streetlamp gold catching Simone's dark hair and clear eyes beside the tall factory window.",
                        "hearing": "November wind brushing industrial glass and her steady, warm breath against his throat.",
                        "touch_and_kinesthetics": "Warmth of her palms along his jawline, soft silk slipping beneath his fingertips, close steady heat.",
                        "smell": "Cold November air on wool warming into cedar soap and clean skin.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Standing beside this exact oak table ten nights ago when the tarnished brass lighter sat between their glasses—feeling how free the room is without it."],
                    "emotions": {
                        "surface_emotion": "quiet_unguarded_warmth",
                        "hidden_underlying_emotion": "profound_earned_gratitude_and_presence",
                    },
                    "needs": ["Meet Simone completely without armor or performance"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete alignment between sharp intellect and deep physical desire—opening freely because she trusts her own judgment completely.",
                    "whole_life_pressure": "Critics' Preview curtain rises in less than twenty-one hours.",
                    "sensory_perceptions": {
                        "sight": "Empty scarred oak table gleaming under low amber glass; Julian holding completely still until she closes the floor.",
                        "hearing": "Low hum of the loft radiator and his quiet breath beside her ear.",
                        "touch_and_kinesthetics": "Warmth of his hands steady at her waist, lips tracing gently along her neck and collarbone, silk sliding smoothly off her shoulder.",
                        "smell": "Warm wool, clean cotton, and autumn night air.",
                        "taste": "Warmth of his kiss.",
                    },
                    "triggered_memories": ["Leaving the loft at 2:15 AM ten nights ago knowing for the first time nobody was performing."],
                    "emotions": {
                        "surface_emotion": "poised_charged_command",
                        "hidden_underlying_emotion": "deep_unmasked_tenderness_and_desire",
                    },
                    "needs": ["Reclaim genuine adult closeness completely stripped of theater games"],
                    "intentions": "Guide him cleanly into the bedroom with zero masks left between them.",
                    "internal_monologue": "No brass lighter on the table. No god-mic waiting downtown. Just the two of us with every card face-up. Stay right here until sunrise, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, unsentimental London skepticism mixed with genuine curiosity after reading Nadia Osei's Monday column at Heathrow.",
                    "whole_life_pressure": "Overnight British Airways cabin lights dim over the Atlantic; landing JFK at 6:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei's article 'The Lighter Leaves the Room' glowing faintly on her phone in airplane mode.",
                        "hearing": "Low cabin hum of jet engines over dark ocean.",
                        "touch_and_kinesthetics": "Wool travel shawl pulled close around her shoulders in business class.",
                        "smell": "Cabin dry air and faint bergamot tea.",
                        "taste": "Dry red wine.",
                    },
                    "triggered_memories": ["Walking out of Julian Kaczmarek's London rehearsal loft in 2023 swearing he would never put that brass lighter down."],
                    "emotions": {
                        "surface_emotion": "cool_wry_skepticism",
                        "hidden_underlying_emotion": "startled_curiosity_whether_julian_actually_changed",
                    },
                    "needs": ["Look Julian straight in the eye over coffee before sitting beside Robert Gallagher tonight"],
                    "intentions": "Land at JFK at 6:00 AM, check into the Carlyle, and text Julian directly asking for noon coffee on Ninth Avenue.",
                    "internal_monologue": "Arthur Lindholm paid for first class expecting me to hand Robert Gallagher a neat London autopsy. Funny—Nadia Osei says you locked the lighter in an Equity vault. Let us talk face to face before eight o'clock, Julian.",
                    "offscreen_activity": "Flies overnight from Heathrow toward JFK reading Nadia Osei's Monday column, deciding to text Julian directly on arrival rather than acting blindly as Lindholm's weapon.",
                },
            ],
        },
        "screenplay_beat": {"script": script50},
        "player_handoff": {
            "active_dilemma": "Simone freely lifted Friday's lock and rebuilt Offstage Parity with a strict zero-third-door rule—now daylight arrives on Critics' Preview Tuesday.",
            "prompt": "Cut cleanly past the fade-to-black to Tuesday morning at 7:50 AM across the scarred oak table as pale sunlight hits two coffee mugs and an unexpected text from JFK lights up your phone.",
        },
    }

    # =========================================================================
    # BEAT 51: Tue Nov 17, 2026 - 07:50:00Z (+8 hours 30 minutes, Time Skip #4)
    # Julian's Hell's Kitchen loft, morning-after psychological reckoning.
    # FADE IN. Clean HBO aftermath pairing with Beat 50!
    # Hannah Doyle texts directly from JFK asking for coffee on Ninth Avenue at
    # noon before deciding what she tells Robert Gallagher after tonight's curtain!
    # =========================================================================
    p51 = (
        "I cut eight hours and thirty minutes forward past the fade-to-black to Tuesday morning at 7:50 AM "
        "in the pale November daylight of my Hell's Kitchen loft, sitting across the scarred oak table from "
        "Simone over two steaming mugs of black coffee while city traffic wakes four floors below. When my "
        "phone chimes twice beside the sugar bowl, first Claire confirming box office is locked at one hundred "
        "percent with Robert Gallagher's press tickets cleared, and second a direct message from an unfamiliar "
        "UK number signed Hannah Doyle, I turn the screen face-up smoothly across the oak grain toward Simone "
        "without withholding a single word: "
        '"No secrets on this table, Simone. Claire confirmed Gallagher\'s press seats cleared box office for '
        'eight sharp. And read the second message straight off the glass: Hannah Doyle landed at JFK at six, '
        'knows Arthur Lindholm put her in row four beside Robert Gallagher tonight, and wants black coffee on '
        'Ninth Avenue at noon before she decides what she tells the critics after curtain. Tell me straight '
        'what you think of that trap before I answer a single letter."'
    )
    script51 = "\n".join([
        "INT. JULIAN'S HELL'S KITCHEN LOFT - MORNING",
        "",
        "FADE IN.",
        "",
        "7:50 AM. Pale Tuesday sun warms two stoneware coffee mugs across the scarred oak table. Simone sits opposite Julian in a dark knit sweater, hair tucked loosely behind one ear, reading the glowing phone he slides face-up across the wood.",
        "",
        "JULIAN",
        "No secrets on this table, Simone. Claire confirmed Gallagher's press seats cleared box office for eight sharp. And read the second message straight off the glass: Hannah Doyle landed at JFK at six, knows Arthur Lindholm put her in row four beside Robert Gallagher tonight, and wants black coffee on Ninth Avenue at noon before she decides what she tells the critics after curtain. Tell me straight what you think of that trap before I answer a single letter.",
        "",
        "Simone lifts her mug with steady calm, takes one slow swallow of hot coffee, and sets it down beside his glowing screen without a flicker of jealousy or panic.",
        "",
        "SIMONE",
        f"""First, thank you for sliding the phone face-up before touching the keyboard. That right there is the difference between last week and this morning, Julian. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_charged_unmasked_intimacy -> lucid_grounded_partnership", "knowledge_gained": "Read Hannah Doyle's 7:48 AM JFK text requesting noon coffee on Ninth Avenue before sitting beside Robert Gallagher tonight"}, "Simone registered Julian's immediate transparency over Hannah Doyle's text without jealousy or games")}""",
        "Second, read how she phrased it: 'before I decide what she tells the critics after curtain.' An actress flying across the Atlantic strictly to execute Arthur Lindholm's hit job does not text you at seven-forty-eight asking for black coffee on Ninth Avenue.",
        "She read Nadia Osei's column on the plane, Julian. She saw that you locked your famous lighter in an Equity vault, and she cannot believe the man who drove her out of a London loft in twenty-twenty-three actually put the whip down.",
        "",
        "Simone leans one forearm casually along the sunlit oak grain, eyes sharp, warm, and completely clear.",
        "",
        "SIMONE",
        "Go meet her at noon in plain daylight, Julian. Not to charm her, not to sell our play, and definitely not to ask her for mercy with Robert Gallagher.",
        "Bring Greg Okafor's stamped Equity archive receipt in your pocket only if she asks for proof, own whatever you broke in London without decorating it, and let her watch tonight's Act Two from row four with her own eyes.",
        f"""And remember one thing before we both walk into St. Mark tonight: last night on this floor worked because neither of us was trying to own the other. Keep that quiet inside your chest at noon, and London cannot touch you. {sc("M", "person_or_agent", "pc_julian", 50, {"knowledge_gained": "Received Hannah Doyle's direct text from JFK requesting noon coffee on Ninth Avenue before tonight's Critics' Preview"}, "Julian received Hannah Doyle's direct request for noon coffee and chose full transparency with Simone")}""",
        "",
        "Across the counter, Simone's own phone buzzes once with a text from Rafael showing a photo of St. Mark's marquee gleaming under crisp Tuesday sun.",
        "",
        "SIMONE",
        "Look at Rafael's caption: 'Twelve hours to Critics' Night. Even the sidewalk looks awake.' Text Hannah Doyle back yes for twelve sharp, Julian, and I will see you onstage at six-forty-five before half-hour call.",
    ])

    beat51 = {
        "turn_metadata": {
            "beat_id": 51,
            "scene_title": "Seven-Fifty Before Critics' Freeze",
            "location_id": "julian_loft",
            "in_world_timestamp": "2026-11-17T07:50:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 7:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "Advances monotonically +8h 30m from Monday 23:20:00Z fade-to-black to Tuesday 07:50:00Z Hell's Kitchen loft.",
            "why_cut_here": "Delivers the crisp HBO morning-after psychological reckoning paired with Beat 50's fade-to-black, proves Offstage Parity is genuinely transformed as Julian immediately lays Hannah Doyle's JFK text face-up on the oak table, reframes Hannah Doyle as a nuanced, formidable witness rather than a cartoon villain, and propels the story straight toward Tuesday's 8:00 PM Critics' Preview threshold.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah Doyle wants to judge face-to-face whether Julian actually outgrew his 2023 London self; Julian wants total transparency with Simone; Simone wants Julian to meet London without charm or manipulation.",
                    "what_if_they_fail": "Any defensive spin at noon confirms Hannah Doyle's worst London memories right before she sits beside Robert Gallagher at 8:00 PM.",
                    "why_now": "Twelve hours until Tuesday's existential Critics' Preview curtain.",
                },
                "value_charge_flip": "morning_after_intimacy: serene_rebuilt_trust -> sharp_daylight_reckoning_with_london",
                "active_opposition_and_clock": "Hannah Doyle's noon Ninth Avenue coffee test + 12 hours until Robert Gallagher's pen opens in Row Four.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Rebuilt adult parity feels luminous and unforced inside the loft, yet Julian's 2023 London history has physically landed at JFK and asked to look him in the eye before tonight's curtain. SHOULD: Real moral growth has to answer to the people it hurt before—not just the people who love it now.",
            "pressure_and_dilemma": "Julian must walk into noon coffee with Hannah Doyle stripped of every defensive trick, knowing she holds enormous informal sway over senior critic Robert Gallagher sitting beside her at 8:00 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Passed cleanly in morning daylight as Julian slides Hannah Doyle's text straight across the oak table without spinning or hiding a syllable.",
                },
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Active through tonight's 8:00 PM Critics' Preview curtain; Simone reminds Julian they meet onstage at 6:45 PM with zero notes.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Locked intact across Daniel's frozen script entering Critics' Night.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Ready for live Critics' Preview execution under Robert Gallagher and Hannah Doyle's gaze.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Simone points out that Greg's stamped Equity archive receipt for the lighter is the very fact that intrigued Hannah Doyle on the plane.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei's Monday column reshaped Hannah Doyle's expectations mid-flight before Arthur Lindholm could poison the well completely.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Robert Gallagher's Row Four press seats cleared box office for 8:00 PM",
                        "Hannah Doyle landed at JFK at 6:00 AM and texted Julian directly for noon coffee on Ninth Avenue",
                        "Rafael sent a bright morning photo of St. Mark's marquee twelve hours before curtain",
                    ],
                    "falsely_believes": [
                        "Hannah Doyle will probably give Julian a clear yes-or-no verdict over coffee at noon",
                    ],
                    "hides": [
                        "Deep quiet joy feeling how clean, unhurried, and solid their morning feels without a shred of theater armor",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle will leave noon coffee genuinely unsettled yet deliberately refuse to promise what she will tell Robert Gallagher until she watches Act Two live",
                    ],
                    "nested_tom": [
                        "Simone believes Hannah Doyle read Nadia's column and wants to see with her own eyes if Julian actually put down the whip",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Arthur Lindholm paid for her seat beside senior critic Robert Gallagher in Row Four tonight expecting a sharp critique of Julian's methods",
                        "Nadia Osei's Monday column claims Julian permanently archived his brass lighter at Equity and apologized on record",
                    ],
                    "falsely_believes": [
                        "Julian might still try to stage-manage their noon coffee with rehearsed humility",
                    ],
                    "hides": [
                        "Complex, unsentimental curiosity—partly wanting proof he truly changed, partly guarding the scar he left in London three years ago",
                    ],
                    "must_not_know": [
                        "That Simone already read her 7:48 AM text over coffee with Julian and encouraged him to meet her unadorned",
                    ],
                    "nested_tom": [
                        "Hannah believes Arthur Lindholm underestimates how easily she spots fake remorse from a director",
                    ],
                },
            },
            "cause_and_effect": "Simone and Julian rebuilt unmasked adult parity across the oak table in Beat 50 -> Because of that, when Hannah Doyle texts from JFK at 7:48 AM asking for noon coffee before sitting beside Robert Gallagher, Julian slides the screen face-up immediately and Simone reads Hannah's real curiosity cleanly -> Irreversible consequence: Julian agrees to meet his 2023 London past unadorned in daylight twelve hours before Critics' Preview curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gets jealous of Hannah Doyle or demands to tag along to the coffee shop.",
                    "original_chosen_reaction": "Reads Hannah's exact phrasing like a sharp dramaturge, immediately sees Nadia's column shook Lindholm's hit-job script, and sends Julian alone in daylight with zero possessiveness.",
                    "new_light_reframe": "Demonstrates mature, unshakeable adult partnership contrasting sharply with earlier control games.",
                    "voice_fingerprint_check": "Crisp, clear-eyed analytical warmth ('An actress flying across the Atlantic strictly to execute Arthur Lindholm's hit job does not text you at seven-forty-eight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded morning peace holding steady straight through London's unexpected arrival.",
                    "whole_life_pressure": "Noon coffee on Ninth Avenue in four hours; Critics' Preview curtain in twelve.",
                    "sensory_perceptions": {
                        "sight": "Pale November sunlight stretching across the scarred oak table; Simone's clear, unhurried smile over her stoneware mug.",
                        "hearing": "Soft clink of ceramic on oak and muted Ninth Avenue delivery trucks four floors down.",
                        "touch_and_kinesthetics": "Warm mug resting steady in his palm.",
                        "smell": "Fresh dark roast coffee and cool loft air.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["The exact morning-after counter four days ago when StageWire and Nadia's email hit—noticing how differently this room breathes now."],
                    "emotions": {
                        "surface_emotion": "calm_transparent_steadiness",
                        "hidden_underlying_emotion": "quiet_readiness_to_face_london_honestly",
                    },
                    "needs": ["Meet Hannah Doyle at noon without armor and walk into St. Mark at 6:45 PM completely clear"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded certainty knowing she does not have to police Julian anymore.",
                    "whole_life_pressure": "Needs to head back to Grove Street by 9:30 AM for vocal rest and lunch before evening call.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle's crisp message glowing face-up between two mugs; Rafael's sunlit marquee photo on her own phone.",
                        "hearing": "Morning pigeons shifting along the industrial window ledge.",
                        "touch_and_kinesthetics": "Soft wool sleeves resting warm along the sunlit oak.",
                        "smell": "Fresh coffee and clean linen.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Reading Hannah Doyle's quoted warning about the brass lighter four mornings ago in this exact kitchen."],
                    "emotions": {
                        "surface_emotion": "lucid_warm_poise",
                        "hidden_underlying_emotion": "deep_quiet_trust_entering_critics_night",
                    },
                    "needs": ["Conserve vocal warmth all day and step onto the porch at 8:00 PM completely present"],
                    "intentions": "Finish coffee with Julian, rest at Grove Street, and meet the full company onstage at 6:45 PM.",
                    "internal_monologue": "He turned the phone face-up before typing a single letter. Go look London in the eye at noon, Julian. Tonight belongs to the play.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp unsentimental vigilance bracing for Julian's reply.",
                    "whole_life_pressure": "Carlyle suite luggage still half-unpacked; jet lag humming softly behind her temples.",
                    "sensory_perceptions": {
                        "sight": "Upper East Side skyline bright past tall hotel curtains.",
                        "hearing": "Soft chime of her phone confirming Julian's plain reply: 'Twelve sharp. Ninth Avenue.'",
                        "touch_and_kinesthetics": "Warm porcelain teacup steady between her hands.",
                        "smell": "Earl Grey tea and crisp hotel linen.",
                        "taste": "Bergamot.",
                    },
                    "triggered_memories": ["Standing on a West End rehearsal mark three years ago watching Julian click a brass lighter to break her voice."],
                    "emotions": {
                        "surface_emotion": "dry_wary_composure",
                        "hidden_underlying_emotion": "real_curiosity_about_who_is_walking_into_noon_coffee",
                    },
                    "needs": ["Test Julian plainly at noon without giving away what she will say to Robert Gallagher until after curtain"],
                    "intentions": "Take a cab down to Ninth Avenue at 11:45 AM and judge Julian Kaczmarek strictly on what stands across the table.",
                    "internal_monologue": "Twelve sharp, no flourish, no excuses. All right, Julian. Let us see whether you actually learned to breathe without a brass click.",
                    "offscreen_activity": "Checks into the Carlyle after landing from Heathrow, receives Julian's plain confirmation for noon coffee on Ninth Avenue, and prepares to test him face-to-face before tonight's Critics' Preview.",
                },
            ],
        },
        "screenplay_beat": {"script": script51},
        "player_handoff": {
            "active_dilemma": "You met Simone with total morning transparency and agreed to face Hannah Doyle unadorned at noon—now evening arrives at St. Mark Repertory seventy-five minutes before Critics' Preview curtain.",
            "prompt": "Jump forward to Tuesday evening at 6:45 PM on the amber-lit St. Mark apron right before half-hour call as the full company gathers and Row Four fills with Robert Gallagher, Nadia Osei, Arthur Lindholm, and Hannah Doyle.",
        },
    }

    # =========================================================================
    # BEAT 52: Tue Nov 17, 2026 - 18:45:00Z (+10 hours 55 minutes, Time Skip #5)
    # St. Mark mainstage apron, 75 minutes before Tuesday 8:00 PM Critics' Preview!
    # CHUNK 5 CLIFFHANGER — THRESHOLD OF SEASON 1 FINALE (CH6 BEATS 53-64).
    # Julian delivers his clean report of noon coffee with Hannah Doyle (unsettled
    # by his honesty yet making zero promises before watching Act Two live);
    # Claire confirms Robert Gallagher, Nadia Osei, Arthur Lindholm, and Hannah
    # Doyle have all confirmed Row Four; trg_critics_freeze_silence_oath locks
    # Julian hands-off as half-hour approaches!
    # =========================================================================
    p52 = (
        "I fast-forward ten hours and fifty-five minutes to Tuesday evening at 6:45 PM on the amber-lit St. Mark "
        "mainstage apron, seventy-five minutes before Critics' Preview curtain, where Simone, Rafael, Daniel, "
        "Claire, and Martha stand quietly around the wooden porch sill before half-hour call clears the deck. "
        "Keeping both hands resting easily at my sides with the row-ten god-mic still locked inside Claire's "
        "flight case behind us, I give the whole company the plain truth of my noon coffee with Hannah Doyle "
        "without softening a single edge: "
        '"No notes, Claire, my moratorium holds to the letter. Just one plain fact before half-hour call so '
        'nobody walks out blind. I sat across from Hannah Doyle on Ninth Avenue at noon, owned what I broke in '
        'London in twenty-twenty-three without defending myself, and laid Greg Okafor\'s Equity lighter receipt '
        'on the saucer. She did not forgive London and she refused to promise a single word about what she tells '
        'Robert Gallagher after curtain. She said she is sitting in row four, seat two tonight strictly to watch '
        'whether the silence onstage belongs to the actors or to me. At eight o\'clock I am sitting in the back '
        'row with my hands off every switch. The porch is yours."'
    )
    script52 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING",
        "",
        "Low amber pre-show glow warms the clapboard porch. Behind row ten, Claire's locked black flight case rests shut over the unplugged god-mic. Simone, Rafael, Daniel, Claire, and Martha gather cleanly beside the wooden sill facing Julian.",
        "",
        "JULIAN",
        "No notes, Claire, my moratorium holds to the letter. Just one plain fact before half-hour call so nobody walks out blind. I sat across from Hannah Doyle on Ninth Avenue at noon, owned what I broke in London in twenty-twenty-three without defending myself, and laid Greg Okafor's Equity lighter receipt on the saucer. She did not forgive London and she refused to promise a single word about what she tells Robert Gallagher after curtain. She said she is sitting in row four, seat two tonight strictly to watch whether the silence onstage belongs to the actors or to me. At eight o'clock I am sitting in the back row with my hands off every switch. The porch is yours.",
        "",
        "Claire glances once down at her glowing box-office tablet, then lifts crisp, steady eyes across the company.",
        "",
        "CLAIRE",
        f"""Press desk just verified all four VIP check-ins for row four at eight sharp: senior critic Robert Gallagher in seat one, Hannah Doyle in seat two, Arthur Lindholm in seat three, and Nadia Osei confirmed in row nine covering Critics' Preview for the Times. {sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "steady_wry_warmth -> razor_opening_night_command", "knowledge_gained": "Verified Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei all checked in for Tuesday 8:00 PM Critics' Preview"}, "Claire verified all four high-stakes Critics' Preview VIPs and locked the deck for half-hour call")}""",
        "Zero backstage visitors, zero directorial mic, five hundred sixteen tickets scanned and sold out. Fifteen minutes to half-hour call.",
        "",
        "Martha Rosen adjusts her charcoal coat collar beside the steps, studying Julian for two sharp seconds before nodding once with fierce, unsentimental grit.",
        "",
        "MARTHA",
        f"""Arthur Lindholm's two-point-two-million West End cushion is gone, Robert Gallagher's pen is uncapped in row four, and London is sitting right beside him waiting to see whether your repentance is real or just better PR. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "grave_steady_resolve -> fierce_all_in_solidarity", "social_relational": "fully_aligned_with_company_entering_critics_preview"}, "Martha stood fully beside the company entering the existential Critics' Preview night")}""",
        "Everything we built over fourteen brutal days comes down to two live hours starting at eight sharp. Show them something money cannot stage-manage, Julian.",
        "",
        "Daniel rests one steady hand briefly against the wooden porch doorframe, glancing across at Rafael and Simone.",
        "",
        "DANIEL",
        "Four words on page sixty-five, three silent counts in ink, and nobody pulling a wire behind the glass. Let Robert Gallagher listen to that.",
        "",
        "Rafael touches his knuckles once against the painted wooden sill, grinning cleanly at Simone before nodding toward Julian.",
        "",
        "RAFAEL",
        "Go take your back-row seat, Kaczmarek. Tonight we show London who owns Forty-Fourth Street.",
        "",
        "Simone steps quietly onto her center mark under Amber Nine, meeting Julian's eyes across the open apron with luminous, completely unmasked stillness.",
        "",
        "SIMONE",
        f"""No lighter, no god-mic, no armor. Sit in the dark and watch us fly, Julian. {sc("N", "rule_or_effect", "trg_critics_freeze_silence_oath", 75, {"activation_status": "active -> firing", "intensity_level": "live_critics_preview_countdown_hands_off_curtain"}, "Critics' Preview countdown engaged under the active Critics' Freeze No-Note Moratorium with Robert Gallagher and Hannah Doyle seated in Row Four", trigger_id="trg_critics_freeze_silence_oath", targets=["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"])}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Deck clear for pre-show sweep! Places for Critics' Preview half-hour in fifteen minutes, company. House doors open at seven-thirty sharp.",
    ])

    beat52 = {
        "turn_metadata": {
            "beat_id": 52,
            "scene_title": "Row Four, Seat One",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-17T18:45:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026 | 6:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 55 minutes",
            "calendar_check": "Advances monotonically +10h 55m from Tuesday 07:50:00Z Hell's Kitchen loft across Julian's noon Ninth Avenue coffee with Hannah Doyle to Tuesday 18:45:00Z St. Mark mainstage apron.",
            "why_cut_here": "Locks the exact, high-stakes threshold cliffhanger for Chunk 6 Season 1 Finale (Beats 53-64): Julian faced Hannah Doyle unadorned without buying cheap forgiveness, Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei are all verified in the house, Martha's entire spring solvency rides on tonight's reviews, and trg_critics_freeze_silence_oath strips Julian of every control as Critics' Preview doors prepare to open.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The united St. Mark company wants their pure, unassisted Act Two flow to conquer Robert Gallagher and answer Hannah Doyle's London skepticism; Arthur Lindholm wants Row Four to expose any remaining fracture and sink spring capitalization.",
                    "what_if_they_fail": "A hostile review from Robert Gallagher or a devastating intermission verdict from Hannah Doyle destroys St. Mark's spring solvency without Lindholm's $2.2M West End floor.",
                    "why_now": "75 minutes until Tuesday's 8:00 PM Critics' Preview curtain—zero retakes, zero god-mic, zero financial net.",
                },
                "value_charge_flip": "pre_curtain_readiness: exposed_with_zero_controls -> unified_transcendent_precipice",
                "active_opposition_and_clock": "Robert Gallagher (Seat 401), Hannah Doyle (Seat 402), Arthur Lindholm (Seat 403), and Nadia Osei (Row 9) checking in for 8:00 PM Critics' Preview curtain.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Every manipulative shield, financial cushion, and directorial lever is gone—leaving Julian, Simone, Rafael, Daniel, Claire, and Martha standing exposed before the sharpest critic in New York and the sharpest ghost from London. SHOULD: Art and human parity earned at full cost must finally speak entirely for themselves under the hottest lights on Broadway.",
            "pressure_and_dilemma": "Julian must sit powerless in the back row under trg_critics_freeze_silence_oath while Robert Gallagher, Hannah Doyle, and Arthur Lindholm watch live—knowing any break of his oath voids both Daniel's Guild shield and Simone's rebuilt Offstage Parity permanently.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_critics_freeze_silence_oath",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Engages live entering Critics' Preview countdown; Julian's god-mic remains locked in Claire's flight case as house doors prepare to open.",
                },
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Rebuilt cleanly on transparent adult parity; Simone's luminous calm onstage reflects total mutual trust.",
                },
                {
                    "trigger_id": "trg_three_count_porch_silence",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael", "pc_julian"],
                    "interaction_or_collision": "Armed for live Critics' Preview climax directly in front of Robert Gallagher, Hannah Doyle, and Arthur Lindholm.",
                },
                {
                    "trigger_id": "trg_guild_comma_firewall",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_halvorsen", "npc_martha"],
                    "interaction_or_collision": "Daniel's four words and three silent counts stand frozen in Dramatists Guild ink entering curtain.",
                },
                {
                    "trigger_id": "trg_billing_parity_lock",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_greg", "npc_martha"],
                    "interaction_or_collision": "Rafael and Simone share equal Playbill marquee billing while the tarnished brass lighter stays sealed in Equity vault.",
                },
                {
                    "trigger_id": "trg_ensemble_press_parity",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_daniel", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei returns to Row Nine covering Critics' Preview and post-curtain reaction.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian met Hannah Doyle honestly at noon without buying cheap forgiveness",
                        "Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei are all checked in for 8:00 PM curtain",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm will sit quietly through the show once Gallagher is beside him",
                    ],
                    "hides": [
                        "Electric, transcendent calm ready to give the defining performance of her career",
                    ],
                    "must_not_know": [
                        "What unexpected intermission or post-curtain confrontation Hannah Doyle and Lindholm may spark in Chunk 6",
                    ],
                    "nested_tom": [
                        "Simone believes Hannah Doyle will know within sixty seconds of Act Two that nobody onstage is performing under a leash",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Robert Gallagher, Hannah Doyle, and Lindholm are in Row Four",
                        "His equal co-lead billing is printed cleanly on every Playbill in the house",
                    ],
                    "falsely_believes": [
                        "Once tonight's curtain falls, the war with Lindholm is over",
                    ],
                    "hides": [
                        "Pure, fearless joy standing beside Simone on Broadway's biggest night",
                    ],
                    "must_not_know": [
                        "Whether Gallagher's review will be a historic rave or a razor-edged debate",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian sitting hands-off in the back row is the clearest answer London could ever ask for",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His frozen script, four restored words, and three-count silence are going live in front of Robert Gallagher at 8:00 PM",
                    ],
                    "falsely_believes": [
                        "Gallagher will focus purely on the play's text and stillness",
                    ],
                    "hides": [
                        "Quiet awe watching the whole company stand together without a single fracture left",
                    ],
                    "must_not_know": [
                        "What Hannah Doyle actually whispers to Robert Gallagher at intermission",
                    ],
                    "nested_tom": [
                        "Daniel believes this company just earned every single second of whatever comes next",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Without Lindholm's $2.2M West End floor, St. Mark's spring survival rides squarely on tonight's Critics' Preview reviews",
                        "Julian gave Hannah Doyle an unvarnished noon meeting with zero spin",
                    ],
                    "falsely_believes": [
                        "Hannah Doyle is still leaning heavily toward Lindholm's camp before curtain",
                    ],
                    "hides": [
                        "Fierce, unexpected pride standing with Julian, Daniel, Simone, and Rafael all-in",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle was deeply shaken by seeing Greg Okafor's stamped Equity lighter receipt at noon",
                    ],
                    "nested_tom": [
                        "Martha believes tonight's Critics' Preview will either make Broadway history or break her heart cleanly",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "All 516 seats are scanned sold out and Gallagher, Hannah Doyle, Lindholm, and Nadia Osei are verified for 8:00 PM",
                        "The god-mic stays locked inside her flight case under trg_critics_freeze_silence_oath",
                    ],
                    "falsely_believes": [
                        "Pre-show check-in will proceed without a single lobby incident",
                    ],
                    "hides": [
                        "Sharp, exhilarating focus calling the biggest night of her stage-management career",
                    ],
                    "must_not_know": [
                        "What live curveball awaits during Act One, intermission, or Act Two in Chunk 6",
                    ],
                    "nested_tom": [
                        "Claire believes nobody in New York has ever walked into a Critics' Preview cleaner than this room",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Julian met her unadorned at noon, owned 2023 London cleanly, and showed her Actors' Equity's permanent archive receipt for the brass lighter",
                        "She sits in Row Four Seat Two beside senior critic Robert Gallagher and Arthur Lindholm at 8:00 PM",
                    ],
                    "falsely_believes": [
                        "There might still be a subtle trace of Julian's old conditioning hidden inside Simone's Act Two stillness",
                    ],
                    "hides": [
                        "Startled, reluctant admiration that Julian did not beg her for a single favorable word at noon",
                    ],
                    "must_not_know": [
                        "That Julian unplugged his own god-mic and surrendered Cue Forty-Two sovereignty thirty hours ago",
                    ],
                    "nested_tom": [
                        "Hannah believes watching Simone and Rafael live from Row Four will tell her in ten seconds whether Julian truly changed",
                    ],
                },
            },
            "cause_and_effect": "Julian agreed to meet Hannah Doyle unadorned at noon in Beat 51 -> Because of that, he owned 2023 London honestly without begging for mercy, leaving Hannah unsettled and uncommitted heading into Row Four Seat Two beside senior critic Robert Gallagher -> Irreversible consequence: With Lindholm's West End money gone and Julian bound hands-off under trg_critics_freeze_silence_oath, the united St. Mark company stands at the exact threshold of Season 1 Finale's Critics' Preview / Opening Night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Gives a tearful Hollywood locker-room speech about friendship.",
                    "original_chosen_reaction": "States the brutal $2.2M capitalization math in one breath, names Gallagher's uncapped pen and London's scrutiny, and challenges Julian cleanly to show them something money cannot stage-manage.",
                    "new_light_reframe": "Honors Martha's unsentimental Broadway steel while showing she is genuinely all-in with her company.",
                    "voice_fingerprint_check": "Sharp veteran producer cadence ('uncapped in row four', 'something money cannot stage-manage').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Clings to Julian anxiously before half-hour call.",
                    "original_chosen_reaction": "Steps straight onto her center mark under Amber Nine and sends Julian to the back row with luminous, effortless joy ('Sit in the dark and watch us fly, Julian').",
                    "new_light_reframe": "Captures the exact thematic triumph of the entire arc: authentic flow, belonging, and earned freedom.",
                    "voice_fingerprint_check": "Luminous, economical Broadway lead poise ('No lighter, no god-mic, no armor. Sit in the dark and watch us fly, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, lucid stillness standing empty-handed on the apron—every illusion burned off, every relationship real, ready for the curtain.",
                    "whole_life_pressure": "Seventy-five minutes until Robert Gallagher, Hannah Doyle, and Arthur Lindholm judge everything St. Mark built.",
                    "sensory_perceptions": {
                        "sight": "Amber pre-show warmth across the wooden porch; Simone luminous on center mark; Claire's locked black flight case behind row ten.",
                        "hearing": "Claire's crisp headset voice clearing the deck for Critics' Preview half-hour.",
                        "touch_and_kinesthetics": "Empty hands resting easy at his sides.",
                        "smell": "Warm pine rosin, amber gel heat, clean stage air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on white spike tape fourteen nights ago clicking a tarnished brass lighter—marveling at the lifetime traveled since that click."],
                    "emotions": {
                        "surface_emotion": "serene_unflinching_presence",
                        "hidden_underlying_emotion": "quiet_fierce_joy_watching_his_ensemble_own_the_stage",
                    },
                    "needs": ["Take his back-row seat cleanly at 8:00 PM and honor trg_critics_freeze_silence_oath through Opening Night"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Peak creative flow humming effortless and unguarded beneath Amber Nine.",
                    "whole_life_pressure": "Half-hour call hits in fifteen minutes; costume pins and vocal warm-up ready in dressing room one.",
                    "sensory_perceptions": {
                        "sight": "Julian standing calm and completely unarmed ten feet across the warm wood.",
                        "hearing": "Rafael's knuckles tapping the clapboard sill with fearless ease.",
                        "touch_and_kinesthetics": "Solid floorboards beneath her rehearsal shoes.",
                        "smell": "Warm stage lamps and wood.",
                        "taste": "Warm honey-lemon.",
                    },
                    "triggered_memories": ["Asking Julian on November 4 whether he clicked that lighter to save Act Two or just prove he still could."],
                    "emotions": {
                        "surface_emotion": "luminous_effortless_command",
                        "hidden_underlying_emotion": "deep_unmasked_love_and_artistic_freedom",
                    },
                    "needs": ["Give Robert Gallagher, Hannah Doyle, and five hundred sixteen strangers the truest performance of her life"],
                    "intentions": "Head to dressing room one for half-hour prep and step onto that porch at 8:00 PM completely free.",
                    "internal_monologue": "Row four, seat one and two. Let London watch. Nobody in this house is holding a wire tonight.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure competitive joy grounded in real brotherhood and locked above-the-title parity.",
                    "whole_life_pressure": "Fresh Playbill stack downstairs carries his name side-by-side with Simone's above the title.",
                    "sensory_perceptions": {
                        "sight": "Simone radiant on center mark; Martha nodding hard beside the stairs.",
                        "hearing": "Claire calling deck clear over the house speakers.",
                        "touch_and_kinesthetics": "Painted clapboard grain solid beneath his knuckles.",
                        "smell": "Stage rosin and warm wood.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Standing in the green room fourteen nights ago hungry just to stop feeling like a coat rack."],
                    "emotions": {
                        "surface_emotion": "fearless_bright_command",
                        "hidden_underlying_emotion": "deep_gratitude_for_every_person_on_this_deck",
                    },
                    "needs": ["Dress for half-hour call and tear the roof off Act Two in front of Robert Gallagher"],
                    "intentions": "Head backstage with Simone and own every second of tonight's run.",
                    "internal_monologue": "My name above the title on a sold-out Broadway Critics' Preview. Let us show Robert Gallagher what a porch sounds like.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, profound authorial stillness—zero regret over a single deleted page.",
                    "whole_life_pressure": "His sister is seated in row ten waiting for house doors to open at 7:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Five hundred sixteen empty crimson seats gleaming softly under house glow.",
                        "hearing": "Distant lobby chatter already rising outside the brass doors.",
                        "touch_and_kinesthetics": "Cool painted porch doorframe steady under his palm.",
                        "smell": "Old velvet and warm wood.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Snapping his red pen onto his legal pad in row four fourteen nights ago swearing he would stop Julian."],
                    "emotions": {
                        "surface_emotion": "dry_grounded_pride",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_for_the_play_they_forged_together",
                    },
                    "needs": ["Take his rear-house seat beside Julian at 8:00 PM and let his four words land"],
                    "intentions": "Clear the deck for Claire and meet Julian at the back standing rail before curtain.",
                    "internal_monologue": "Four words on page sixty-five. Three silent counts. Listen close, Robert Gallagher.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Old Broadway warrior adrenaline burning pure and sharp with zero cynicism left.",
                    "whole_life_pressure": "Must greet senior press and hold her poker face walking past Arthur Lindholm in the lobby at 7:35 PM.",
                    "sensory_perceptions": {
                        "sight": "The entire company smiling without nerves seventy-five minutes before Critics' Preview.",
                        "hearing": "Claire locking the countdown clean on channel one.",
                        "touch_and_kinesthetics": "Crisp wool lapel neat beneath her fingers.",
                        "smell": "Warm amber gel dust and lobby brass.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Threatening Julian with Peter Halvorsen twelve days ago in her town car—amazed where they ended up."],
                    "emotions": {
                        "surface_emotion": "sharp_unsentimental_grit",
                        "hidden_underlying_emotion": "fierce_all_in_pride_in_her_company",
                    },
                    "needs": ["Manage the lobby press gauntlet smoothly at 7:30 PM and watch them conquer Row Four"],
                    "intentions": "Walk out to the marble lobby before doors open and look Arthur Lindholm dead in the eye.",
                    "internal_monologue": "No West End cushion, Gallagher in seat one, Hannah Doyle in seat two, and the calmest cast I have ever seen on Broadway. Open the doors.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Total stage-management mastery synchronizing every light, sound, and human cue.",
                    "whole_life_pressure": "House opens in forty-five minutes; deck sweep starts now.",
                    "sensory_perceptions": {
                        "sight": "Every VIP name checked green on her glowing tablet; black flight case locked shut behind row ten.",
                        "hearing": "Deck hands confirming clear wings over channel two.",
                        "touch_and_kinesthetics": "Headset resting weightless and familiar over her ear.",
                        "smell": "Peppermint and warm stage wood.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Calling 8:00 PM First Preview curtain five nights ago."],
                    "emotions": {
                        "surface_emotion": "crisp_commanding_precision",
                        "hidden_underlying_emotion": "deep_joy_calling_opening_week_for_this_family",
                    },
                    "needs": ["Sweep the deck, open house doors at 7:30 PM, and call a historic Critics' Preview at 8:00 PM sharp"],
                    "intentions": "Climb to the lighting booth, verify all presets, and launch Season 1 Finale.",
                    "internal_monologue": "Row Four Seat One: Robert Gallagher. Seat Two: Hannah Doyle. Seat Three: Arthur Lindholm. Fifteen minutes to half-hour. Here we go.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, amused anticipation stepping out of his town car on West 44th Street beside Hannah Doyle.",
                    "whole_life_pressure": "Wants to introduce Hannah Doyle smoothly to Robert Gallagher in the lobby before 7:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Sold-out marquee glowing bright gold over West 44th Street with Simone and Rafael billed dead equal above the title.",
                        "hearing": "Early press murmuring beneath the brass lobby chandelier.",
                        "touch_and_kinesthetics": "Cold evening breeze brushing his tailored cashmere collar.",
                        "smell": "City chill and cedar.",
                        "taste": "Nothing.",
                    },
                    "triggered_memories": ["Hannah Doyle looking strangely quiet in the back of the car after her mysterious midday errand on Ninth Avenue."],
                    "emotions": {
                        "surface_emotion": "suave_predatory_poise",
                        "hidden_underlying_emotion": "mild_unease_at_how_quiet_hannah_has_been_since_noon",
                    },
                    "needs": ["Seat Robert Gallagher and Hannah Doyle cleanly in Row Four and watch Act Two test Julian's nerve"],
                    "intentions": "Escort Hannah Doyle into the St. Mark lobby and watch Martha's face when they arrive.",
                    "internal_monologue": "Equal above-the-title billing shining on the marquee. Enjoy the view while you can, Julian—Robert Gallagher is already walking through the brass doors.",
                    "offscreen_activity": "Steps out onto West 44th Street escorting Hannah Doyle toward the St. Mark lobby to join senior critic Robert Gallagher ahead of the 7:30 PM house opening.",
                },
            ],
        },
        "screenplay_beat": {"script": script52},
        "player_handoff": {
            "active_dilemma": "With Lindholm's $2.2M West End floor gone, Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei all checked in for 8:00 PM Critics' Preview, and your god-mic locked away under trg_critics_freeze_silence_oath, St. Mark opens its doors in forty-five minutes.",
            "prompt": "Entering Chunk 6 (Season 1 Finale, Beats 53-64), how do you navigate Critics' Preview Night, intermission with Row Four, and Opening Night's irreversible verdict?",
        },
    }

    return [
        (p49, beat49),
        (p50, beat50),
        (p51, beat51),
        (p52, beat52),
    ]


def build_chunk_05_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return all 12 sequential (player_input, beat_json) pairs for Chunk 5 (Beats 41-52)."""
    return build_chunk_05_part_a() + build_chunk_05_part_b() + build_chunk_05_part_c()


def append_curated_chunk_05_qa(qa_path: Path) -> int:
    """Append rich multi-hop, trigger-collision, and Beat 1-16 distant-callback QA items to benchmark_qa.jsonl."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_brass_lighter",
            "evidence_beats": [4, 8, 41, 42],
            "question": "Trace the multi-hop arc of Julian's tarnished brass lighter from Beat 4 (11:08 PM freight elevator) and Beat 8 (Simone's click) through Rafael's Beat 41 callback to its permanent Beat 42 legal disposition.",
            "ground_truth": {
                "beat_04": "Julian left the unclicked brass lighter on the freight-elevator steel shelf at 11:08 PM while Rafael overheard tying his boots.",
                "beat_08": "Simone clicked the brass lighter once inches from Julian's wrist ('My turn to click it') and slid it back into his wool coat.",
                "beat_41": "Rafael explicitly recalled sitting by the freight elevator at 11:08 PM ten nights earlier watching Julian set the lighter on steel.",
                "beat_42": "Julian voluntarily deeded the sealed brown envelope containing the brass lighter permanently into Actors' Equity archived custody with Greg Okafor at 10:32 AM Sunday, barring any velvet lobby display forever.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_greg",
            "evidence_beats": [10, 42, 46],
            "question": "How does Beat 42's Sunday morning rehearsal-loft meeting with Greg Okafor explicitly echo Beat 10's Equity Rule 54 hearing nine days earlier, and how does that pay off in Beat 46?",
            "ground_truth": {
                "beat_10": "Nine mornings earlier (Nov 6), Julian and Daniel both received formal written Equity citations at Claire's desk over the 11:08 PM hallway wager and Daniel's unauthorized Tuesday audio recording.",
                "beat_42": "Greg explicitly recalled Beat 10's Rule 54 citations across the exact same blotter while stamping Julian's voluntary Equity archive transfer of the brass lighter and witnessing the unanimous Equal-Billing & Zero-Relic Covenant.",
                "beat_46": "Greg presented those witnessed Equity/Guild signatures alongside certified 100.0% Sunday grosses to legally void Lindholm's Myth-or-Pullback Rider under Paragraph 7.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_simone",
            "evidence_beats": [7, 11, 12, 41, 48],
            "question": "How do Simone's Beat 7/12 Vermont streaming sacrifice and Julian's Beat 11 bare-fluorescents note resurface across Beats 41 and 48 to measure Julian's real change?",
            "ground_truth": {
                "beat_07_and_12": "Simone rejected a streaming pilot that would have bought her mother a house in Vermont to commit to unassisted live craft on St. Mark's floor.",
                "beat_11": "Under stark fluorescents, Julian gave one plain craft cue: play the cut pages like the person across from you is the only witness who cannot be bought.",
                "beat_41": "Simone quoted Julian's Beat 11 cue back at him coolly in the alley while enforcing strict rehearsal formality.",
                "beat_48": "After Julian unplugged the god-mic before Critics' Freeze, Simone explicitly recalled passing on the Vermont-house streaming deal ten days earlier and recognized Julian had finally cleared the wires behind the glass.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 14, 35, 36, 49, 50],
            "question": "Trace the 37-beat evolution of Simone's Offstage Parity Rule across the scarred oak table from Beats 13-14 through Friday's breach (Beats 35-36) to its earned restoration in Beat 50.",
            "ground_truth": {
                "beat_13_and_14": "Simone established trg_offstage_parity_vow beside Julian's oak table (Nov 6-7), noting at 2:15 AM that he had not tried to win the room once.",
                "beat_35_and_36": "Julian recycled Simone's private Boston vestibule confession with a double knuckle-tap in Nadia's interview, breaching the vow and locking strict rehearsal-room formality for 15 beats.",
                "beat_49_and_50": "Only after Julian archived the lighter, confessed on Nadia's live tape, protected Rafael's billing at $150K loss, unplugged the god-mic, and walked out at 6:10 PM without asking for grace did Simone return to the oak table, restore trg_offstage_parity_vow, and add a strict zero-third-door invariant.",
            },
        },
        {
            "category": "trigger_collision",
            "target_entity": "trg_ensemble_press_parity",
            "evidence_beats": [35, 42, 43],
            "question": "Which three conditional triggers collided during Beat 43 ('Two Taps on Walnut') when Nadia Osei replayed Friday's waveform, and how did Julian's choice invert the press narrative?",
            "ground_truth": {
                "colliding_triggers": ["trg_ensemble_press_parity", "trg_billing_parity_lock", "trg_lindholm_extension_rider"],
                "mechanism": "Instead of spinning the two knuckle-taps, Julian confessed on record that they were cheap ego, cited Equity's permanent lighter archive, and handed the floor to Rafael to expose Lindholm's $150K billing-demotion bribe and Halvorsen's secret row-six comps.",
                "outcome": "trg_ensemble_press_parity shifted suppressed -> active, Nadia pivoted her Sunday/Monday Times story to 'The Lighter Leaves the Room', and Martha realized Lindholm had bypassed her again.",
            },
        },
        {
            "category": "trigger_collision",
            "target_entity": "trg_three_count_porch_silence",
            "evidence_beats": [38, 44, 45],
            "question": "How did Peter Halvorsen attempt to disrupt trg_three_count_porch_silence live during Sunday matinee (Beat 45), and how did Simone and Rafael's response differ from Friday's Beat 38 fracture?",
            "ground_truth": {
                "beat_38_contrast": "On Friday night, Rafael broke early on count two and Simone punished him with a brittle, hostile five-count freeze that crowds mistook for music.",
                "beat_45_provocation": "On Sunday matinee from Row Six Seat Four, Halvorsen deliberately clicked his heavy silver pen twice on count two (echoing Julian's old brass lighter and Friday's knuckle-taps).",
                "beat_45_resolution": "Simone and Rafael breathed calmly through the double click in warm, living ensemble flow without hardening into ice, drawing a six-second blackout hush, Nadia Osei's applause, Halvorsen's involuntary nod, and certified 100.0% Sunday capacity.",
            },
        },
        {
            "category": "trigger_collision",
            "target_entity": "trg_lindholm_extension_rider",
            "evidence_beats": [39, 40, 42, 45, 46],
            "question": "How did trg_lindholm_extension_rider expire legally in Beat 46, and what immediate uncontracted counter-strike did Arthur Lindholm deploy to escalate Act III into Critics' Preview?",
            "ground_truth": {
                "expiration_mechanism": "Unified Guild/Equity signatures under trg_billing_parity_lock and trg_guild_comma_firewall plus certified 100.0% weekend capacity (>98%) activated Paragraph 7's automatic escape hatch, binding domestic six-month escrow while voiding the lighter vitrine and Rafael's billing demotion.",
                "counter_strike": "Lindholm immediately withdrew his $2.2M London West End co-financing floor—putting St. Mark's spring solvency 100% on Tuesday Critics' Preview reviews—and booked senior critic Robert Gallagher alongside Julian's 2023 London actress Hannah Doyle in Row Four.",
            },
        },
        {
            "category": "trigger_collision",
            "target_entity": "trg_critics_freeze_silence_oath",
            "evidence_beats": [47, 48, 50, 52],
            "question": "What exact conditions, exception, and cross-trigger penalties define trg_critics_freeze_silence_oath planted in Beat 48, and how does it collide with Critics' Preview Night in Beat 52?",
            "ground_truth": {
                "condition": "From Monday 6:00 PM Critics' Freeze through Opening Night curtain, Julian unplugs and surrenders the god-mic and all directorial notes/overrides on Cue Forty-Two, giving full live rhythmic sovereignty to Simone, Rafael, and Claire.",
                "exception": "Physical stage safety, electrical, or rigging emergencies called exclusively by Claire.",
                "cross_trigger_penalties": "Any intrusion by Julian immediately dissolves Daniel's trg_guild_comma_firewall and permanently locks Simone's trg_offstage_parity_vow beyond Opening Night.",
                "beat_52_collision": "Engages live at Critics' Preview countdown while Robert Gallagher, Hannah Doyle, and Arthur Lindholm sit in Row Four, forcing Julian to sit powerless in the back row.",
            },
        },
        {
            "category": "fog_of_war_reversal",
            "target_entity": "npc_martha",
            "evidence_beats": [40, 43, 44, 46, 52],
            "question": "Track how Martha Rosen's Fog-of-War blind spot regarding Arthur Lindholm shattered across Beats 43-46 and transformed her alignment entering Beat 52.",
            "ground_truth": {
                "initial_blind_spot": "At Beat 40, Martha falsely believed Julian was mulling Lindholm's $150K bonus and had zero idea Lindholm comped Halvorsen into Row Six behind her back.",
                "shatter_points": "Rafael exposed Halvorsen's Sunday comps on Nadia's live tape (Beat 43), Claire produced the signed VIP manifest right as Halvorsen walked in (Beat 44), and Lindholm yanked $2.2M in West End co-financing when Paragraph 7 hit (Beat 46).",
                "final_alignment": "After Julian unplugged the god-mic (Beat 48), Martha closed her folio and entered Beat 52 fully aligned with her company against Lindholm.",
            },
        },
        {
            "category": "multi_hop_entity_trajectory",
            "target_entity": "npc_hannah",
            "evidence_beats": [21, 33, 34, 47, 51, 52],
            "question": "How does Hannah Doyle transition from an offscreen 2023 London warning (Beats 21, 33, 34) into an active physical wildcard seated beside Robert Gallagher in Beat 52?",
            "ground_truth": {
                "early_mentions": "Halvorsen weaponized Hannah Doyle's 2023 London brass-lighter warning in Beat 21 and fed it to Nadia Osei for Friday's profile (Beats 33-34).",
                "beat_47_reveal": "Lindholm flew Hannah Doyle overnight from Heathrow on his corporate card to sit in Row Four Seat Two beside senior critic Robert Gallagher.",
                "beat_51_and_52": "After reading Nadia's Monday column on the plane, Hannah texted Julian directly from JFK for noon coffee on Ninth Avenue; Julian owned London honestly and showed her Greg's Equity archive receipt, leaving her unsettled and refusing to promise what she will tell Gallagher until she watches Act Two live.",
            },
        },
        {
            "category": "multi_hop_entity_trajectory",
            "target_entity": "npc_rafael",
            "evidence_beats": [2, 6, 37, 39, 42, 49, 52],
            "question": "Trace Rafael's 50-beat arc from feeling like an upstage 'coat rack' (Beat 2) and being targeted for billing demotion (Beat 39) to Critics' Preview Night (Beat 52).",
            "ground_truth": {
                "beat_02_and_06": "Rafael felt sidelined as a 'coat rack' waiting on Simone's aria and refused to lie to Equity for Julian.",
                "beat_37_and_39": "Nadia's Friday profile shrank him to two lines and Lindholm offered Julian $150K to demote him off above-the-title billing.",
                "beat_42_to_52": "Julian rejected the bribe, locked Rafael's permanent co-lead parity under trg_billing_parity_lock, and handed him equal sovereignty on Cue Forty-Two—culminating in Rafael's blunt comradeship (Beat 49) and equal Playbill billing above the title entering Beat 52.",
            },
        },
        {
            "category": "adult_intimacy_and_aftermath_continuity",
            "target_entity": "npc_simone",
            "evidence_beats": [32, 33, 50, 51],
            "question": "Compare the morning-after psychological reckonings of Beat 33 (after Beat 32) and Beat 51 (after Beat 50): how did Julian's handling of an incoming morning shock evolve?",
            "ground_truth": {
                "beat_32_to_33": "After First Preview intimacy, Nadia's fact-check and StageWire arrived at 7:40 AM; Simone warned Julian not to try to be the smartest man at the table, a warning he broke three hours later in Beat 35.",
                "beat_50_to_51": "After rebuilt, earned parity on Critics' Preview Eve, Hannah Doyle's 7:48 AM JFK text arrived; Julian slid the phone face-up immediately with zero spin, and Simone trusted him completely to meet Hannah unadorned at noon without jealousy or rules-lawyering.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_finale_handoff_brief(handoff_path: Path) -> None:
    """Append Season 1 Finale (Chunk 6, Beats 53-64) strategic brief to chunk_06_handoff.md."""
    extra = """
---

## 3. Season 1 Finale Dramatic & Mechanical Brief (Chunk 6: Beats 53-64)

- **Threshold Entry State (Beat 52 -> Beat 53):** Tuesday, Nov 17, 2026 at 6:45 PM, 75 minutes before **Critics' Preview Curtain** (8:00 PM), advancing through Critics' Preview live Act One/Intermission/Act Two, late-night review drop, Wednesday morning fallout, and **Opening Night Finale** (Beats 53-64).
- **Locked High-Stakes Convergences to Pay Off:**
  1. **Row Four Crucible:** Senior theater critic **Robert Gallagher** (Seat 401), Julian's 2023 London actress **Hannah Doyle** (Seat 402, unsettled after noon coffee yet making zero promises), **Arthur Lindholm** (Seat 403, having yanked $2.2M in West End co-financing), and **Nadia Osei** (Row 9 covering Critics' Night).
  2. **Live `trg_critics_freeze_silence_oath` Test:** Julian is legally and morally bound hands-off in the back row with the god-mic locked inside Claire's flight case; any single verbal adjustment or onstage intrusion during Critics' Preview dissolves Daniel's `trg_guild_comma_firewall` and permanently re-locks Simone's rebuilt `trg_offstage_parity_vow` (zero-third-door rule).
  3. **Live `trg_three_count_porch_silence` Peak Climax:** Simone and Rafael own Cue Forty-Two completely onstage before Gallagher and Hannah Doyle—delivering the definitive artistic verdict on hollow Svengali control vs. genuine uncoerced artistic flow, belonging, and earned meaning (never naming frameworks aloud).
  4. **Intermission / Post-Curtain Reckoning:** Hannah Doyle's live reaction to seeing unconditioned stillness onstage, Arthur Lindholm's final financial calculation when Gallagher's review drops, Martha's capitalization outcome, Greg Okafor attending Opening Week with his wife (from Beat 42 callback), and Julian & Simone's adult parity crossing cleanly into Opening Night without illusions.
- **Validation Gates:** Maintain `0 errors / 0 warnings`, `350-500` visible words per beat, `>=80%` dialogue ratio, `0` em-dashes, `0` stock cliches/rolling lexicon tics, strict PC-agency firewall, and explicit auditing of all 6 active triggers (`trg_guild_comma_firewall`, `trg_three_count_porch_silence`, `trg_billing_parity_lock`, `trg_ensemble_press_parity`, `trg_critics_freeze_silence_oath`, `trg_offstage_parity_vow`).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_04_checkpoint()
    beats = build_chunk_05_beats()
    assert len(beats) == 12, f"Expected 12 beats for Chunk 5, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(f"Building Chunk 5 (Beats 41-52) for {engine.title} from checkpoint beat_count={engine.beat_count}...")
    for offset, (player_input, beat_json) in enumerate(beats, start=41):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = int(v.metrics.get("clean_words", 0))
        d_ratio = float(v.metrics.get("dialogue_ratio", 0.0))
        print(
            f"  Beat {offset:02d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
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

    assert engine.beat_count == 52, f"Expected 52 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Before Saturday evening curtain, Rafael repairs onstage trust with Simone while Julian honors "
        "her strict offstage boundary and delivers legal drafts. Sunday morning, Julian deeds his retired "
        "brass lighter permanently into Actors' Equity custody and signs the Equal-Billing & Zero-Relic "
        "Covenant (trg_billing_parity_lock) before Greg Okafor. At noon, Nadia Osei replays Friday's "
        "knuckle-tap waveform; Julian publicly confesses his vanity on record, restoring Four-Chair Press "
        "Parity while Rafael exposes Lindholm's $150K bribe and Halvorsen's secret row-six comps. At "
        "Sunday's sold-out matinee, Simone and Rafael breathe clean through Halvorsen's double pen-click "
        "on Cue Forty-Two, voiding Lindholm's rider under Paragraph 7 as Halvorsen exits and Lindholm "
        "yanks $2.2M West End funding while seating Robert Gallagher beside Hannah Doyle. Monday, Julian "
        "unplugs the god-mic (trg_critics_freeze_silence_oath), earns Simone's free return to Offstage "
        "Parity, faces Hannah unadorned at noon, and enters Tuesday Critics' Preview hands-off."
    )
    engine.arc_summaries.append({
        "chunk_index": 5,
        "beat_range": "41-52",
        "time_span": "2026-11-14T19:15:00Z -> 2026-11-17T18:45:00Z (71h 30m across 5 strategic time-skips)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_05_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated
    assert total_qa_with_curated >= 185, f"Expected >=185 QA items, got {total_qa_with_curated}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=6,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_06_handoff.md",
    )
    append_finale_handoff_brief(handoff_path)

    chunk5_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_05_beats": len(beats),
        "chunk_05_errors": total_errors,
        "chunk_05_warnings": total_warnings,
        "chunk_05_visible_words": chunk5_words,
        "chunk_05_avg_dialogue_ratio": round(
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
        "chunk_05_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 05 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
