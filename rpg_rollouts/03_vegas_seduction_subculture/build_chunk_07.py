#!/usr/bin/env python3
"""Build & Validate Chunk 7 — Season 2 Act I: 'The Synthetic Voice' (Beats 65-80) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 6 Season 1 Finale checkpoint (beat_count == 64)
- Auto-rebuilds via build_chunk_06.py if beat_count != 64 for 100% deterministic reproducibility
- Advances 16 sequential Season 2 Act I beats (Beats 65-80, Jan 4 - Jan 14, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 clichés, 0 rolling tics, 0 promptonyms, 0 PERMA
- Launches Season 2 twin hooks (trg_s2_ai_voice_clone_funnel, trg_s2_bicoastal_firewall_pact) and
  plants 2 new intricate conditional triggers (trg_s2_brooklyn_firewall_fracture, trg_s2_synthetic_consent_trap)
- Introduces 3 grounded adult characters (Evan Prieto 34, Miriam Cho 41, Camila Duarte 33)
- Weaves concrete Season 1 callbacks (Kyle/Gavin Beat 13 & 63, March 16 Rio tape Beat 34,
  Carbone wager & silver ring Beats 1-3, Dennis & Maya Beat 61, Valeria & NGC-26-4092 Beats 17-19 & 58)
- Includes 1 unhurried consensual adult sensual sequence (Beat 71, 50% soft-erotic prose / 50% HBO fade-to-black)
- Appends ~140-word Chunk 07 chronicle summary to engine.arc_summaries
- Saves world_state.json & beats.jsonl (80 cumulative beats)
- Regenerates FULL_SCREENPLAY.fountain (all 80 beats, 0 em-dashes), benchmark_qa.jsonl (auto + Season 1 +
  Season 2 Act I multi-hop/distant-callback/trigger QA), and chunk_08_handoff.md (Beats 81-96)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "03_vegas_seduction_subculture"

for p in (str(REPO_ROOT), str(OUT_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
from rpg_pipeline.validators import validate_beat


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
    """Format a guaranteed-valid inline state_change JSON object for screenplay scripts."""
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


def true_dialogue_ratio(clean_script: str) -> float:
    """Measure strict dialogue ratio where blank lines terminate dialogue blocks."""
    dial_words = 0
    action_words = 0
    in_dial = False
    for raw in (clean_script or "").splitlines():
        ln = raw.strip()
        if not ln:
            in_dial = False
            continue
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,32}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
            in_dial = True
            continue
        if in_dial and ln.startswith("(") and ln.endswith(")"):
            action_words += len(ln.split())
            continue
        if in_dial:
            dial_words += len(ln.split())
        else:
            action_words += len(ln.split())
    total = dial_words + action_words
    return round(dial_words / total, 3) if total else 0.0


def build_chunk_07_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 16 sequential, HBO-grade Season 2 Act I beats (Beats 65-80)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 65: Inciting Incident — Ghost in the Speaker
    # (Mon Jan 4, 2027, 10:15 AM MST / 17:15 UTC — Scottsdale Roastery Studio)
    # =========================================================================
    p65 = (
        "Time-skip fourteen days, twenty-one hours, and twenty-five minutes to Monday, January 4, 2027 at 10:15 AM MST (17:15 UTC) inside Ray Mendoza's Scottsdale roastery studio as I wrap our first full January twelve-chair morning workshop, with Marcus stacking hand-written feedback cards and Gavin's younger brother Kyle seated near the window. "
        "The glass door bangs open hard, rattling the burlap coffee sacks, and a furious thirty-four-year-old stranger in a dusty HVAC estimator polo strides straight past Ray's espresso bar holding his phone on full speaker volume, blasting a sharp, eerily familiar voice clip reciting my exact March 2024 Rio seminar cadence while demanding why I charged his card eighteen hundred dollars. "
        "I hold up one calm palm to stop Marcus from stepping between us, keep my voice low and plain in front of all twelve chairs, and meet the man's eyes squarely: "
        "\"Turn the speaker down one notch so nobody breaks a mug, and do not leave this room until I hear the whole thing. "
        "Gentlemen, take ten minutes on the patio with Ray's coffee on my tab, and Kyle, tell your brother in Denver I will answer every question when you come back inside. "
        "You, sir: pull up a folding chair right here, tell me your name, and show me the exact invoice carrying my voice.\""
    )
    s65 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Twelve folding chairs ring the sunlit concrete floor. EVAN PRIETO, 34, bursts in holding his phone aloft as a synthetic copy of ROMAN's voice blares from the speaker.",
        "",
        "SYNTHETIC VOICE (V.O.)",
        f"Listen close, champ. Never ask what she wants on a first drink. Frame what she already owes the room, lean back two inches, and watch her chase your silence. {sc('N', 'rule_or_effect', 'trg_s2_ai_voice_clone_funnel', 75, {'activation_status': 'active -> firing', 'intensity_level': 'defrauded_mesa_subscriber_evan_prieto_confronts_roman_live_inside_scottsdale_studio'}, 'Velvet Live synthetic voice clip invades Roman honest Scottsdale workshop live', trigger_id='trg_s2_ai_voice_clone_funnel', targets=['pc_roman', 'npc_hannah', 'npc_delgado', 'npc_dennis', 'npc_evan_prieto'])}",
        "",
        "EVAN",
        f"That sound familiar, Halek? Three months at one ninety-nine plus twelve hundred bucks for your late-night VIP voice feedback, and you stand up here in a flannel shirt pretending you reformed for two seventy-five a chair? Every guy sitting in this circle ought to hear what you actually sell after midnight! {sc('W', 'person_or_agent', 'npc_evan_prieto', 50, {'location': 'scottsdale_roastery_studio', 'age': 34, 'role': 'defrauded_velvet_live_subscriber_hvac_estimator', 'emotional': 'humiliated_fury -> loud_public_accusation'}, 'Evan Prieto storms the studio accusing Roman of defrauding him through Velvet Live')}",
        "",
        "Kyle freezes beside his notebook. MARCUS steps forward, then halts at Roman's raised palm.",
        "",
        "ROMAN",
        f"Turn the speaker down one notch so nobody breaks a mug, and do not leave this room until I hear the whole thing. Gentlemen, take ten minutes on the patio with Ray's coffee on my tab, and Kyle, tell your brother in Denver I will answer every question when you come back inside. You, sir: pull up a folding chair right here, tell me your name, and show me the exact invoice carrying my voice. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_roastery_studio', 'emotional': 'serene_unperformed_presence -> steady_alert_accountability'}, 'Roman refuses to eject Evan or spin the room, clearing the chairs calmly to face the synthetic voice head-on')}",
        "",
        "RAY MENDOZA guides the twelve quiet men out to the sunlit patio.",
        "",
        "KYLE",
        "My brother Gavin said you never flinched when he asked for his four grand back in Vegas, Roman. So I'm getting an espresso, not my car keys. Just make sure you tell us straight when we walk back through that door.",
        "",
        "MARCUS",
        f"That's not our billing platform, mister, and Roman hasn't run a Strip coaching funnel since October. Sit down before you pop a vein, because I want to see who the hell billed you eighteen hundred dollars in our neighborhood. {sc('M', 'person_or_agent', 'npc_marcus', 25, {'emotional': 'quiet_settled_pride -> bristling_protective_alarm'}, 'Marcus braces for reputational fallout while backing Roman calm inspection')}",
        "",
        "EVAN",
        f"Evan Prieto. Commercial HVAC out of Mesa. And don't talk to me about billing platforms until you explain why your exact voice told me at two-fourteen in the morning to tell a nurse I actually liked that my calendar was too full for Friday dinner. Here, look at the screen yourself, Halek. {sc('W', 'object', 'obj_velvet_live_receipts', 50, {'spatial_location': 'scottsdale_roastery_studio', 'functional_or_digital_state': 'evan_prieto_phone_displaying_1797_biscayne_signal_labs_charges_and_synthetic_voice_notes'}, 'Evan shoves his Velvet Live billing screen and 2:14 AM synthetic audio logs in front of Roman')}",
    ])
    b65 = {
        "turn_metadata": {
            "beat_id": 65,
            "scene_title": "Ghost in the Speaker",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-04T17:15:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 10:15 AM MST (17:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "14 days 21 hours 25 minutes",
            "calendar_check": "Advances monotonically +14d21h25m from Sunday 2026-12-20T19:50:00Z to Monday 2027-01-04T17:15:00Z (Hannah's first Monday on Manhattan lead desk; Roman's first January Monday workshop).",
            "why_cut_here": "Launches Season 2 Act I late into live conflict: Biscayne's synthetic voice physically walks into Roman's honest 12-chair studio in the hands of a real defrauded adult subscriber.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evan Prieto wants accountability and his $1,797 back from the man whose voice ruined his date; Roman wants to stop the room from imploding and inspect the fraudulent app records honestly.",
                    "what_if_they_fail": "Roman's newly solvent 12-chair January roster fractures immediately, and Evan blasts a viral scam video linking Scottsdale directly to Biscayne's app.",
                    "why_now": "First Monday of January 2027; Biscayne's holiday ad blitz just billed Evan's card a third time and pushed him over the edge.",
                },
                "value_charge_flip": "quiet January studio solvency: + -> ambushed publicly by Roman's own cloned 2024 ghost",
                "active_opposition_and_clock": "Biscayne Holdings' automated $199/mo Velvet Live funnel actively harvesting Arizona & national subscribers; twelve students waiting ten minutes outside on the patio.",
                "someone_behaves_badly": "Evan Prieto bursts into a private workshop uninvited, blasts audio on max speaker volume, and publicly accuses Roman of fraud in front of twelve paying clients.",
            },
            "core_problem": "IS: Roman left Las Vegas manipulation behind, yet an automated clone of his 2024 voice is actively exploiting lonely adults across twenty states in his name. SHOULD: Walking clean should leave his past dead, not infinitely scalable.",
            "pressure_and_dilemma": "Twelve January students (including Gavin's brother Kyle) just heard Roman's own cadence blasting out of a furious stranger's phone; defending himself defensively looks guilty, while owning the past risks validating Evan's anger.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Moves from Dennis's Dec 6 printout into flesh-and-blood collision inside Scottsdale as Evan Prieto confronts Roman with $1,797 in Biscayne Signal Labs charges.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah starts her first full weekday on Claire's Manhattan lead desk 2,400 miles away; Roman cannot simply call her off-record with a live source.",
                },
            ],
            "who_knows_what": {
                "npc_evan_prieto": {
                    "knows": ["He paid $199/month x 3 plus $1,200 VIP upgrade to Velvet Live believing Roman Halek coached him personally", "A 2:14 AM voice memo torpedoed his dinner with a nurse he genuinely liked"],
                    "falsely_believes": ["Roman Halek secretly operates Velvet Live on the side while using a modest Scottsdale coffee workshop as PR cover"],
                    "hides": ["Deep embarrassment that after his divorce he paid eighteen hundred dollars for late-night confidence advice"],
                    "must_not_know": ["About Biscayne Holdings, Victor Delgado, Hannah Cole, or Dennis's San Jose warning"],
                    "nested_tom": ["Evan believes Roman thinks he is just another sheepish buyer who will fold if talked down calmly."],
                },
                "npc_marcus": {
                    "knows": ["Roman has run zero online subscription funnels since October", "Kyle and eleven other January students just heard Roman's unmistakable voice on speaker"],
                    "falsely_believes": ["This is probably a one-off scammer using old YouTube clips rather than a Delaware-backed subscription engine"],
                    "hides": ["Sharp dread that December's hard-won solvency could evaporate in one messy morning"],
                    "must_not_know": ["About Hannah's Manhattan tip from Claire Bennett"],
                    "nested_tom": ["Marcus believes Roman wants the room emptied immediately before anybody pulls out a phone camera."],
                },
            },
            "cause_and_effect": "Beat 61-64 Biscayne AI clone launch -> Because Velvet Live aggressively scaled across Arizona ads using Roman's cloned 2024 Rio voice, defrauded Mesa subscriber Evan Prieto tracks Roman straight to Ray Mendoza's studio -> Forces immediate forensic verification on the patio.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evan_prieto",
                    "obvious_cliche_reaction": "Act like a gullible caricature or instantly apologize the moment Roman says it is AI.",
                    "original_chosen_reaction": "Stay fiercely sharp and angry, grounding his humiliation in a concrete blown date with a real nurse and shoving his exact $1,797 billing ledger in Roman's face.",
                    "new_light_reframe": "Makes the human collateral damage of algorithmic manipulation visceral, adult, and dignified.",
                    "voice_fingerprint_check": "Plain working-Arizona directness ('Commercial HVAC out of Mesa', 'two-fourteen in the morning', 'before you pop a vein').",
                },
                {
                    "character_id": "npc_marcus",
                    "obvious_cliche_reaction": "Physically shove Evan out the door or panic dramatically.",
                    "original_chosen_reaction": "Respect Roman's raised palm, hold the boundary firmly on the billing platform, and demand to see who is skimming their neighborhood.",
                    "new_light_reframe": "Shows the earned partner trust built in Beat 60 holding under immediate fire.",
                    "voice_fingerprint_check": "No-nonsense local partner cadence ('before you pop a vein', 'our billing platform').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing his own March 2024 Rio cadence weaponized against a decent divorced man triggers an icy recognition that his past self is now running on autopilot.",
                    "whole_life_pressure": "Eleven paid January seats plus Kyle waiting outside on the patio; Hannah's first Monday on Claire's Manhattan desk starting right now.",
                    "sensory_perceptions": {
                        "sight": "Red stripe across Evan's banking app screen showing three $199 charges and a $1,200 debit; Kyle lingering one beat by the espresso bar.",
                        "hearing": "Tinny phone speaker replaying his own cadence with unnatural rhythmic polish.",
                        "touch_and_kinesthetics": "Cool aluminum folding chair rim under his palm.",
                        "smell": "Fresh dark-roast espresso and desert dust from the slammed door.",
                        "taste": "Dry morning coffee.",
                    },
                    "triggered_memories": ["Beat 34 hearing Rafael Moura's March 16 voice memo inside a Vegas diner and realizing he could never bury his own words."],
                    "emotions": {
                        "surface_emotion": "steady_alert_accountability",
                        "hidden_underlying_emotion": "cold_quiet_fury_at_delgado_turning_his_worst_self_into_an_automated_funnel",
                    },
                    "needs": ["Inspect Evan's app receipts cleanly, prove the clone live without dodging his own past, and keep Kyle's cohort steady"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evan_prieto",
                    "entity_type": "human",
                    "unconscious_effects": "Anger protects him from the sharper sting of realizing he let a voice on his phone talk him out of an honest Friday dinner.",
                    "whole_life_pressure": "Two commercial ductwork bids due at 2:00 PM in Tempe; divorced nine months ago and still carrying legal fees.",
                    "sensory_perceptions": {
                        "sight": "Modest concrete room, twelve plain chairs, and a man who looks nothing like the Vegas video ads.",
                        "hearing": "The quiet rattle of coffee cups as twelve strangers file out without defending Roman.",
                        "touch_and_kinesthetics": "Phone screen warm from replaying the voice note twice in his truck.",
                        "smell": "Roasted beans and cedar.",
                        "taste": "Bitter gas-station coffee.",
                    },
                    "triggered_memories": ["Sitting in his F-150 Friday night reading the nurse's polite text cancelling dinner after he sent the aloof line the app told him to send."],
                    "emotions": {
                        "surface_emotion": "loud_public_accusation",
                        "hidden_underlying_emotion": "bruised_adult_shame_over_buying_loneliness_armor",
                    },
                    "needs": ["Force Roman to face the invoice and stop feeling played for a fool"],
                    "intentions": "Shove the phone ledger under Roman's nose and dare him to deny his own voice.",
                    "internal_monologue": "Twelve folding chairs and a coffee roaster. Either this guy is running the slickest double life in Maricopa County or somebody stole his voice and took eighteen hundred bucks out of my checking account.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Protective instinct for the studio they refused Halvorsen's $45,000 check to keep clean.",
                    "whole_life_pressure": "Daughter's orthodontist co-pay cleared Friday; studio rent rides on keeping January's twelve chairs intact.",
                    "sensory_perceptions": {
                        "sight": "Kyle glancing back once before stepping onto the patio.",
                        "hearing": "That eerie Vegas cadence echoing off Ray's cinderblock wall.",
                        "touch_and_kinesthetics": "Stack of blank index cards gripped square in his hand.",
                        "smell": "Fresh espresso steam.",
                        "taste": "Plain black drip coffee.",
                    },
                    "triggered_memories": ["Beat 60 watching Roman hand Greg Halvorsen his $45,000 check back."],
                    "emotions": {
                        "surface_emotion": "bristling_protective_alarm",
                        "hidden_underlying_emotion": "fear_that_miami_ghosts_will_sink_their_clean_january_room",
                    },
                    "needs": ["See who billed Evan and keep the twelve men outside calm"],
                    "intentions": "Stay right beside Roman while he checks Evan's app.",
                    "internal_monologue": "Wait a second, that sounded just like Roman's old Strip clips. Who the hell is billing eighteen hundred bucks in Mesa with his voice?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "First-Monday focus trying to earn her West Twenty-Third Street desk on pure rigor.",
                    "whole_life_pressure": "Radiator banging in Crown Heights; unpacking six book crates; 12:30 PM EST editorial meeting with Claire.",
                    "sensory_perceptions": {
                        "sight": "Glass wall of Manhattan's 34th floor and a fresh desk nameplate reading Hannah Cole.",
                        "hearing": "Phones ringing across the investigative bay.",
                        "touch_and_kinesthetics": "Cool ceramic mug of bodega coffee.",
                        "smell": "Toner ink and wet wool coats.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Turning her phone face-down at the Phoenix walnut bar two weeks ago."],
                    "emotions": {
                        "surface_emotion": "crisp_new_desk_focus",
                        "hidden_underlying_emotion": "quiet_anticipation_ahead_of_claire_miami_file_opening",
                    },
                    "needs": ["Review the preliminary NY consumer-fraud complaints cleanly before Claire's afternoon docket briefing"],
                    "intentions": "Pull the Delaware corporate registry on Biscayne Signal Labs.",
                    "internal_monologue": "First Monday on West Twenty-Third Street. Let's see how deep Biscayne Holdings buried its Delaware shell before Claire calls me in.",
                    "offscreen_activity": "Pulls three independent New York Attorney General consumer complaints against Velvet Live and logs them into Claire Bennett's preliminary Manhattan docket.",
                },
            ],
        },
        "screenplay_beat": {"script": s65},
        "player_handoff": {
            "active_dilemma": "Evan Prieto just shoved $1,797 in Biscayne Signal Labs charges and 2:14 AM synthetic voice memos under your nose while twelve January students wait ten minutes on the patio.",
            "prompt": "Examine Evan's phone receipts and voice logs directly with Marcus beside you. How do you prove the voice clone live without dodging your own 2024 Rio past?",
        },
    }
    beats.append((p65, b65))

    # =========================================================================
    # BEAT 66: Progressive Complication — The $199 Cadence
    # (Mon Jan 4, 2027, 10:40 AM MST / 17:40 UTC — Scottsdale Roastery Studio)
    # =========================================================================
    p66 = (
        "Twenty-five minutes later inside the cleared studio with Marcus leaning against the roaster table, I scroll carefully through Evan Prieto's Velvet Live subscription ledger (Biscayne Signal Labs LLC, Wilmington, Delaware) and play two of the 2:14 AM voice replies beside my own plain speaking voice so Evan can hear the exact rhythmic splice and flattened breathing between sentences. "
        "I do not pretend I was always innocent; I look Evan straight in the eye, set his phone back gently on the table, and speak plainly: "
        "\"I am not going to lie to you and say I never sounded like that, Evan. "
        "Two years ago in Vegas and Rio, I sold uglier versions of that exact line for four grand a weekend, and Pacific Monthly printed my worst quote verbatim in November. "
        "Look at the billing descriptor: Biscayne Signal Labs out of Wilmington, Delaware, running stolen 2023 and 2024 seminar audio through a voice synthesizer at two in the morning while I was asleep in Phoenix. "
        "I cannot hand you eighteen hundred bucks I never touched, but if you export your raw voice cache and bank statements before they wipe your app history, I will put my own money into an attorney and drag them into daylight beside you.\""
    )
    s66 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Roman sets Evan's phone beside a notepad listing Delaware billing descriptors while MARCUS watches from the counter.",
        "",
        "ROMAN",
        f"I am not going to lie to you and say I never sounded like that, Evan. Two years ago in Vegas and Rio, I sold uglier versions of that exact line for four grand a weekend, and Pacific Monthly printed my worst quote verbatim in November. Look at the billing descriptor: Biscayne Signal Labs out of Wilmington, Delaware, running stolen 2023 and 2024 seminar audio through a voice synthesizer at two in the morning while I was asleep in Phoenix. I cannot hand you eighteen hundred bucks I never touched, but if you export your raw voice cache and bank statements before they wipe your app history, I will put my own money into an attorney and drag them into daylight beside you. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'steady_alert_accountability -> crisp_forensic_candor'}, 'Roman owns his 2024 Vegas past bluntly while exposing the Delaware synthetic billing trail to Evan')}",
        "",
        "EVAN",
        f"Hold on. Replay that second file right at the eleven-second mark. Listen to the laugh, right before 'chase your silence.' There is zero breath intake. Jesus, I was texting a machine about Diane's night-shift schedule at Banner Desert and paying twelve hundred bucks for an algorithmic pat on the back. {sc('M', 'person_or_agent', 'npc_evan_prieto', 50, {'emotional': 'loud_public_accusation -> cold_stung_clarity', 'cognitive_beliefs': 'confirms_velvet_live_is_an_unlicensed_ai_clone_operated_by_biscayne_signal_labs'}, 'Evan hears the missing breath seam himself and realizes Biscayne monetized his loneliness with synthetic audio')}",
        "",
        "MARCUS",
        "Look at the merchant line underneath, Evan. 'BSL Coaching Miami FL' routing through a Delaware shell. Same Brickell zip code that tried to torpedo our roastery deposit back in October. They didn't just steal Roman's voice, they built a subscription slot machine out of it.",
        "",
        "EVAN",
        f"Wait, you mean the guys from that magazine piece? I only saw the Instagram reel where your voice talked about reading a room without begging. Thought maybe you'd mellowed out and kept a private phone line for working guys who can't fly to Vegas. Damn it, I actually cancelled a Friday reservation at a taco spot in Gilbert because a bot told me scarcity builds leverage. {sc('M', 'person_or_agent', 'npc_evan_prieto', 25, {'social_relational': 'shifts_from_hostile_accuser_to_guarded_determined_ally'}, 'Evan admits the real human cost of the bot advice and begins aligning against Biscayne')}",
        "",
        "MARCUS",
        "If she's a nurse on night shift, Evan, scarcity just looks like a guy who doesn't give a damn. Call her back tonight like a normal human being and tell her you took bad advice off the internet.",
        "",
        "EVAN",
        f"Maybe I will, after I dispute twelve hundred bucks with Chase. Here, I'm AirDropping the raw m-four-a cache and all four PDF statements to your email right now, Halek. Do not turn this into a quiet cease-and-desist where you get a payout and three thousand guys on that Discord keep paying one ninety-nine a month. Deal? {sc('W', 'object', 'obj_velvet_live_receipts', 50, {'spatial_location': 'roman_laptop_and_evan_phone', 'functional_or_digital_state': 'raw_m4a_voice_cache_and_four_biscayne_billing_pdfs_exported_for_forensic_analysis'}, 'Evan exports raw Velvet Live audio files and Delaware billing statements directly to Roman')}",
    ])
    b66 = {
        "turn_metadata": {
            "beat_id": 66,
            "scene_title": "The $199 Cadence",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-04T17:40:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 10:40 AM MST (17:40 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from 17:15 UTC to 17:40 UTC on Monday Jan 4, 2027 inside Scottsdale Roastery Studio.",
            "why_cut_here": "Flips Evan Prieto from hostile accuser to hard-nosed cooperating witness while planting the Discord scale (3,000 subscribers) and raising Roman's ethical stake (no quiet buyout).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Evan's raw app cache and billing proofs before Biscayne wipes them; Evan wants assurance Roman won't take a quiet settlement and abandon the other subscribers.",
                    "what_if_they_fail": "Biscayne remotely purges client caches once chargebacks start, erasing courtroom proof of consumer deception.",
                    "why_now": "Evan is about to call Chase to dispute $1,200, which will trigger Biscayne's automated account termination and cache wipe.",
                },
                "value_charge_flip": "Evan's misdirected rage at Roman: hostile -> sharp alliance aimed at Biscayne Signal Labs, with an explicit anti-buyout condition",
                "active_opposition_and_clock": "Three thousand active Velvet Live Discord subscribers paying $199/mo ($600k/mo scale) under a Wilmington/Brickell shell.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Algorithmic scarcity scripts ruined a real dinner with a night-shift nurse while generating half a million a month off Roman's stolen voice. SHOULD: Accountability must reach the corporate architecture, not just refund one angry man.",
            "pressure_and_dilemma": "Roman's Phoenix studio runs on modest debt-free margin; funding Manhattan/Delaware IP litigation could drain his cushion fast, yet ignoring a 3,000-member Discord running on his voice destroys everything he rebuilt.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Raw `.m4a` cache files and `BSL Coaching Miami FL` / `Biscayne Signal Labs LLC` billing PDFs now give Roman forensic artifacts ready for Dennis's San Jose spectrogram trace.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman holds a live defrauded witness (Evan) who cannot be slipped privately to Hannah if Manhattan opens a formal docket.",
                },
            ],
            "who_knows_what": {
                "npc_evan_prieto": {
                    "knows": ["Velvet Live is an AI voice clone run by Biscayne Signal Labs in Delaware/Miami", "Roman owned his ugly 2024 past without spinning", "There are ~3,000 guys on Velvet Live's paid Discord"],
                    "falsely_believes": ["Disputing the charge with Chase and hiring one lawyer will shut the app down in a couple of weeks"],
                    "hides": ["Quiet relief that Marcus gave him a simple human nudge to call Diane back honestly"],
                    "must_not_know": ["About Hannah Cole's Manhattan investigative desk or Valeria's compliance desk"],
                    "nested_tom": ["Evan believes Roman knows he will watch closely to make sure Roman never takes a quiet payout."],
                },
                "npc_marcus": {
                    "knows": ["The Brickell Miami billing zip code matches Delgado's October smear campaign", "Evan exported raw voice cache files and statements"],
                    "falsely_believes": ["This stays an Arizona/Miami legal nuisance rather than pulling Roman to New York"],
                    "hides": ["Genuine worry about what a Miami legal war costs their small bank balance"],
                    "must_not_know": ["That Claire Bennett is opening a formal Manhattan docket today"],
                    "nested_tom": ["Marcus believes Evan respects Roman more for admitting Rio upfront than denying it."],
                },
            },
            "cause_and_effect": "Beat 65 studio confrontation -> Because Roman owns his past cleanly and exposes the Delaware billing trail, Evan exports the raw `.m4a` voice files before disputing Chase -> Gives Roman forensic audio to send straight to Dennis in San Jose.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evan_prieto",
                    "obvious_cliche_reaction": "Become an instant loyal sidekick thanking Roman profusely.",
                    "original_chosen_reaction": "Spot the missing breath seam himself at the 11-second mark, feel the sharp sting of blowing a real taco date with a night-shift nurse, and lay down a blunt no-quiet-buyout condition.",
                    "new_light_reframe": "Keeps Evan autonomous, sharp, and grounded in everyday adult life.",
                    "voice_fingerprint_check": "Practical blue-collar precision ('Banner Desert', 'taco spot in Gilbert', 'three thousand guys on that Discord').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing that 3,000 lonely men are paying $199/mo for his synthetic past self clarifies the exact line between honest small-room craft and infinite algorithmic extraction.",
                    "whole_life_pressure": "Kyle and eleven January students returning from the patio in five minutes; needing Dennis to inspect the raw audio headers immediately.",
                    "sensory_perceptions": {
                        "sight": "Four exported billing PDFs landing on his laptop screen beside raw `.m4a` files.",
                        "hearing": "The flat robotic gap right before 'chase your silence' on replay.",
                        "touch_and_kinesthetics": "Warm trackpad under his index finger.",
                        "smell": "Roasting espresso beans.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 60 refusing Greg Halvorsen's $45,000 check because scalable charisma spectacle always eats real people."],
                    "emotions": {
                        "surface_emotion": "crisp_forensic_candor",
                        "hidden_underlying_emotion": "quiet_resolve_to_dismantle_delgado_funnel_without_dirty_shortcuts",
                    },
                    "needs": ["Wrap the Monday session cleanly for Kyle's cohort, then get Dennis on speakerphone to inspect the raw `.m4a` metadata"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evan_prieto",
                    "entity_type": "human",
                    "unconscious_effects": "Shame turning into clean operational anger gives him back his footing.",
                    "whole_life_pressure": "Two Tempe ductwork bids due at 2:00 PM; deciding whether to text Diane an honest apology tonight.",
                    "sensory_perceptions": {
                        "sight": "Progress bar finishing AirDrop onto Roman's laptop.",
                        "hearing": "Marcus's dry remark about night-shift nurses.",
                        "touch_and_kinesthetics": "Truck keys digging lightly into his palm.",
                        "smell": "Dark coffee and warm paper.",
                        "taste": "Lingering bitterness.",
                    },
                    "triggered_memories": ["Looking at his phone Friday night wishing he had just shown up to the taco place."],
                    "emotions": {
                        "surface_emotion": "cold_stung_clarity",
                        "hidden_underlying_emotion": "quiet_determination_not_to_be_sold_loneliness_again",
                    },
                    "needs": ["Dispute his Chase card and hold Roman to a public legal fight"],
                    "intentions": "Lock Roman's word before walking back to his truck.",
                    "internal_monologue": "Eleven seconds in, zero breath. I paid twelve hundred bucks to let a Miami software script ruin a good Friday night. If Halek actually takes a swing at them, I'll sign whatever paper his lawyer needs.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Realizing Brickell never actually went away after October.",
                    "whole_life_pressure": "Getting the twelve men back inside for the final twenty minutes of Monday's workshop.",
                    "sensory_perceptions": {
                        "sight": "Ray gesturing from the patio glass that the cohort is ready to come back in.",
                        "hearing": "AirDrop chime pinging on Roman's laptop.",
                        "touch_and_kinesthetics": "Leaning shoulder against the maple counter.",
                        "smell": "Espresso crema.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Beat 45 reading Delgado's Brickell SMTP header off Ray's laptop."],
                    "emotions": {
                        "surface_emotion": "steady_partner_grit",
                        "hidden_underlying_emotion": "wary_calculation_of_studio_cash_reserves",
                    },
                    "needs": ["Close Monday's workshop smoothly and see what Dennis finds in the files"],
                    "intentions": "Invite Kyle and the group back in once Evan steps out.",
                    "internal_monologue": "Three thousand guys at two hundred bucks a month. Delgado built a six-hundred-grand-a-month ghost machine out of Roman's old tape.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s66},
        "player_handoff": {
            "active_dilemma": "You now hold Evan Prieto's raw `.m4a` Velvet Live voice cache and Biscayne Signal Labs billing statements, while 3,000 Discord subscribers keep paying $199/mo.",
            "prompt": "After closing the Monday workshop cleanly with Kyle and the cohort, call Dennis in San Jose from the back table and send him Evan's raw `.m4a` cache for forensic spectrogram and server tracing.",
        },
    }
    beats.append((p66, b66))

    # =========================================================================
    # BEAT 67: Progressive Complication — Forty-Four Point One Kilohertz
    # (Mon Jan 4, 2027, 12:20 PM MST / 19:20 UTC — Scottsdale Studio, Call to San Jose)
    # =========================================================================
    p67 = (
        "One hour and forty minutes later at 12:20 PM MST, after finishing the workshop cleanly with Kyle and the eleven men staying on the roster, I sit at the back roastery table with my laptop open and dial Dennis in San Jose on speakerphone right after sending him Evan's raw `.m4a` voice files and app endpoints. "
        "I hear a soldering fan humming softly behind him, know Maya is probably nearby on her lunch break, and keep it crisp: "
        "\"Dennis, I just dropped four raw audio files and the billing statements from a Mesa client who walked straight into my studio two hours ago convinced I coached him at two in the morning. "
        "Tell me what you see inside the headers and the inference endpoints, and tell me straight whether Biscayne left anything on public repos or terms of service we can verify without touching a single shady server.\""
    )
    s67 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - DAY",
        "",
        "Afternoon sun slants over Roman's open laptop. DENNIS (V.O.) answers on speakerphone over the soft click of a mechanical keyboard in San Jose.",
        "",
        "ROMAN",
        f"Dennis, I just dropped four raw audio files and the billing statements from a Mesa client who walked straight into my studio two hours ago convinced I coached him at two in the morning. Tell me what you see inside the headers and the inference endpoints, and tell me straight whether Biscayne left anything on public repos or terms of service we can verify without touching a single shady server. {sc('W', 'person_or_agent', 'pc_roman', 25, {'knowledge_gained': 'forwarded_evan_prieto_raw_m4a_cache_to_dennis_for_legal_forensic_trace'}, 'Roman routes Evan raw voice cache to Dennis for clean public-record audio and server forensics')}",
        "",
        "DENNIS (V.O.)",
        f"Already pulling the spectrogram, Roman. Funny timing, Maya walked past my monitor with her lunch and caught a forty-four-point-one kilohertz high-pass shelf in six seconds flat. She builds studio preamps, remember? She says your base training audio wasn't scraped off compressed Instagram reels. Somebody fed the model clean uncompressed board stems straight off a hotel mixing console, probably your 2023 Rio ballroom mics plus that March 2024 tape. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'razor_protective_alliance -> crisp_forensic_excitement', 'knowledge_gained': 'spectrogram_shows_uncompressed_44_1khz_hotel_soundboard_stems_trained_velvet_live'}, 'Dennis and Maya identify uncompressed 44.1 kHz hotel soundboard stems inside Velvet Live training signature')}",
        "",
        "MAYA (V.O.)",
        "Tell Roman his old microphone had a noisy three-hundred-hertz hum in the second channel, Dennis! Whoever exported those Rio stems didn't even run a basic studio notch filter before training the model. Sloppy audio engineering, and very expensive arrogance if a real lawyer ever subpoenas their training bucket.",
        "",
        "DENNIS (V.O.)",
        f"Wait, it gets sharper. The app's public CDN bucket belongs to Biscayne Signal Labs in Brickell, and their public PyTorch inference repo lists one lead audio architect who actually signed her commits with a real Miami work email: Camila Duarte. Former speech-synthesis engineer out of Boston. And check section nine of their public Terms of Service, Roman. They explicitly claim perpetual commercial synthesis rights under an archived '2023 Rio Master Promotional License.' {sc('W', 'object', 'obj_forensic_spectrogram', 50, {'spatial_location': 'dennis_san_jose_workstation_and_roman_inbox', 'functional_or_digital_state': '44_1khz_board_stem_spectrogram_linking_biscayne_signal_labs_camila_duarte_and_2023_rio_license_claim'}, 'Dennis logs forensic spectrogram, Camila Duarte public repo commit trail, and Biscayne 2023 Rio license claim')}",
        "",
        "Roman sets his pen down beside his open ledger.",
        "",
        "DENNIS (V.O.)",
        "Did you ever sign a promotional master release at the Rio back in twenty twenty-three, Roman? Because if Victor Delgado holds a piece of paper with your signature on it, a standard cease-and-desist letter is going to bounce straight off Delaware Chancery. I'm emailing you the clean spectrogram PDF and Camila Duarte's public repo log right now, zero shady servers touched, strictly open-source proof your lawyer can actually walk into court with.",
    ])
    b67 = {
        "turn_metadata": {
            "beat_id": 67,
            "scene_title": "Forty-Four Point One Kilohertz",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-04T19:20:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 12:20 PM MST (19:20 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 40 minutes",
            "calendar_check": "Advances monotonically +1h40m from 17:40 UTC to 19:20 UTC on Monday Jan 4, 2027.",
            "why_cut_here": "Weaves Season 1's Dennis & Maya audio-hardware craft directly into Season 2's forensic spine: uncovers uncompressed Rio soundboard stems, names architect Camila Duarte, and reveals Biscayne's '2023 Rio Master Promotional License' trap.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clean, lawful forensic traces from Dennis; Dennis wants to know whether Roman actually signed a 2023 Rio media waiver before Roman steps into a legal trap.",
                    "what_if_they_fail": "Filing a blind cease-and-desist against a claimed perpetual license hands Biscayne's Delaware lawyers a devastating fee-shifting counter-suit.",
                    "why_now": "Biscayne's public Terms of Service already pre-armed the '2023 Rio Master Promotional License' defense.",
                },
                "value_charge_flip": "clear-cut theft assumption: simple -> complicated by an alleged 2023 Rio license and uncompressed hotel soundboard stems",
                "active_opposition_and_clock": "Biscayne Signal Labs' Delaware legal shield citing a '2023 Rio Master Promotional License'; Hannah's Manhattan desk opening the same afternoon.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Velvet Live didn't scrape public clips—it ingested uncompressed 2023 Rio hotel board stems under a claimed Master License. SHOULD: Proving who actually pulled those Rio stems and forged or signed that waiver is the only legal path.",
            "pressure_and_dilemma": "Roman cannot ask Hannah for Manhattan reporting notes without tripping the Bi-Coastal Daylight Pact, and he cannot touch Las Vegas compliance without going cleanly through Valeria on daylight terms.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Spectrogram proof links the AI voice directly to uncompressed 2023 Rio ballroom soundboard stems, architect Camila Duarte, and a purported '2023 Rio Master Promotional License'.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Every concrete lead Dennis just found becomes radioactive editorial contraband the moment Claire formalizes Hannah's Manhattan docket.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Velvet Live trained on uncompressed 44.1 kHz hotel soundboard stems with a 300 Hz mic hum", "Lead audio architect Camila Duarte signed public PyTorch commits for Biscayne Signal Labs", "Section 9 of Velvet Live ToS cites a '2023 Rio Master Promotional License'"],
                    "falsely_believes": ["Roman can probably share this spectrogram with Hannah tonight to speed up Pacific Monthly's story"],
                    "hides": ["Quiet pride watching Maya's hardware ear crack the audio provenance in six seconds"],
                    "must_not_know": ["About Claire Bennett's strict Manhattan conflict wall locking today"],
                    "nested_tom": ["Dennis believes Roman wants to verify the 2023 Rio paperwork before hiring counsel."],
                },
                "npc_maya": {
                    "knows": ["The synthetic voice carries an unmistakable 44.1 kHz soundboard shelf and 300 Hz room hum from uncompressed seminar mics"],
                    "falsely_believes": ["Exposing unlicensed board stems should make an open-and-shut copyright case"],
                    "hides": ["Amused fondness listening to Dennis act like an audio detective over lunch"],
                    "must_not_know": ["About Victor Delgado's Delaware corporate shell or Claire Bennett"],
                    "nested_tom": ["Maya believes Dennis loves paying Roman back as a true technical peer."],
                },
            },
            "cause_and_effect": "Beat 66 Evan exports raw `.m4a` cache -> Because Dennis and Maya analyze the uncompressed 44.1 kHz board shelf and public commits, Roman discovers Camila Duarte's name and Biscayne's '2023 Rio Master Promotional License' claim -> Sets up both Roman's firewall call with Hannah and his Vegas A/V check with Valeria.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Hack illegally into Biscayne's private servers like a movie hacker.",
                    "original_chosen_reaction": "Use strictly legal public artifacts—Maya's hardware-engineer spectrogram ear, public CDN buckets, GitHub/PyTorch commit emails, and Section 9 of the Terms of Service.",
                    "new_light_reframe": "Grounds Season 2's tech forensics in real-world audio engineering and open-source intelligence.",
                    "voice_fingerprint_check": "Crisp Silicon Valley engineering voice ('forty-four-point-one kilohertz high-pass shelf', 'public PyTorch inference repo', 'section nine').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Maya's hardware ear spot the 300 Hz Rio ballroom hum reminds him how cleanly genuine craft beats synthetic polish.",
                    "whole_life_pressure": "Calling Hannah after her first Manhattan desk day without accidentally contaminating her investigative firewall; checking his own archived 2023 tax folders.",
                    "sensory_perceptions": {
                        "sight": "Spectrogram waterfall plot opening in his email showing crisp 44.1 kHz harmonics.",
                        "hearing": "Dennis's mechanical keyboard and Maya calling cheerfully from across their San Jose kitchen.",
                        "touch_and_kinesthetics": "Pen resting stationary beside a blank legal pad.",
                        "smell": "Empty espresso cups cooling on the counter.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Standing on the Rio ballroom stage in November 2023 while Tarek handled the local A/V vendor invoice."],
                    "emotions": {
                        "surface_emotion": "sharp_forensic_stillness",
                        "hidden_underlying_emotion": "unease_recognizing_delgado_built_a_delaware_paper_trap_before_launching",
                    },
                    "needs": ["Check in with Hannah cleanly on her first Manhattan evening and verify who actually signed the 2023 Rio A/V release"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine satisfaction standing shoulder to shoulder with Roman as an equal adult specialist.",
                    "whole_life_pressure": "Sprint review at 1:30 PM PST in San Jose; Maya reminding him to eat his sandwich.",
                    "sensory_perceptions": {
                        "sight": "Orange spectrogram peaks across dual ultrawide monitors.",
                        "hearing": "Maya laughing softly behind his chair.",
                        "touch_and_kinesthetics": "Cool aluminum desk edge.",
                        "smell": "Toasted sourdough and solder flux.",
                        "taste": "Iced green tea.",
                    },
                    "triggered_memories": ["Beat 61 handing Roman the three-page Biscayne printout on the redwood patio."],
                    "emotions": {
                        "surface_emotion": "crisp_forensic_excitement",
                        "hidden_underlying_emotion": "protective_loyalty_toward_roman_new_life",
                    },
                    "needs": ["Send Roman the clean PDF spectrogram report and jump into his 1:30 PM standup"],
                    "intentions": "Email the signed public-source trace and keep an eye on Biscayne's public CDN changes.",
                    "internal_monologue": "Uncompressed board stems from 2023. Whoever sold Delgado those Rio tapes wasn't a random kid with a screen recorder.",
                    "offscreen_activity": "Packages the public-source spectrogram PDF, Camila Duarte's public PyTorch commit log, and Section 9 ToS screenshot cleanly for Roman's attorney.",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Professional pride in her low-latency synthesis architecture colliding with quiet unease over Victor Delgado's vague dataset-clearance answers.",
                    "whole_life_pressure": "Packing carry-on in Brickell for next week's Manhattan AI Infrastructure Summit; reviewing her Biscayne Signal Labs equity vesting cliff.",
                    "sensory_perceptions": {
                        "sight": "Biscayne Bay glare through twentieth-floor Miami glass.",
                        "hearing": "Slack chime alerting her to a spike in Chase chargeback flags.",
                        "touch_and_kinesthetics": "Brushed steel laptop chassis warm on her desk.",
                        "smell": "Cuban cortadito and air-conditioned glass.",
                        "taste": "Sweet dark espresso.",
                    },
                    "triggered_memories": ["Signing her employment agreement in July 2026 only after Delgado's counsel emailed a scanned 'Schedule C Rio Master Release'."],
                    "emotions": {
                        "surface_emotion": "cool_engineering_precision",
                        "hidden_underlying_emotion": "rising_prudential_suspicion_about_delgado_clearance_chain",
                    },
                    "needs": ["Verify the original Schedule C metadata before boarding her flight to New York"],
                    "intentions": "Pull the raw SHA-256 dataset ingestion log from Biscayne's internal archive.",
                    "internal_monologue": "Chargebacks jumped fourteen percent in forty-eight hours, all citing 'impersonation.' Let me check the original Schedule C timestamp Delgado handed legal back in July.",
                    "offscreen_activity": "Queries Biscayne Signal Labs' internal compliance vault for the raw PDF metadata behind the '2023 Rio Master Promotional License'.",
                },
            ],
        },
        "screenplay_beat": {"script": s67},
        "player_handoff": {
            "active_dilemma": "Dennis and Maya proved Velvet Live trained on uncompressed 2023 Rio soundboard stems, named engineer Camila Duarte, and exposed Biscayne's '2023 Rio Master Promotional License' legal shield.",
            "prompt": "Call Hannah at 3:45 PM Phoenix time (5:45 PM Manhattan time) as she wraps her first Monday on West Twenty-Third Street—knowing you must honor the Bi-Coastal Daylight Pact.",
        },
    }
    beats.append((p67, b67))

    # =========================================================================
    # BEAT 68: Pinch Point — Two Time Zones and One Line
    # (Mon Jan 4, 2027, 3:45 PM MST / 5:45 PM EST / 22:45 UTC — Phone Call Phoenix <-> Manhattan)
    # =========================================================================
    p68 = (
        "Three hours and twenty-five minutes later at 3:45 PM Phoenix time (5:45 PM in Manhattan), I step outside onto Ray's quiet back alley bench so Marcus isn't overhearing and call Hannah on her personal number to ask how her very first Monday on Claire Bennett's permanent desk went. "
        "Before I mention a single word about Evan Prieto, Dennis, or Camila Duarte, I keep my voice warm and careful, respecting our December pact: "
        "\"Happy first Monday on West Twenty-Third Street, Cole. "
        "Before I tell you how my morning went in Scottsdale, tell me straight whether Claire opened the Miami file today, because if she put my name on a conflict sheet I am shutting my mouth on work right now and asking strictly whether your Crown Heights radiator survived January.\""
    )
    s68 = "\n".join([
        "EXT. SCOTTSDALE ROASTERY ALLEY - LATE AFTERNOON",
        "",
        "Desert gold hits brick behind Roman. HANNAH (V.O.) answers amid faint Manhattan subway rumble and paper shuffling.",
        "",
        "ROMAN",
        f"Happy first Monday on West Twenty-Third Street, Cole. Before I tell you how my morning went in Scottsdale, tell me straight whether Claire opened the Miami file today, because if she put my name on a conflict sheet I am shutting my mouth on work right now and asking strictly whether your Crown Heights radiator survived January. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_roastery_alley'}, 'Roman checks editorial firewall status upfront before disclosing any Scottsdale events to Hannah')}",
        "",
        "HANNAH (V.O.)",
        f"Good instinct, Halek. Stop right there. Claire formally opened Manhattan investigative docket PM-27-014 at two o'clock after three New York subscribers filed Attorney General complaints against Velvet Live. And yes, she put your name straight onto the legal conflict ledger in ink. So if anything happened in Phoenix today touching Biscayne, do not say a word about it on this line. {sc('N', 'rule_or_effect', 'trg_s2_bicoastal_firewall_pact', 75, {'activation_status': 'active -> firing', 'intensity_level': 'claire_opens_formal_docket_pm_27_014_logging_roman_on_manhattan_conflict_sheet'}, 'Claire opens formal Manhattan docket PM-27-014 activating the hard editorial firewall between Hannah and Roman', trigger_id='trg_s2_bicoastal_firewall_pact', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "CLAIRE (V.O., DISTANT)",
        "Hannah, two minutes before legal signs off on the NY AG records request. And if that is Phoenix on your personal line, keep it strictly about dinner and make sure nothing from West Twenty-Third Street crosses state lines.",
        "",
        "HANNAH (V.O.)",
        f"Heard you, Claire. Sorry, Roman, welcome to my new glass-walled office where the walls are thinner than Brooklyn plaster. Three hours ago she asked me point-blank whether I wanted to hand PM-27-014 to another reporter so my private life stayed easy, and I told her no. Because I earned this desk on my own feet, not on a pass. Which means if you have anything touching Biscayne, you hire counsel and talk to me exclusively on a recorded line with Claire's deputy copied. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'luminous_grounded_certainty -> taut_fierce_professional_guard', 'social_relational': 'enforces_strict_pm_27_014_wall_refusing_to_give_up_her_lead_desk'}, 'Hannah defends her earned Manhattan lead desk and locks the private-call boundary firmly')}",
        "",
        "A stairwell door clicks shut behind Hannah's footsteps.",
        "",
        "HANNAH (V.O.)",
        "And yes, my Crown Heights radiator sounds like an angry plumber trapped in 1938, the bodega downstairs charges nine dollars for decent orange juice, and I still haven't unpacked my winter boots from crate four. Are you still landing at JFK Friday at five-fifteen, or did whatever you are not telling me just blow up our first Brooklyn weekend? Give me the honest calendar answer, Roman, nothing else, because I have to walk back into Arthur Glick's office in ninety seconds.",
    ])
    b68 = {
        "turn_metadata": {
            "beat_id": 68,
            "scene_title": "Two Time Zones and One Line",
            "location_id": "loc_scottsdale_roastery_alley",
            "in_world_timestamp": "2027-01-04T22:45:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 | 3:45 PM MST / 5:45 PM EST (22:45 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 25 minutes",
            "calendar_check": "Advances monotonically +3h25m from 19:20 UTC to 22:45 UTC on Monday Jan 4, 2027 (3:45 PM Phoenix MST = 5:45 PM Manhattan EST).",
            "why_cut_here": "Snaps `trg_s2_bicoastal_firewall_pact` shut live in real time: Claire opens formal docket PM-27-014, Hannah refuses to surrender her earned desk, and real 3,000-mile editorial friction locks in four days before Brooklyn.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to share his morning honestly with his partner; Hannah needs him to lock his lips on Biscayne so Claire never gets a pretext to strip her first lead investigation.",
                    "what_if_they_fail": "One careless off-record fact (Evan's name or Dennis's spectrogram) forces immediate editorial recusal on Hannah's first week in New York.",
                    "why_now": "Claire just opened docket PM-27-014 at 2:00 PM EST and is literally standing ten feet from Hannah's desk.",
                },
                "value_charge_flip": "bi-coastal intimacy: warm -> clamped inside an active Manhattan investigative firewall",
                "active_opposition_and_clock": "Claire Bennett's live institutional oversight on Docket PM-27-014; four days until Roman's scheduled Friday JFK arrival.",
                "someone_behaves_badly": "Claire Bennett cuts bluntly across Hannah's personal call from the glass doorway, reminding her in front of the bay to keep Phoenix 'strictly about dinner.'",
            },
            "core_problem": "IS: Both adults are investigating the exact same Miami machine from opposite coasts, yet speaking honestly about their day now threatens Hannah's career. SHOULD: Love shouldn't require hiding half your week from the person you fly across a continent to see.",
            "pressure_and_dilemma": "Keep the Friday JFK flight and sit inside Crown Heights holding massive unspoken secrets about Biscayne, OR postpone Brooklyn and let 3,000 miles win the first round.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Three independent New York Attorney General complaints hit Manhattan simultaneously with Evan Prieto's Scottsdale ambush, proving Biscayne scaled nationwide.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Formal docket PM-27-014 activates the strict on-record witness rule; Roman holds back Evan, Dennis, and Camila completely to protect Hannah's desk.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Claire opened formal docket PM-27-014 off three NY AG consumer complaints against Velvet Live", "Roman's name is logged on the Manhattan conflict sheet", "Something clearly happened in Phoenix today that Roman kept off-line"],
                    "falsely_believes": ["Roman only knows what Dennis printed back in December, not that a defrauded client walked into his studio today"],
                    "hides": ["Real flash of loneliness wishing she could just vent about Claire's glass-walled stare without guarding every syllable"],
                    "must_not_know": ["About Evan Prieto, Dennis's 44.1 kHz spectrogram, or Camila Duarte"],
                    "nested_tom": ["Hannah believes Roman knows she refused to hand off PM-27-014 because she will not shrink her craft for convenience."],
                },
                "npc_claire": {
                    "knows": ["Three NY subscribers filed AG complaints on Velvet Live", "Hannah refused reassignment and accepted strict conflict discipline"],
                    "falsely_believes": ["Roman is still quietly teaching in Phoenix with no independent legal counter-move underway yet"],
                    "hides": ["Sharp protective rigor testing whether Hannah can run a high-heat docket with personal proximity intact"],
                    "must_not_know": ["About Evan Prieto's studio ambush or Dennis's San Jose spectrogram"],
                    "nested_tom": ["Claire believes Hannah knows one off-record leak kills both the story and her lead desk."],
                },
            },
            "cause_and_effect": "Beat 67 Roman learns of Biscayne's Rio license trap -> Because Roman checks the firewall upfront, Hannah reveals Docket PM-27-014 and enforces strict on-record separation -> Forces Roman to build his own clean legal path (Valeria + Manhattan IP counsel) completely independently of Hannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Quietly swap tips with Roman anyway behind Claire's back or offer to quit the story for romance.",
                    "original_chosen_reaction": "Refuse Claire's offer to reassign the story because she earned the desk, enforce the firewall cleanly on the first syllable, and still ask honestly whether Friday's JFK flight stands.",
                    "new_light_reframe": "Honors the Season 1 hard invariant ('Neither adult asks the other to shrink their craft') with real human sting.",
                    "voice_fingerprint_check": "Sharp Manhattan reporter clipped rhythm ('logged in ink', 'angry plumber trapped in 1938', 'honest calendar answer').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Admiring Hannah's steel in refusing reassignment collides directly with the sudden quiet weight of keeping a whole live investigation locked behind his teeth.",
                    "whole_life_pressure": "Booked Friday economy flight PHX-JFK; needing to track down the 2023 Rio soundboard invoice before retaining Manhattan counsel.",
                    "sensory_perceptions": {
                        "sight": "Late afternoon desert shadows stretching across Ray's alley brickwork.",
                        "hearing": "Claire's crisp executive bark bleeding through Hannah's handset before the stairwell door clicks shut.",
                        "touch_and_kinesthetics": "Warm phone pressed to his ear against cool January desert breeze.",
                        "smell": "Roastery exhaust and dry creosote.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 21 listening to Claire put Hannah on six-month probation in a Vegas hotel room—swearing he would never put her through that again."],
                    "emotions": {
                        "surface_emotion": "composed_protective_discipline",
                        "hidden_underlying_emotion": "sharp_realization_that_three_thousand_miles_now_has_a_glass_wall_inside_it",
                    },
                    "needs": ["Keep Friday's Brooklyn trip intact while independently verifying the 2023 Rio audio invoice through Valeria tomorrow"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "First-week adrenaline under Claire's microscope sharpening every boundary twice as hard.",
                    "whole_life_pressure": "Six unpacked book crates in Crown Heights; 6:15 PM subway rush back to Brooklyn; NY AG records request due to Arthur Glick.",
                    "sensory_perceptions": {
                        "sight": "Gray January twilight over Chelsea rooftops through the stairwell wire glass.",
                        "hearing": "Distant rattle of West 23rd Street traffic and Roman's steady silence on the line.",
                        "touch_and_kinesthetics": "Cold painted concrete railing under her elbow.",
                        "smell": "Floor wax and radiator heat.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Beat 62 telling Roman in Noe Valley she was terrified of 3,000 miles turning polite."],
                    "emotions": {
                        "surface_emotion": "taut_fierce_professional_guard",
                        "hidden_underlying_emotion": "fierce_hope_that_he_still_gets_on_that_friday_plane",
                    },
                    "needs": ["Get Claire's AG records request filed cleanly and hear Roman confirm Friday 5:15 PM at JFK"],
                    "intentions": "Return to the legal desk the second Roman confirms his flight.",
                    "internal_monologue": "He stopped before saying a single name. Thank God he actually reads the room. Now just tell me you're still landing Friday, Halek.",
                    "offscreen_activity": "Steps out of the stairwell and submits the formal NY Attorney General public-complaint records request on Biscayne Signal Labs with Arthur Glick.",
                },
            ],
        },
        "screenplay_beat": {"script": s68},
        "player_handoff": {
            "active_dilemma": "Docket PM-27-014 is live in Manhattan, cutting off all private work talk with Hannah—while Biscayne's '2023 Rio Master Promotional License' still blocks any clean legal strike.",
            "prompt": "Confirm Friday's JFK flight cleanly to Hannah without leaking a word, then call Valeria in Las Vegas Tuesday morning strictly on daylight terms to ask whether NGC-26-4092's public vendor logs mention who signed the November 2023 Rio ballroom A/V release.",
        },
    }
    beats.append((p68, b68))

    # =========================================================================
    # BEAT 69: Information Reversal — The Soundboard Invoice
    # (Tue Jan 5, 2027, 11:10 AM MST / 18:10 UTC — Scottsdale Studio, Call to Valeria in Vegas)
    # =========================================================================
    p69 = (
        "Time-skip nineteen hours and twenty-five minutes to Tuesday, January 5 at 11:10 AM MST after confirming my Friday 5:15 PM JFK flight with Hannah last night without mentioning a word of work. "
        "Sitting alone at the roastery desk with my 2023 tax binder spread open (showing zero promotional media releases ever signed by me), I dial Valeria at her senior guest-relations compliance office in Las Vegas on a clean daylight line. "
        "I keep every syllable brisk, transparent, and strictly above board: "
        "\"Morning, Valeria. No Strip favors and nothing off-book, I promise. "
        "Biscayne Signal Labs in Miami is selling a synthetic voice-clone app trained on uncompressed November 2023 Rio ballroom soundboard stems, and their terms cite a '2023 Rio Master Promotional License.' "
        "I checked my own 2023 records and I never signed one. Did anything from that November 2023 A/V vendor invoice turn up inside the public NGC-26-4092 discovery index, and if so, give me the public filing reference my Manhattan attorney can pull lawfully?\""
    )
    s69 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - DAY",
        "",
        "Open 2023 tax folders cover the table. VALERIA (V.O.) answers with dry, poised Las Vegas precision.",
        "",
        "ROMAN",
        f"Morning, Valeria. No Strip favors and nothing off-book, I promise. Biscayne Signal Labs in Miami is selling a synthetic voice-clone app trained on uncompressed November 2023 Rio ballroom soundboard stems, and their terms cite a '2023 Rio Master Promotional License.' I checked my own 2023 records and I never signed one. Did anything from that November 2023 A/V vendor invoice turn up inside the public NGC-26-4092 discovery index, and if so, give me the public filing reference my Manhattan attorney can pull lawfully? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_roastery_studio', 'knowledge_gained': 'verified_own_2023_tax_records_contain_zero_signed_rio_media_waiver'}, 'Roman approaches Valeria strictly via public compliance channels preserving Season 1 daylight terms')}",
        "",
        "VALERIA (V.O.)",
        f"Look at you, Roman Halek, actually asking for a public exhibit index instead of a back-door photocopy. Promotion agrees with me, and daylight apparently agrees with you. Hold on two seconds while I pull the unsealed exhibit register from Nadia Osei's final NGC-26-4092 vendor packet. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'location': 'vegas_gaming_control_annex', 'emotional': 'poised_unsentimental_respect -> amused_clinical_focus', 'knowledge_gained': 'learns_biscayne_built_ai_voice_clone_from_2023_rio_soundboard_stems'}, 'Valeria respects Roman clean public-record request and pulls the unsealed NGC-26-4092 exhibit list')}",
        "",
        "Brisk keystrokes tap over the line.",
        "",
        "VALERIA (V.O.)",
        f"Here it is, public record, third-party vendor addendum Exhibit Four-C. When Nadia audited Dante Morales's old Apex Hospitality sub-vendors, a November 2023 Rio audio contractor invoice popped up for a four-channel board split billed to a Brickell marketing shell. Attached to the payment receipt was a scanned 'Schedule C Audio Waiver.' And listen to the timestamp on the digital DocuSign header, Roman: November nineteenth, twenty twenty-three, three-fourteen a.m. Pacific. {sc('W', 'object', 'obj_rio_av_exhibit_4c', 50, {'spatial_location': 'nevada_gaming_control_public_exhibit_register', 'functional_or_digital_state': 'public_exhibit_4c_lists_nov_19_2023_314am_docusign_schedule_c_audio_waiver_on_rio_av_invoice'}, 'Valeria identifies public Exhibit 4-C showing a suspicious 3:14 AM DocuSign timestamp on the Rio waiver')}",
        "",
        "Roman flips open his 2023 flight log beside the binder.",
        "",
        "VALERIA (V.O.)",
        f"I am not emailing you a single page from my terminal, Roman, because I like my corner office and my clean badge. Tell your New York lawyer to submit a certified public-records pull on Nevada Gaming Control Docket NGC-26-4092, Exhibit Four-C, Contractor Addendum. Oh, and one last thing: the IP routing block on that three-fourteen a.m. signature wasn't even inside Nevada. Whoever signed your name was sitting on East Coast time, or routing through a Delaware registered agent. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'social_relational': 'delivers_clean_lawful_lead_without_compromising_compliance_badge'}, 'Valeria hands Roman the exact lawful exhibit number and 3:14 AM East Coast routing anomaly')}",
        "",
        "VALERIA (V.O.)",
        "Have fun in New York, Roman. And if you see Hannah Cole on the right side of whatever wall Claire built, tell her my compliance office sends regards.",
    ])
    b69 = {
        "turn_metadata": {
            "beat_id": 69,
            "scene_title": "The Soundboard Invoice",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-05T18:10:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 | 11:10 AM MST (18:10 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 25 minutes",
            "calendar_check": "Advances monotonically +19h25m from Monday 2027-01-04T22:45:00Z to Tuesday 2027-01-05T18:10:00Z.",
            "why_cut_here": "Delivers a crisp Season 1 callback to Valeria & `NGC-26-4092` while arming Roman with an explosive, completely lawful public-record lead: Exhibit 4-C's 3:14 AM DocuSign timestamp routed outside Nevada.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a lawful public filing index from Valeria's Vegas compliance archive; Valeria wants to preserve her hard-earned clean badge while helping expose who exploited Dante's old vendor trail.",
                    "what_if_they_fail": "Touching any leaked internal Mirage/Gaming file would invalidate the evidence in New York court and wreck Valeria's promotion.",
                    "why_now": "Roman flies to New York Friday and needs an exact public-record index number to hand Manhattan IP counsel Monday morning.",
                },
                "value_charge_flip": "Biscayne's Schedule C waiver shield: seemingly airtight -> cracked wide open by a 3:14 AM non-Nevada DocuSign anomaly inside public Exhibit 4-C",
                "active_opposition_and_clock": "Certified Nevada public-record retrieval takes 4-6 business days via counsel; Roman's scheduled Brooklyn arrival sits 3 days away.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Someone forged or proxy-signed a 'Schedule C Audio Waiver' at 3:14 AM Pacific from an East Coast/Delaware IP to legitimize stealing Roman's 2023 Rio audio. SHOULD: Lawful public discovery can prove the forgery without reverting to Vegas back-channels.",
            "pressure_and_dilemma": "Roman now holds a massive clue tying Dante's old Nevada vendor audit directly to Biscayne's Delaware shell—and must carry it straight into Hannah's Brooklyn apartment Friday without breathing a syllable across her firewall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Public Exhibit 4-C inside `NGC-26-4092` exposes a 3:14 AM non-Nevada DocuSign anomaly behind Biscayne's '2023 Rio Master Promotional License'.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Valeria's parting crack about 'whatever wall Claire built' underscores how closely Roman must guard this discovery from Hannah during Friday's Brooklyn trip.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Biscayne built an AI voice-clone app from 2023 Rio soundboard stems", "Public Exhibit 4-C inside NGC-26-4092 lists a Nov 19, 2023 3:14 AM Schedule C DocuSign waiver from an out-of-state IP"],
                    "falsely_believes": ["Victor Delgado himself probably typed the 3:14 AM signature from Miami"],
                    "hides": ["Genuine sharp enjoyment watching Roman operate cleanly in broad daylight"],
                    "must_not_know": ["About Evan Prieto, Camila Duarte, or Bradford Keene's Delaware agent link"],
                    "nested_tom": ["Valeria believes Roman respects her promoted badge enough never to ask for an off-book leak again."],
                },
            },
            "cause_and_effect": "Beat 68 firewall locks -> Because Roman pursues lawful public records independently, Valeria points him to public NGC-26-4092 Exhibit 4-C and its 3:14 AM non-Nevada DocuSign stamp -> Arms Roman for Manhattan counsel while intensifying what he must keep silent in Brooklyn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Illegally email confidential compliance PDFs to Roman as an old flame favor.",
                    "original_chosen_reaction": "Refuse flatly to email a single file from her terminal to protect her promoted badge, giving Roman solely the lawful public exhibit index number and dry wit.",
                    "new_light_reframe": "Honors Season 1's permanent character growth—Valeria's integrity is as real as Roman's.",
                    "voice_fingerprint_check": "Crisp Vegas compliance irony ('back-door photocopy', 'I like my corner office and my clean badge', 'right side of whatever wall Claire built').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet satisfaction hearing Valeria trust his word completely without old Strip games—paired with sharp focus realizing he was on a midnight red-eye or asleep when that 3:14 AM waiver signed.",
                    "whole_life_pressure": "Retaining a New York right-of-publicity attorney for Monday morning; confirming Marcus covers Friday-Tuesday studio admin while he flies to Brooklyn.",
                    "sensory_perceptions": {
                        "sight": "His own November 2023 American Airlines boarding stub tucked inside his tax folder showing a 1:05 AM Vegas-to-Phoenix redeye / hotel checkout.",
                        "hearing": "Valeria's crisp keystrokes echoing from Las Vegas.",
                        "touch_and_kinesthetics": "Paper folder crease warm under his thumb.",
                        "smell": "Old ledger paper and fresh coffee.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 58 shaking Valeria's hand outside the Gaming Control annex in November."],
                    "emotions": {
                        "surface_emotion": "cool_forensic_focus",
                        "hidden_underlying_emotion": "quiet_gratitude_for_clean_allies_and_rising_resolve_for_new_york",
                    },
                    "needs": ["Book a Monday 10:00 AM consultation with a sharp Manhattan consumer/IP litigator and fly east Friday cleanly for Hannah"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Dry professional pleasure realizing her clean promotion lets her help justice strictly by the book.",
                    "whole_life_pressure": "2:00 PM compliance audit review with Mirage executives.",
                    "sensory_perceptions": {
                        "sight": "Bright Las Vegas noon sun through her senior compliance office blinds.",
                        "hearing": "Soft click of her handset returning to the cradle.",
                        "touch_and_kinesthetics": "Laminated senior compliance badge resting lightly on her blazer.",
                        "smell": "Clean cedar and paper files.",
                        "taste": "Sparkling mineral water.",
                    },
                    "triggered_memories": ["Beat 24 watching Dante Morales implode on the Mirage terrace."],
                    "emotions": {
                        "surface_emotion": "amused_clinical_focus",
                        "hidden_underlying_emotion": "unsentimental_pride_in_how_far_both_of_them_moved_beyond_strip_deals",
                    },
                    "needs": ["Log the standard public-index inquiry cleanly and step into her 2:00 PM audit"],
                    "intentions": "Keep her ledger spotless.",
                    "internal_monologue": "Three-fourteen a.m. from an East Coast IP. Delgado really thought nobody would ever cross-check an old Nevada Gaming vendor addendum.",
                    "offscreen_activity": "Logs Roman's standard public-index inquiry per compliance protocol and heads into her 2:00 PM Mirage vendor audit.",
                },
            ],
        },
        "screenplay_beat": {"script": s69},
        "player_handoff": {
            "active_dilemma": "Valeria gave you the lawful public key to cracking Biscayne's Schedule C waiver (`NGC-26-4092`, Exhibit 4-C, 3:14 AM non-Nevada DocuSign)—and you booked Manhattan attorney Miriam Cho for Monday morning—yet Friday evening you walk into Hannah's Crown Heights walk-up carrying all of it behind a strict firewall.",
            "prompt": "Time-skip three days to Friday, January 8 at 6:30 PM EST inside Hannah's Crown Heights Brooklyn apartment after a delayed winter flight from Phoenix, carrying Sichuan takeout and your canvas duffel.",
        },
    }
    beats.append((p69, b69))

    # =========================================================================
    # BEAT 70: Progressive Complication — Radiator Steam and Crown Heights
    # (Fri Jan 8, 2027, 6:30 PM EST / 23:30 UTC — Crown Heights Brooklyn Walk-Up)
    # =========================================================================
    p70 = (
        "Time-skip three days, five hours, and twenty minutes to Friday, January 8 at 6:30 PM EST (23:30 UTC) inside Hannah's third-floor Crown Heights walk-up in Brooklyn after my PHX-JFK flight sat ninety minutes on the de-icing pad and freezing rain soaked my wool coat shoulders on Franklin Avenue. "
        "Cardboard book boxes line the painted brick wall beside a clanking cast-iron radiator, and Hannah opens the door in a dark knit sweater with tired shadows under her eyes from a sixty-hour first week under Claire's microscope. "
        "I set the steaming brown bag of Sichuan takeout on her scarred butcher-block table, shake sleet off my collar, and try to keep the schedule transparent before we unpack dinner: "
        "\"Sorry I'm ninety minutes late, JFK de-icing had us parked behind three cargo jets. "
        "Before we open the dumplings, quick calendar housekeeping so there are zero surprises Monday morning: I have a ten a.m. appointment down near Chambers Street with a consumer-protection lawyer named Miriam Cho, and that is every single word I am saying about my Monday schedule until we're across a formal table. "
        "Now let me hang up this wet coat and actually look at you.\""
    )
    s70 = "\n".join([
        "INT. CROWN HEIGHTS WALK-UP APARTMENT - EVENING",
        "",
        "Sleet taps the fire-escape glass. A cast-iron radiator clanks beside stacked book crates as Roman sets steaming takeout on the butcher-block table.",
        "",
        "ROMAN",
        f"Sorry I'm ninety minutes late, JFK de-icing had us parked behind three cargo jets. Before we open the dumplings, quick calendar housekeeping so there are zero surprises Monday morning: I have a ten a.m. appointment down near Chambers Street with a consumer-protection lawyer named Miriam Cho, and that is every single word I am saying about my Monday schedule until we're across a formal table. Now let me hang up this wet coat and actually look at you. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'crown_heights_brooklyn_apartment', 'clothing_appearance': 'sleet_damp_charcoal_wool_coat_canvas_duffel'}, 'Roman arrives in Brooklyn for their scheduled bi-monthly week and discloses his Monday counsel calendar')}",
        "",
        "HANNAH",
        f"Wait. Miriam Cho? Former New York AG Internet Bureau deputy Miriam Cho? Roman, you literally cannot stand inside my kitchen holding spicy wontons and drop the name of the sharpest consumer-fraud litigator on Broadway while calling it 'calendar housekeeping.' Do you have any idea how fast Claire would pull me off PM-27-014 if she heard you briefed me on your counsel before Monday? {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'crown_heights_brooklyn_apartment', 'emotional': 'exhausted_bi_coastal_tension -> bristling_defensive_snap'}, 'Exhausted from sixty-hour Manhattan pressure, Hannah snaps sharply at Roman naming Miriam Cho inside her apartment')}",
        "",
        "Hannah sets two ceramic bowls down harder than intended, stopping with her fingers flat on the butcher block.",
        "",
        "HANNAH",
        "Damn it. Sorry. Listen to me snapping at you before you even got your scarf off. Sixty hours of Claire watching every footnote I write plus ninety minutes staring out that window wondering if your plane diverted to Newark, and the second you say a lawyer's name my brain goes straight into defense mode.",
        "",
        "She rubs her wrist once, looking squarely across the steam rising from the takeout cartons.",
        "",
        "HANNAH",
        f"This is the ugly part we didn't get to practice over lemon seltzer in Phoenix, isn't it? You flew two thousand four hundred miles through freezing rain with a live case locked inside your duffel bag, I spent five days chasing Delaware shells I can't mention to you, and the moment we share a kitchen table it feels like somebody hid a microphone inside the radiator. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'bristling_defensive_snap -> raw_weary_candor'}, 'Hannah names the real cost of living inside an active editorial firewall across 3,000 miles')}",
        "",
        "HANNAH",
        f"Tell me straight, Roman: are we going to spend our whole first weekend in Brooklyn tiptoeing around each other like two polite witnesses, or are we locking both phones in the hallway drawer right now and actually eating dinner before these dumplings turn to glue? {sc('N', 'rule_or_effect', 'trg_s2_bicoastal_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'brooklyn_firewall_strain_surfaces_sharply_over_miriam_cho_calendar_mention'}, 'Real bi-coastal career fatigue tests The Bi-Coastal Daylight Pact inside Crown Heights', trigger_id='trg_s2_bicoastal_firewall_pact', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
    ])
    b70 = {
        "turn_metadata": {
            "beat_id": 70,
            "scene_title": "Radiator Steam and Crown Heights",
            "location_id": "loc_crown_heights_apartment",
            "in_world_timestamp": "2027-01-08T23:30:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 | 6:30 PM EST (23:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "3 days 5 hours 20 minutes",
            "calendar_check": "Advances monotonically +3d5h20m from Tuesday 2027-01-05T18:10:00Z to Friday 2027-01-08T23:30:00Z (6:30 PM EST in Brooklyn).",
            "why_cut_here": "Delivers raw, character-grounded bi-coastal friction—Hannah snaps out of genuine 60-hour Manhattan exhaustion and firewall anxiety, then catches herself and demands real honesty over the butcher-block table.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants genuine breathing room without feeling ambushed by legal names in her own kitchen; Roman wants full transparency without stepping on her Manhattan desk.",
                    "what_if_they_fail": "Polite guardedness freezes their first bi-monthly Brooklyn weekend before they even unpack dinner.",
                    "why_now": "Ninety-minute JFK delay after Hannah's grueling 60-hour opening week under Claire Bennett.",
                },
                "value_charge_flip": "anticipated Brooklyn reunion: eager -> jarred sharply by real firewall friction before pivoting toward stripped candor",
                "active_opposition_and_clock": "Monday 10:00 AM Miriam Cho consultation; Claire Bennett's watchful Manhattan docket hovering invisibly over the apartment.",
                "someone_behaves_badly": "Hannah snaps brusquely at Roman before he even gets his sleet-soaked coat off, slamming two ceramic bowls onto the butcher block when he mentions Miriam Cho.",
            },
            "core_problem": "IS: Three thousand miles and a real investigative firewall make even ordinary scheduling feel loaded with institutional risk. SHOULD: If they lock the phones out of the room and speak plainly, they can still claim tonight without pretending Monday isn't real.",
            "pressure_and_dilemma": "Hide inside polite careful distance to avoid tripping Claire's rules, OR lock the phones in the hallway drawer and meet each other completely unguarded before Monday's legal collision.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Miriam Cho's name instantly signals to Hannah how serious Roman's independent counter-strike has become.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Both adults feel the genuine interpersonal cost of enforcing the firewall inside a small Brooklyn kitchen—zero fairytale erasure.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman retained former NY AG deputy Miriam Cho for Monday 10:00 AM", "He kept every single substantive fact off-limits cleanly", "Her own 60-hour week left her raw and hyper-vigilant"],
                    "falsely_believes": ["She can keep Saturday and Sunday completely free of Claire's work emails"],
                    "hides": ["Fierce relief seeing him standing in her actual Brooklyn kitchen soaking wet with dumplings"],
                    "must_not_know": ["About Evan Prieto, Dennis's spectrogram, Camila Duarte, or Valeria's Exhibit 4-C"],
                    "nested_tom": ["Hannah believes Roman knows her snap came from sixty hours of Claire's scrutiny rather than doubting him."],
                },
            },
            "cause_and_effect": "Beat 69 Valeria's public lead -> Because Roman retains Miriam Cho and flies east cleanly for Brooklyn, the mere mention of Cho's name sparks real firewall friction in Hannah's kitchen -> Forces both to lock their phones away and reclaim tonight honestly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Melt instantly into a movie-montage hug with zero stress from her 60-hour week or the active conflict wall.",
                    "original_chosen_reaction": "Snap sharply at hearing Miriam Cho's name over takeout, slam two bowls down, immediately recognize her own edge, and challenge Roman to lock both phones in the hallway drawer.",
                    "new_light_reframe": "Makes their bi-coastal love feel genuinely lived-in, adult, and hard-won.",
                    "voice_fingerprint_check": "Pure Brooklyn/Manhattan investigative edge ('spicy wontons', 'microphone inside the radiator', 'turn to glue').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing Hannah's snap as real exhaustion rather than rejection keeps him completely grounded—zero old Vegas ego reflex.",
                    "whole_life_pressure": "Jet-lagged and cold from ninety minutes on the JFK tarmac; Monday 10:00 AM Miriam Cho consultation sitting inside his duffel folder.",
                    "sensory_perceptions": {
                        "sight": "Unpacked cardboard book boxes, sleet streaking the fire escape, and tired dark shadows beneath Hannah's sharp eyes.",
                        "hearing": "Cast-iron radiator clanking rhythmically and ceramic bowls tapping wood.",
                        "touch_and_kinesthetics": "Cold wet wool heavy on his shoulders contrasting with the warm apartment air.",
                        "smell": "Sichuan chili oil, ginger, and hot radiator paint.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": ["Beat 62 standing in Noe Valley hearing Hannah admit she feared 3,000 miles turning polite."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_warmth",
                        "hidden_underlying_emotion": "deep_affection_seeing_her_refuse_polite_pretense_even_when_exhausted",
                    },
                    "needs": ["Drop both phones into the hallway drawer, eat dinner unhurriedly, and meet Hannah completely present tonight"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sixty hours of proving herself to Claire Bennett left her nervous system primed to guard every boundary before thinking.",
                    "whole_life_pressure": "Rent check cleared on Crown Heights sublease; winter boots still buried in crate four; Claire's Biscayne docket waiting Monday.",
                    "sensory_perceptions": {
                        "sight": "Sleet melting along Roman's charcoal coat shoulders and the familiar steady calm in his posture.",
                        "hearing": "The hiss of steam from the radiator valve.",
                        "touch_and_kinesthetics": "Warm butcher block under her palms.",
                        "smell": "Chili oil, scallions, and cold rain on wool.",
                        "taste": "Dry throat from talking on calls all afternoon.",
                    },
                    "triggered_memories": ["Looking down at the clock at 5:45 PM thinking JFK weather was going to steal Friday night."],
                    "emotions": {
                        "surface_emotion": "raw_weary_candor",
                        "hidden_underlying_emotion": "intense_relief_and_longing_to_drop_every_professional_shield_for_one_night",
                    },
                    "needs": ["Put both phones completely out of reach and be held without performing for Manhattan"],
                    "intentions": "Wait for Roman to toss his phone in the drawer beside hers and open the takeout.",
                    "internal_monologue": "I snapped at him over dumplings before he even got his coat off. God, I missed him. Lock the damn phones in the hall and breathe, Cole.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s70},
        "player_handoff": {
            "active_dilemma": "Hannah just caught her own sixty-hour Manhattan snap, named the real strain of the firewall, and challenged you to lock both phones in the hallway drawer so you can stop acting like polite witnesses.",
            "prompt": "Step into Beat 71 later that evening after dinner (9:15 PM EST) with both phones locked in the hallway drawer, the sleet tapping the Crown Heights glass, and zero Vegas costumes left between you.",
        },
    }
    beats.append((p70, b70))

    # =========================================================================
    # BEAT 71: Contrast Breath — No Glass Wall in Brooklyn
    # (Fri Jan 8, 2027, 9:15 PM EST / Sat 02:15 UTC — Crown Heights Bedroom)
    # (Consensual Adult Intimacy: 50% Soft-Erotic Literary Prose / 50% Crisp HBO Fade-to-Black)
    # =========================================================================
    p71 = (
        "Two hours and forty-five minutes later at 9:15 PM EST (Saturday 02:15 UTC), both phones sit silent inside the closed hallway drawer and the takeout boxes are cleared from the kitchen. "
        "Inside Hannah's narrow Crown Heights bedroom, low amber light from a paper bedside lamp warms her brick wall while sleet ticks softly against the glass and steam hisses gently through the radiator. "
        "I sit beside her on the edge of the linen duvet, brushing a loose strand of dark hair gently behind her ear while my thumb traces the warm curve along her jawline and neck, speaking low and unhurried: "
        "\"No Carbone prime rib, no hammered silver key fob, no Manhattan glass wall, and zero phones within twenty feet of this bed. "
        "You fought for that desk all week, Hannah, and you don't have to hold your shoulders up an inch higher for me tonight. "
        "Just let me stay right here with you, slow and quiet, and don't think about Monday until Monday gets here.\""
    )
    s71 = "\n".join([
        "INT. CROWN HEIGHTS BEDROOM - NIGHT",
        "",
        "Amber lamplight warms brick as Roman's thumb traces HANNAH's jaw and throat.",
        "",
        "ROMAN",
        f"No Carbone prime rib, no hammered silver key fob, no Manhattan glass wall, and zero phones within twenty feet of this bed. You fought for that desk all week, Hannah, and you don't have to hold your shoulders up an inch higher for me tonight. Just let me stay right here with you, slow and quiet, and don't think about Monday until Monday gets here. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'crown_heights_brooklyn_bedroom', 'emotional': 'steady_unflinching_warmth -> unhurried_sensual_presence'}, 'Roman drops all bicoastal tension into warm unperformed closeness with Hannah')}",
        "",
        "Hannah slips her fingers inside his open collar against his warm collarbone.",
        "",
        "HANNAH",
        f"Look at you remembering every single detail from October while my radiator clanks like an old ferry boat. Come closer, Roman. Stop talking like a careful witness and actually kiss me, because I spent five whole days watching lawyers stare across glass tables and all I wanted was your palms warm right here on my waist and your mouth slow along my neck. Do you have any idea how quiet my head gets the second your hands stop holding back? {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'crown_heights_brooklyn_bedroom', 'emotional': 'raw_weary_candor -> warm_unhurried_desire', 'social_relational': 'initiates_unperformed_sensual_closeness_free_of_firewall_strain'}, 'Hannah sheds her sixty-hour Manhattan armor and draws Roman close with complete mutual agency')}",
        "",
        "He kisses her slowly down her jawline to her collarbone as her knit sweater slips off one shoulder.",
        "",
        "HANNAH",
        "Right there. Stay slow like that. God, it's strange how quiet an entire borough gets the second your breath warms my throat like we actually have all night. Pull me closer against the pillows, Roman, don't stop when the sleet hits the window, just keep your hands steady on my ribs and let me feel you without counting hours or worrying about flight schedules. Every single wall in this city can wait outside until morning.",
        "",
        "Her palms caress his warm back as his mouth returns unhurried to her lips.",
        "",
        "HANNAH",
        f"Monday belongs to Claire and Chambers Street and whatever Delaware shell thinks it owns your voice. Tonight is ours, Roman. Zero stage lights, zero notebooks, zero scorecards, just warm skin and steam heat and nobody watching from across the street. Reach over and click the paper lamp dark, then stay right here against me until winter morning hits the brick. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'warm_unhurried_desire -> deeply_anchored_sensual_trust'}, 'Hannah claims the unperformed Brooklyn night cleanly before the bedside lamp clicks dark')}",
        "",
        "He clicks the lamp dark beside her warm cheek.",
        "",
        "FADE TO BLACK.",
    ])
    b71 = {
        "turn_metadata": {
            "beat_id": 71,
            "scene_title": "No Glass Wall in Brooklyn",
            "location_id": "loc_crown_heights_bedroom",
            "in_world_timestamp": "2027-01-09T02:15:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 | 9:15 PM EST (2027-01-09 02:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Friday 2027-01-08T23:30:00Z to Saturday 2027-01-09T02:15:00Z (9:15 PM EST in Brooklyn).",
            "why_cut_here": "Delivers Season 2's earned, unhurried consensual adult sensual sequence (50% soft-erotic sensory prose, 50% crisp HBO fade-to-black) right before Saturday morning's legal shock locks the hard editorial split.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both adults want one completely unperformed, phone-free night in Brooklyn before Manhattan's investigative collision hits Monday.",
                    "what_if_they_fail": "Letting Claire's docket colonize their bedroom proves 3,000 miles already hollowed out their partnership.",
                    "why_now": "Both phones sit locked in the hallway drawer—their final undisturbed stretch before Saturday morning's Delaware legal notice hits.",
                },
                "value_charge_flip": "bi-coastal firewall exhaustion: tense & raw -> deeply anchored, unhurried adult intimacy before cutting to black",
                "active_opposition_and_clock": "Monday 10:00 AM Miriam Cho consultation and Docket PM-27-014 waiting just outside the bedroom door.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Real partnership across 3,000 miles cannot live purely on ethics memos and delayed flights; it needs unhurried physical presence. SHOULD: Claim tonight cleanly with zero Vegas tricks so both know what they are fighting to protect.",
            "pressure_and_dilemma": "Savor this unguarded stillness fully knowing that the moment they open the hallway drawer tomorrow morning, Manhattan and Miami collide head-on.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Locked physically inside the hallway drawer with both phones while Biscayne's Delaware counsel prepares a Saturday legal notice off-screen.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero work talk crosses the room—honoring both the firewall and the genuine personal bond it was designed to protect.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman flew through sleet to keep their scheduled week and dropped every Vegas performance permanently", "Both phones sit locked in the hallway drawer"],
                    "falsely_believes": ["Saturday morning will stay slow and quiet over moka-pot coffee before Monday work resumes"],
                    "hides": ["Quiet awe at how completely safe and desired she feels when neither of them is managing an angle"],
                    "must_not_know": ["That Biscayne's Delaware counsel is drafting a preemptive legal notice to Pacific Monthly citing Roman's 'Schedule C' right now"],
                    "nested_tom": ["Hannah believes Roman knows she asked him to click off the lamp because she wants pure presence, not evasion."],
                },
            },
            "cause_and_effect": "Beat 70 kitchen friction cleared -> Because both adults lock their phones away and meet completely unguarded in Crown Heights, their bond deepens visibly -> Raises the emotional cost brutally when Saturday morning's legal notice snaps the firewall shut.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver melodramatic romance tropes or vague stock body clichés.",
                    "original_chosen_reaction": "Stay distinctly Hannah—teasing about her radiator sounding like an old ferry boat, asking bluntly for his hands on her waist, and contrasting Chambers Street with quiet skin and steam heat before clicking the lamp dark.",
                    "new_light_reframe": "Balances genuine literary sensuality with HBO restraint and unmistakable character voice.",
                    "voice_fingerprint_check": "Pure Hannah Cole warmth ('old ferry boat', 'careful witness', 'Chambers Street', 'skin and steam heat').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feeling Hannah relax completely against his palm confirms how little any Strip suite ever came close to an ordinary Crown Heights walk-up.",
                    "whole_life_pressure": "Monday 10:00 AM Miriam Cho meeting; return flight to Phoenix next Thursday.",
                    "sensory_perceptions": {
                        "sight": "Amber glow softening painted brick and the curve of Hannah's shoulder against dark linen.",
                        "hearing": "Soft sleet against glass, radiator hiss, and her hushed voice close to his ear.",
                        "touch_and_kinesthetics": "Warmth of her lips, throat, and collarbone beneath his mouth and steady weight of her fingers along his neck.",
                        "smell": "Warm knit wool, clean soap, and winter rain outside.",
                        "taste": "Soft lingering warmth of her mouth.",
                    },
                    "triggered_memories": ["Beat 3 setting the oversized silver ring down on a Vegas napkin, amazed that empty hands brought him all the way to Brooklyn."],
                    "emotions": {
                        "surface_emotion": "unhurried_sensual_presence",
                        "hidden_underlying_emotion": "deep_quiet_certainty_that_he_will_protect_both_her_desk_and_this_room",
                    },
                    "needs": ["Click the lamp dark and hold this unperformed night cleanly until dawn"],
                    "intentions": "Awaiting player move after fade-to-black into Saturday morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sixty hours of Manhattan tension dissolving under slow, unhurried touch with zero hidden leverage.",
                    "whole_life_pressure": "Unpacking crate four Saturday afternoon; Monday 9:00 AM West 23rd St docket standup.",
                    "sensory_perceptions": {
                        "sight": "Warm calm steadiness in Roman's eyes as the bedside paper lamp clicks off.",
                        "hearing": "Low cadence of his voice right beside her throat.",
                        "touch_and_kinesthetics": "Warmth of his mouth along her jawline and collarbone; his palms steady along her waist and back.",
                        "smell": "Cedar, rain-washed wool, and clean cotton.",
                        "taste": "Warm unhurried kiss.",
                    },
                    "triggered_memories": ["Beat 55 in Phoenix realizing she did not have to shrink Manhattan to be wanted."],
                    "emotions": {
                        "surface_emotion": "deeply_anchored_sensual_trust",
                        "hidden_underlying_emotion": "fierce_adult_love_paired_with_quiet_dread_of_monday_clock",
                    },
                    "needs": ["Stay completely close until winter morning light hits the brick"],
                    "intentions": "Rest her palm along his cheek in the warm dark.",
                    "internal_monologue": "No ring, no notebook, no glass wall. Let Monday bring whatever Delaware lawyer it wants. Tonight is ours.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s71},
        "player_handoff": {
            "active_dilemma": "After an unhurried, deeply grounded night in Brooklyn and crisp fade-to-black, Saturday morning breaks over moka-pot coffee—right when both phones come back out of the hallway drawer.",
            "prompt": "Fade in Saturday, January 9 at 9:20 AM EST at Hannah's butcher-block kitchen table as she pours dark coffee and unlocks her work phone to find an urgent Saturday alert from Claire Bennett.",
        },
    }
    beats.append((p71, b71))

    # =========================================================================
    # BEAT 72: Pinch Point — Saturday Coffee, Monday Firewall
    # (Sat Jan 9, 2027, 9:20 AM EST / 14:20 UTC — Crown Heights Kitchen Table)
    # (Plants new conditional trigger: trg_s2_brooklyn_firewall_fracture)
    # =========================================================================
    p72 = (
        "Fade in twelve hours and five minutes later at Saturday, January 9 at 9:20 AM EST (14:20 UTC) as pale winter sun hits the scarred butcher-block table in Hannah's Crown Heights kitchen while a battered aluminum moka pot burbles on the stove. "
        "I am in a plain cotton tee pouring two mugs of black coffee when Hannah walks back from the hallway drawer in wool socks holding her unlocked work phone, her face tightening instantly as she reads an urgent Saturday email from Claire Bennett copying Pacific Monthly general counsel Arthur Glick. "
        "I slide a hot mug toward her across the wood without leaning over her shoulder to peek at her screen, keeping my distance cleanly: "
        "\"Don't turn the screen toward me, Hannah. "
        "Your posture just told me Claire sent something ugly on a Saturday morning, and Arthur Glick never emails on weekends unless somebody's corporate counsel just fired a warning shot. "
        "Tell me strictly what rule just changed for my side of the table, nothing from Claire's memo, so neither of us trips a wire before Monday.\""
    )
    s72 = "\n".join([
        "FADE IN:",
        "",
        "INT. CROWN HEIGHTS KITCHEN - MORNING",
        "",
        "Pale winter sun stripes the butcher-block table beside a steaming moka pot. HANNAH freezes over her unlocked work phone while Roman slides a mug across the wood without looking at her screen.",
        "",
        "ROMAN",
        f"Don't turn the screen toward me, Hannah. Your posture just told me Claire sent something ugly on a Saturday morning, and Arthur Glick never emails on weekends unless somebody's corporate counsel just fired a warning shot. Tell me strictly what rule just changed for my side of the table, nothing from Claire's memo, so neither of us trips a wire before Monday. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'crown_heights_brooklyn_kitchen', 'emotional': 'unhurried_sensual_presence -> alert_disciplined_stillness'}, 'Roman respects the firewall instinctively without glancing at Hannah screen during Saturday coffee')}",
        "",
        "HANNAH",
        f"You didn't even look at the glass. Thank you for that, Roman, because Arthur Glick just cc'd Claire on a preemptive legal letter Biscayne Holdings' Delaware counsel faxed to West Twenty-Third Street at eight a.m. They are claiming publicly that you executed a perpetual 2023 Rio audio-synthesis waiver called 'Schedule C' and threatening tortious-interference damages if we print a single syllable before verifying their paper chain. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'crown_heights_brooklyn_kitchen', 'emotional': 'deeply_anchored_sensual_trust -> crisp_alarmed_precision', 'knowledge_gained': 'biscayne_delaware_counsel_served_pacific_monthly_with_schedule_c_waiver_warning'}, 'Biscayne Delaware legal notice forces Claire to reclassify Roman as a named material witness')}",
        "",
        "She sets the phone face-down beside her mug.",
        "",
        "HANNAH",
        f"Here is the exact rule Claire just logged in ink effective Monday nine a.m.: because Biscayne's notice makes you a named right-of-publicity claimant and material witness inside PM-27-014, zero unlogged work facts, witness names, or audio hashes can pass between us privately. Not in this kitchen, not on personal calls, not through third parties. One off-record slip and Claire pulls my byline off the docket instantly, no appeal and no second probation. {sc('N', 'rule_or_effect', 'trg_s2_brooklyn_firewall_fracture', 75, {'name': 'The Witness-Privilege Split', 'activation_status': 'active', 'condition': 'Once Claire Bennett logs Roman Halek as a named right-of-publicity claimant and material witness in Docket PM-27-014, ANY unlogged private exchange of leads, witness names, or audio hashes between Roman and Hannah forces immediate mandatory recusal of Hannah from her Manhattan lead desk piece, while mutual withholding strains their bi-monthly shared weeks.', 'exceptions': ['Allows strictly personal non-work conversation and formal on-record recorded interviews with Claire or deputy counsel present', 'Suspends only if Hannah steps off the Biscayne byline entirely'], 'hard_invariants': ['Hannah refuses to sacrifice her earned Manhattan lead desk for personal comfort', 'Roman refuses to let Hannah career absorb another probation hit like Beat 21'], 'intensity_driver': 'claire_logs_roman_as_named_material_witness_effective_monday_9am_with_formal_interview_slot_215pm', 'cooldown_or_timer_hours': 72.0}, 'Claire formalizes the Witness-Privilege Split locking all Biscayne facts strictly into recorded channels', trigger_id='trg_s2_brooklyn_firewall_fracture', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "Hannah lifts her hot mug with steady hands.",
        "",
        "HANNAH",
        f"And Claire wants you in Conference Room B on West Twenty-Third Street Monday at two-fifteen p.m. with Miriam Cho sitting beside you, strictly on the record, red light blinking, while I ask you hard questions about 2023 Rio like I don't know how you take your coffee or how warm your shoulder felt twenty minutes ago. Tell me right now if you can walk into that glass room Monday afternoon and not blink when I press you, because Arthur Glick is already drafting our legal shield and neither of us gets to flinch. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'social_relational': 'schedules_formal_monday_215pm_on_record_interview_testing_their_adult_boundary'}, 'Hannah delivers Claire Monday 2:15 PM on-record summons plainly over morning coffee')}",
    ])
    b72 = {
        "turn_metadata": {
            "beat_id": 72,
            "scene_title": "Saturday Coffee, Monday Firewall",
            "location_id": "loc_crown_heights_kitchen",
            "in_world_timestamp": "2027-01-09T14:20:00Z",
            "in_world_day_label": "Saturday, Jan 9, 2027 | 9:20 AM EST (14:20 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 5 minutes",
            "calendar_check": "Advances monotonically +12h05m from Friday night 2027-01-09T02:15:00Z to Saturday morning 2027-01-09T14:20:00Z (9:20 AM EST in Brooklyn).",
            "why_cut_here": "Cuts cleanly from Beat 71's fade-to-black into morning aftermath reckoning, planting new conditional trigger `trg_s2_brooklyn_firewall_fracture` as Biscayne's preemptive Schedule C letter forces a formal Monday 2:15 PM confrontation across Claire's glass table.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah needs Roman's iron commitment to walk into Claire's 2:15 PM glass room Monday with Miriam Cho without leaking a drop of private shorthand; Roman needs to preserve both her desk and his legal defense.",
                    "what_if_they_fail": "One unguarded glance or private lead swap gets Hannah yanked off her first Manhattan flagship investigation.",
                    "why_now": "Biscayne's Delaware counsel preemptively faxed Pacific Monthly at 8:00 AM Saturday, weaponizing 'Schedule C' before Monday morning.",
                },
                "value_charge_flip": "warm Brooklyn Saturday morning: intimate -> slammed into formal adverse-witness protocol effective Monday 9:00 AM",
                "active_opposition_and_clock": "Biscayne's preemptive Delaware tortious-interference warning to Arthur Glick; Monday 10:00 AM Miriam Cho meeting and 2:15 PM West 23rd St recorded interview.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: The woman whose hair Roman just brushed back in bed must interrogate him across a recorded Manhattan conference table forty-eight hours from now under Claire Bennett's stare. SHOULD: Earned adult partnership survives institutional daylight without hiding or collapsing.",
            "pressure_and_dilemma": "Sit through Miriam Cho's Monday 10:00 AM briefing and then face Hannah across Claire's table at 2:15 PM with zero off-record coordination—knowing Biscayne already pre-loaded the 'Schedule C' claim.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Biscayne proactively fires its 'Schedule C' paper shield straight at Pacific Monthly's legal desk to chill reporting.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Tightens from general agreement into formal institutional witness classification under Claire Bennett.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Newly planted trigger codifying zero off-record exchange of leads, witness names, or audio hashes under penalty of instant recusal.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Biscayne's Delaware counsel faxed Pacific Monthly claiming Roman signed 'Schedule C' in 2023", "Claire scheduled Roman and Miriam Cho for Monday 2:15 PM on-record", "Roman didn't even glance at her screen"],
                    "falsely_believes": ["Roman is hearing the phrase 'Schedule C' for the very first time right now"],
                    "hides": ["Cold knot in her stomach realizing she will have to interrogate the man she loves under Claire's eye Monday afternoon"],
                    "must_not_know": ["That Roman already got public Exhibit 4-C's 3:14 AM timestamp from Valeria and Dennis's spectrogram"],
                    "nested_tom": ["Hannah believes Roman knows she has to press him hard Monday or Claire will kill her byline."],
                },
                "npc_claire": {
                    "knows": ["Biscayne Holdings' Delaware counsel threatened tortious-interference damages over 'Schedule C'", "She locked a formal 2:15 PM Monday recorded interview with Roman and counsel"],
                    "falsely_believes": ["Roman may flinch when forced into a formal recorded legal room"],
                    "hides": ["Respect for how fast Arthur Glick spotted the Delaware bluff—paired with zero tolerance for ethical sloppiness"],
                    "must_not_know": ["About Roman staying in Crown Heights right now—Wait: Claire knows Roman visits bi-monthly, which is why she enforces the strict conflict log"],
                    "nested_tom": ["Claire believes Hannah will prove her mettle Monday afternoon by interrogating Roman with zero softness."],
                },
            },
            "cause_and_effect": "Beat 71 unhurried Brooklyn night -> Because Biscayne fires a preemptive Saturday Delaware warning citing 'Schedule C' at Pacific Monthly, Claire plants `trg_s2_brooklyn_firewall_fracture` and summons Roman Monday at 2:15 PM -> Raises Monday morning's meeting with Miriam Cho to urgent life-or-death legal stakes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Break down crying over coffee or secretly show Roman Claire's email anyway.",
                    "original_chosen_reaction": "Thank Roman quietly for not glancing at her screen, deliver Claire's formal Monday 2:15 PM summons cleanly, and ask him point-blank if he can take hard questioning across glass without blinking.",
                    "new_light_reframe": "Turns the morning-after kitchen table into taut, prestige-drama adult stakes.",
                    "voice_fingerprint_check": "Crisp journalist cadence ('red light blinking', 'like I don't know how you take your coffee', 'logged in ink').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Keeping his face completely unreadable upon hearing 'Schedule C' so he doesn't accidentally tip Hannah off to Valeria's Exhibit 4-C lead across the firewall.",
                    "whole_life_pressure": "Monday 10:00 AM Miriam Cho consultation followed four hours later by Conference Room B; keeping Sunday calm in Brooklyn.",
                    "sensory_perceptions": {
                        "sight": "Winter sunlight slanting across Hannah's wool socks and face-down work phone.",
                        "hearing": "The final soft hiss of the aluminum moka pot cooling on the burner.",
                        "touch_and_kinesthetics": "Warm ceramic mug between his palms.",
                        "smell": "Rich dark Italian stovetop espresso.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 42 sitting beside Hannah on a recorded legal call with Arthur Glick keeping his boundaries spotless."],
                    "emotions": {
                        "surface_emotion": "alert_disciplined_stillness",
                        "hidden_underlying_emotion": "quiet_fierce_pride_watching_hannah_stand_her_ground_even_when_it_hurts",
                    },
                    "needs": ["Keep Sunday strictly personal and uncontaminated, then hand Miriam Cho every forensic exhibit Monday at 10:00 AM sharp"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional reflex colliding directly with the lingering warmth of last night's bedroom.",
                    "whole_life_pressure": "Drafting her Monday 2:15 PM interview outline Sunday night at a coffee shop so no work papers sit on the apartment table.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady ringless fingers resting cleanly beside his mug.",
                        "hearing": "Distant Brooklyn street-sweeper rumbling down Franklin Avenue.",
                        "touch_and_kinesthetics": "Warm stoneware mug warming her cold fingertips.",
                        "smell": "Fresh stovetop espresso.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 21 swearing to Claire she would never compromise a source or a byline again."],
                    "emotions": {
                        "surface_emotion": "crisp_alarmed_precision",
                        "hidden_underlying_emotion": "aching_gratitude_that_roman_never_once_peeked_at_her_phone",
                    },
                    "needs": ["Hear Roman confirm Monday 2:15 PM cleanly and guard every boundary cleanly"],
                    "intentions": "Wait for his answer before sipping her coffee.",
                    "internal_monologue": "He didn't even glance at the screen. Monday at two-fifteen is going to feel brutal under Claire's fluorescent lights, and I still have to do it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s72},
        "player_handoff": {
            "active_dilemma": "`trg_s2_brooklyn_firewall_fracture` is now locked: Claire wants you and Miriam Cho on the record Monday at 2:15 PM after Biscayne's Delaware lawyers fired a 'Schedule C' threat at Pacific Monthly.",
            "prompt": "Time-skip to Monday, January 11 at 10:00 AM EST inside Miriam Cho's crowded lower-Manhattan law office on Broadway near Chambers Street, laying Evan Prieto's receipts, Dennis's spectrogram, and Valeria's Exhibit 4-C index on her desk.",
        },
    }
    beats.append((p72, b72))

    # =========================================================================
    # BEAT 73: Progressive Complication — Schedule C
    # (Mon Jan 11, 2027, 10:00 AM EST / 15:00 UTC — Law Office of Miriam Cho, Broadway)
    # (Plants new conditional trigger: trg_s2_synthetic_consent_trap; Friction Beat!)
    # =========================================================================
    p73 = (
        "Time-skip two days and forty minutes to Monday, January 11 at 10:00 AM EST (15:00 UTC) inside Miriam Cho's fourth-floor boutique law office on Broadway near Chambers Street, where stacked NY Attorney General consumer-fraud binders line scarred oak shelves and radiator steam fogs the street window. "
        "I lay Evan Prieto's exported billing PDFs, Dennis's 44.1 kHz spectrogram report, my November 2023 airline boarding stub, and Valeria's public NGC-26-4092 Exhibit 4-C index squarely on Miriam's desk and start explaining how Victor Delgado operates psychologically when people push back. "
        "I catch her dry glance at my retainer check and cut straight to the chase: "
        "\"I know how Delgado plays leverage, Miriam, he bluffs loud with Delaware paper because he expects small targets to blink before discovery starts. "
        "I want an emergency New York Civil Rights Law Section Fifty-One injunction filed this week shutting Velvet Live down before three thousand subscribers get billed another two hundred dollars on February first. "
        "Tell me what you need from me before we walk into Pacific Monthly at two-fifteen today.\""
    )
    s73 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE - MORNING",
        "",
        "Files tower on scarred oak. MIRIAM CHO, 41, taps her silver pen once against Roman's retainer check, cutting him off mid-breath.",
        "",
        "ROMAN",
        f"I know how Delgado plays leverage, Miriam, he bluffs loud with Delaware paper because he expects small targets to blink before discovery starts. I want an emergency New York Civil Rights Law Section Fifty-One injunction filed this week shutting Velvet Live down before three thousand subscribers get billed another two hundred dollars on February first. Tell me what you need from me before we walk into Pacific Monthly at two-fifteen today. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'miriam_cho_manhattan_office', 'clothing_appearance': 'charcoal_suit_no_tie_forensic_binder'}, 'Roman briefs Miriam Cho on Evan receipts, Dennis spectrogram, and Valeria Exhibit 4-C index')}",
        "",
        "MIRIAM CHO",
        f"Stop lecturing a former New York Attorney General deputy on how con men bluff, Mr. Halek. You are paying me four hundred fifty dollars an hour because I read Delaware Chancery dockets instead of body language. And right now your emergency Section Fifty-One injunction would bankrupt your modest Scottsdale coffee studio inside six weeks. {sc('W', 'person_or_agent', 'npc_miriam_cho', 50, {'location': 'miriam_cho_manhattan_office', 'age': 41, 'role': 'manhattan_ip_consumer_protection_attorney', 'emotional': 'clinical_skepticism -> brisk_cutting_authority'}, 'Miriam Cho brusquely cuts Roman off and exposes the severe Delaware fee-shifting risk')}",
        "",
        "She slides a printed Delaware corporate filing across her desk beside Roman's boarding stub.",
        "",
        "MIRIAM CHO",
        f"Biscayne Signal Labs already attached a scanned 'Schedule C Audio License' to their preemptive weekend letter, complete with a prevailing-party Delaware fee-shifting clause. If we file a hasty federal injunction before holding either the certified Nevada Gaming Exhibit Four-C metadata or an insider engineer's sworn affidavit, their Wilmington firm counter-sues for half a million in declaratory fees and freezes your Arizona studio accounts before March. We do not walk blind into Delaware Chancery just to feel righteous. {sc('N', 'rule_or_effect', 'trg_s2_synthetic_consent_trap', 75, {'name': 'The Rio Master-Rights Waiver Trap', 'activation_status': 'active', 'condition': 'Biscayne Holdings Delaware counsel asserts Roman signed an evergreen 2023 Rio Schedule C Audio License granting perpetual commercial voice-synthesis rights; filing any hasty cease-and-desist or injunction before obtaining certified Exhibit 4-C forgery metadata or an insider audio-engineer affidavit triggers a $500,000 Delaware Chancery fee-shifting counter-suit.', 'exceptions': ['Does not shield Biscayne from FTC or NY Attorney General consumer-deception enforcement for posing an AI model as live human coaching', 'Does not cover unlogged 2024 Rio voice memos or third-party subscriber refund fraud'], 'hard_invariants': ['Roman refuses to fabricate an affidavit or pay off Biscayne staff with dirty money', 'Miriam Cho refuses to file any federal injunction without inspecting verified Exhibit 4-C metadata or insider SHA-256 dataset proof first'], 'intensity_driver': 'miriam_submits_expedited_nevada_exhibit_4c_pull_while_targeting_architect_camila_duarte_cleanly', 'cooldown_or_timer_hours': 96.0}, 'Miriam Cho diagnoses Biscayne Delaware fee-shifting trap and sets strict evidentiary gating', trigger_id='trg_s2_synthetic_consent_trap', targets=['pc_roman', 'npc_miriam_cho', 'npc_delgado', 'npc_camila_duarte'])}",
        "",
        "Miriam picks up Dennis's spectrogram PDF, tapping Camila Duarte's GitHub commit line.",
        "",
        "MIRIAM CHO",
        f"Your San Jose engineer did real work, though. My clerk already filed an expedited certified pull on Nevada Exhibit Four-C, which takes seventy-two hours from Carson City. Meanwhile, that audio architect Camila Duarte? She is listed on the speaker roster at a Midtown AI summit right now, ten blocks north of here. If your San Jose colleague already pinged her public repo email lawfully, do not send a single shady message behind my back. And for two-fifteen at Pacific Monthly, you answer Ms. Cole's questions cleanly, you volunteer zero legal strategy, and you never wink across the table. Clear? {sc('M', 'person_or_agent', 'npc_miriam_cho', 25, {'knowledge_gained': 'filed_expedited_nevada_exhibit_4c_pull_and_located_camila_duarte_at_midtown_summit'}, 'Miriam initiates lawful Nevada exhibit retrieval and spots Camila Duarte presence in Manhattan')}",
    ])
    b73 = {
        "turn_metadata": {
            "beat_id": 73,
            "scene_title": "Schedule C",
            "location_id": "loc_miriam_cho_office",
            "in_world_timestamp": "2027-01-11T15:00:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 | 10:00 AM EST (15:00 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 days 40 minutes",
            "calendar_check": "Advances monotonically +2d40m from Saturday 2027-01-09T14:20:00Z to Monday 2027-01-11T15:00:00Z (10:00 AM EST in Manhattan).",
            "why_cut_here": "Introduces sharp adult counsel Miriam Cho with genuine friction, plants new intricate trigger `trg_s2_synthetic_consent_trap` ($500k Delaware fee-shifting vise), and reveals Camila Duarte is physically in Manhattan right now.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants an immediate NY Civil Rights § 51 injunction shutting Velvet Live down; Miriam Cho insists on holding fire until certified Exhibit 4-C metadata or Camila Duarte's insider affidavit neutralizes Delaware fee-shifting.",
                    "what_if_they_fail": "Filing prematurely triggers a $500,000 Delaware Chancery counter-suit that wipes out Roman's modest Scottsdale practice.",
                    "why_now": "Expedited Nevada Exhibit 4-C takes 72 hours, Camila Duarte is in Midtown today, and Pacific Monthly's recorded interview sits four hours away.",
                },
                "value_charge_flip": "Roman's confidence in a quick injunction: high -> checked brusquely by Miriam's $500k Delaware fee-shifting math, pivoting toward Exhibit 4-C and Camila Duarte",
                "active_opposition_and_clock": "72-hour Nevada Gaming certified exhibit turnaround; $500k Delaware fee-shifting trap; 2:15 PM Pacific Monthly recorded interrogation.",
                "someone_behaves_badly": "Miriam Cho brusquely cuts Roman off mid-sentence, mocking his tendency to lecture a former NY AG deputy on body language at $450 an hour.",
            },
            "core_problem": "IS: Truth alone does not defeat a pre-wired Delaware fee-shifting clause without authenticated forgery metadata or an insider witness. SHOULD: Patience and legal precision must replace old impulse strikes.",
            "pressure_and_dilemma": "Walk into West 23rd Street at 2:15 PM without yet holding the certified Exhibit 4-C proof, while deciding how cleanly to approach Biscayne's lead audio architect Camila Duarte before she flies back to Miami.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Velvet Live keeps billing 3,000 subscribers while hiding behind its Wilmington corporate shell and Schedule C.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Miriam reinforces the absolute rule: zero private winks or legal strategy leaks inside Conference Room B at 2:15 PM.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman cannot tell Hannah that Miriam located Camila Duarte in Midtown today without blowing up Hannah's docket.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Newly planted trigger blocking any premature injunction until certified Exhibit 4-C forgery metadata or insider SHA-256 dataset proof lands.",
                },
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["Biscayne attached a fee-shifting Schedule C waiver to its Delaware letter", "Expedited certified pull on Nevada NGC-26-4092 Exhibit 4-C takes 72 hours", "Audio architect Camila Duarte is speaking at a Midtown AI summit today"],
                    "falsely_believes": ["Roman might still have lingering Vegas impatience and try to push her into a flashy early lawsuit"],
                    "hides": ["Genuine professional intrigue seeing a former Strip coach show up with clean public forensics and zero fabricated drama"],
                    "must_not_know": ["Any off-record personal details from Hannah's Manhattan investigative file"],
                    "nested_tom": ["Miriam believes Roman needs blunt hourly-rate discipline before walking into Claire Bennett's conference room."],
                },
            },
            "cause_and_effect": "Beat 72 Biscayne's Schedule C letter -> Because Miriam diagnoses the $500k Delaware fee-shifting trap and refuses a premature injunction, she files an expedited Nevada Exhibit 4-C pull and identifies Camila Duarte in Midtown -> Prepares Roman for both 2:15 PM at Pacific Monthly and Camila's outreach.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Act awed by Roman's brilliance and immediately file a dramatic emergency lawsuit.",
                    "original_chosen_reaction": "Cut Roman off sharply at $450/hr, dismantle his injunction impulse with cold Delaware Chancery fee-shifting math, praise Dennis's spectrogram cleanly, and lay down strict courtroom discipline.",
                    "new_light_reframe": "Establishes Miriam Cho as a grounded, formidable adult peer who matches Claire Bennett's institutional weight.",
                    "voice_fingerprint_check": "Dry Lower Manhattan litigator snap ('read Delaware Chancery dockets instead of body language', 'four hundred fifty dollars an hour', 'never wink across the table').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Respecting Miriam's blunt interruption immediately—recognizing he hired her for rigor, not ego stroking.",
                    "whole_life_pressure": "Paid Miriam's initial $3,500 retainer out of modest Phoenix savings; Conference Room B at West 23rd Street in four hours.",
                    "sensory_perceptions": {
                        "sight": "Silver pen resting across his retainer check beside stacked NY AG consumer binders.",
                        "hearing": "Broadway horn bursts four floors below and Miriam's clipped cadence.",
                        "touch_and_kinesthetics": "Stiff wooden client chair beneath him.",
                        "smell": "Old casebooks and steam heat.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 42 sitting across from Arthur Glick realizing real lawyers care about paper chains, not speeches."],
                    "emotions": {
                        "surface_emotion": "cool_receptive_discipline",
                        "hidden_underlying_emotion": "sharp_strategic_focus_knowing_camila_duarte_is_ten_blocks_north",
                    },
                    "needs": ["Hold spotless discipline inside Conference Room B at 2:15 PM and let Dennis's public GitHub inquiry reach Camila Duarte lawfully"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former prosecutor reflex checking every witness for overconfidence before putting them in front of press counsel.",
                    "whole_life_pressure": "Oral argument brief due Thursday at Southern District; babysitter pickup for her sister's dog at 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Roman listening without defensiveness or sales posture.",
                        "hearing": "Radiator knocking lightly by the Broadway window.",
                        "touch_and_kinesthetics": "Cool silver barrel of her fountain pen.",
                        "smell": "Paper dust and green tea.",
                        "taste": "Unsweetened sencha.",
                    },
                    "triggered_memories": ["Watching three overly confident tech founders get crushed by Delaware fee-shifting in 2024."],
                    "emotions": {
                        "surface_emotion": "brisk_cutting_authority",
                        "hidden_underlying_emotion": "measured_respect_for_a_client_who_actually_takes_a_correction",
                    },
                    "needs": ["Get through Claire Bennett's 2:15 PM interview cleanly without waiving privilege"],
                    "intentions": "Prep Roman's exact three-sentence boundary before walking uptown to West 23rd Street.",
                    "internal_monologue": "He didn't bristle once when I cut him off. Good. If that Nevada Exhibit Four-C shows a forged three-fourteen a.m. signature, Delgado's Delaware lawyers are going to choke on their own fee-shifting clause.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s73},
        "player_handoff": {
            "active_dilemma": "`trg_s2_synthetic_consent_trap` blocks any premature injunction until Nevada Exhibit 4-C or Camila Duarte's insider proof lands—and in four hours you must sit across from Hannah and Claire Bennett with the red recorder blinking.",
            "prompt": "Step into Monday 2:15 PM EST inside Pacific Monthly's glass-walled Conference Room B on West Twenty-Third Street beside Miriam Cho, facing Hannah Cole and Claire Bennett strictly on the record.",
        },
    }
    beats.append((p73, b73))

    # =========================================================================
    # BEAT 74: Midpoint — On the Record, Across the Table
    # (Mon Jan 11, 2027, 2:15 PM EST / 19:15 UTC — Pacific Monthly Conference Room B)
    # =========================================================================
    p74 = (
        "Four hours and fifteen minutes later at 2:15 PM EST inside Pacific Monthly's bright glass-walled Conference Room B on West Twenty-Third Street, I sit straight beside Miriam Cho with zero private glance across the long polished table where Hannah Cole holds her uncapped felt-tip pen beside a blinking red digital recorder and Claire Bennett watches every micro-pause from the end chair. "
        "Hannah does not soften a single syllable under Claire's gaze, pressing me squarely on record about my November 2023 Rio promoter split, my March 16 Leblon tape, and Biscayne's claim that I licensed my voice under Schedule C. "
        "I keep my ringless left hand flat on the table, address her strictly as Ms. Cole, and answer with calm, unvarnished daylight precision: "
        "\"For your recording, Ms. Cole: I never executed a Schedule C audio-synthesis license in November twenty twenty-three, nor have I received a cent from Biscayne Signal Labs or Velvet Live. "
        "My twenty twenty-three Rio promoter arrangement covered live hotel ballroom tickets and split venue expenses only, and as your own December feature printed verbatim, I owned my ugly March twenty twenty-four Leblon words publicly without hiding them. "
        "If Biscayne holds a paper bearing my name, tell their Delaware lawyers to produce the unedited DocuSign audit trail and IP header instead of sending weekend fax threats.\""
    )
    s74 = "\n".join([
        "INT. PACIFIC MONTHLY CONFERENCE ROOM B - AFTERNOON",
        "",
        "Cold Manhattan daylight fills the glass room. A red recorder blinks between HANNAH and Roman as CLAIRE BENNETT and MIRIAM CHO flank the table.",
        "",
        "HANNAH",
        f"Let the record reflect Monday, January eleventh, two-seventeen p.m., West Twenty-Third Street, with counsel Miriam Cho and editor Claire Bennett present. Mr. Halek, Biscayne Holdings' counsel asserts you signed an evergreen 2023 Rio media waiver authorizing commercial audio reuse. Given your documented history of off-book Rio promoter tabs from our December reporting, why should our readers treat your denial as anything more than damage control? {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'crisp_alarmed_precision -> razor_impartial_steel'}, 'Hannah interrogates Roman rigorously on the record under Claire Bennett watchful eye')}",
        "",
        "Claire's eyes flick subtly from Hannah's pen to Roman's face.",
        "",
        "ROMAN",
        f"For your recording, Ms. Cole: I never executed a Schedule C audio-synthesis license in November twenty twenty-three, nor have I received a cent from Biscayne Signal Labs or Velvet Live. My twenty twenty-three Rio promoter arrangement covered live hotel ballroom tickets and split venue expenses only, and as your own December feature printed verbatim, I owned my ugly March twenty twenty-four Leblon words publicly without hiding them. If Biscayne holds a paper bearing my name, tell their Delaware lawyers to produce the unedited DocuSign audit trail and IP header instead of sending weekend fax threats. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'cool_receptive_discipline -> formal_daylight_command'}, 'Roman answers strictly on the record without leaning on intimacy or leaking legal strategy')}",
        "",
        "MIRIAM CHO",
        "My client has no further comment on pending evidentiary requests, Ms. Bennett, beyond confirming that consumer complainants from Arizona and New York have preserved unmodified app billing records demonstrating live human impersonation. Anything further from Biscayne's Wilmington counsel can come straight to my Chambers Street office.",
        "",
        "CLAIRE",
        f"Noted, Ms. Cho. Clean answer, Mr. Halek, and clean questioning, Hannah. Neither of you flinched, and neither of you forgot which side of the glass you work on. One last on-record question before we stop the tape: if Biscayne offers you a quiet licensing royalty tomorrow to make their Delaware headache disappear, does your Scottsdale studio cash the check? {sc('M', 'person_or_agent', 'npc_claire', 50, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'stern_institutional_scrutiny -> measured_impressed_respect', 'social_relational': 'validates_hannah_firewall_discipline_live_in_conference_room_b'}, 'Claire tests both Hannah and Roman live and registers genuine respect for their unbroken firewall')}",
        "",
        "HANNAH",
        f"Same question from me for the transcript, Mr. Halek. Because three thousand subscribers paying two hundred dollars a month are watching whether you fight the machine or rent it your voice for passive income. State your answer cleanly before I click stop. {sc('N', 'rule_or_effect', 'trg_s2_brooklyn_firewall_fracture', 50, {'activation_status': 'active -> firing', 'intensity_level': 'formal_on_record_interview_passes_claire_scrutiny_while_hardening_institutional_distance'}, 'Formal West 23rd St interview upholds Witness-Privilege Split cleanly under Claire live oversight', trigger_id='trg_s2_brooklyn_firewall_fracture', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
    ])
    b74 = {
        "turn_metadata": {
            "beat_id": 74,
            "scene_title": "On the Record, Across the Table",
            "location_id": "loc_pacific_monthly_conf_b",
            "in_world_timestamp": "2027-01-11T19:15:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 | 2:15 PM EST (19:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h15m from Monday 10:00 AM EST (15:00 UTC) to 2:15 PM EST (19:15 UTC).",
            "why_cut_here": "Delivers Season 2 Act I's razor-sharp midpoint role-reversal: Hannah interrogates Roman publicly under Claire's microscope with zero sentimentality, passing Claire's brutal ethics test while foreshadowing Victor Delgado's exact royalty trap.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah and Claire want an airtight, unspun on-record statement that proves zero private collusion; Roman and Miriam want to challenge Biscayne's DocuSign audit trail without tripping Delaware fee-shifting.",
                    "what_if_they_fail": "One soft question from Hannah or one private clue from Roman gets Hannah stripped of PM-27-014 right in front of Miriam Cho.",
                    "why_now": "Biscayne's weekend Delaware letter forced Pacific Monthly to put Roman formally on the record Monday afternoon.",
                },
                "value_charge_flip": "Claire's skepticism of Hannah's conflict boundary: high -> disarmed into measured institutional respect, while the personal wall between Roman and Hannah feels icily real",
                "active_opposition_and_clock": "Claire Bennett's live institutional audit; Biscayne's Delaware threat; Camila Duarte's Midtown summit wrapping within three hours.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Proving institutional integrity requires treating the person you slept beside Saturday night like an adversarial witness across cold glass. SHOULD: Real respect means honoring the craft even when the fluorescent lights hurt.",
            "pressure_and_dilemma": "Answer Claire's parting royalty question cleanly on tape, step out of West Twenty-Third Street without lingering in the elevator with Hannah, and see whether Dennis's public inquiry drew a response from Camila Duarte.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Roman puts his formal denial and demand for Biscayne's DocuSign IP audit trail directly into Pacific Monthly's recorded archive.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Passes its first live institutional crucible right in front of Claire Bennett and Miriam Cho.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Both uphold the Witness-Privilege Split flawlessly, though the cold formality leaves an unmistakable emotional frost.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Miriam carefully limits Roman's statement so zero premature defamation or injunction exposure fires before Exhibit 4-C arrives.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman denied Schedule C cleanly on tape and challenged Biscayne to produce the raw DocuSign audit trail and IP header", "Miriam confirmed Arizona and New York consumer billing records exist", "Claire acknowledged her discipline live"],
                    "falsely_believes": ["Roman is still solely relying on standard consumer billing records without an active lead to Biscayne's audio architect"],
                    "hides": ["Sharp ache sitting ten feet across from him calling him 'Mr. Halek' after Friday night"],
                    "must_not_know": ["About Exhibit 4-C's 3:14 AM timestamp or Camila Duarte being in Midtown right now"],
                    "nested_tom": ["Hannah believes Claire finally trusts that she will never bend West Twenty-Third Street for personal loyalty."],
                },
                "npc_claire": {
                    "knows": ["Both Hannah and Roman held an airtight ethical line under pressure", "Roman specifically demanded the DocuSign IP header—hinting his lawyer spotted an anomaly"],
                    "falsely_believes": ["Biscayne's Delaware lawyers probably won't risk producing a shady DocuSign log voluntarily"],
                    "hides": ["Quiet professional pride in Hannah's razor-sharp interrogation"],
                    "must_not_know": ["About Valeria's Nevada exhibit pointer or Camila Duarte's Signal outreach"],
                    "nested_tom": ["Claire believes Miriam Cho is much sharper than Biscayne's Delaware counsel expects."],
                },
                "npc_miriam_cho": {
                    "knows": ["Roman stayed completely on-message and gave Claire zero privilege waivers"],
                    "falsely_believes": ["The afternoon is done until Nevada Exhibit 4-C returns Thursday"],
                    "hides": ["Dry amusement watching two people who clearly care deeply interrogate each other like Supreme Court clerks"],
                    "must_not_know": ["That Camila Duarte is already messaging Roman's public Signal line via Dennis's GitHub ping"],
                    "nested_tom": ["Miriam believes Claire Bennett respects how tightly she kept Roman buttoned up."],
                },
            },
            "cause_and_effect": "Beat 73 Miriam sets courtroom discipline -> Because Roman and Hannah execute an immaculate on-record interview under Claire's gaze, Hannah secures her lead byline while Roman's demand for the DocuSign IP header puts Biscayne's shell on public notice -> Opens the door immediately for Camila Duarte's 5:30 PM meeting.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Soften her questions for Roman or exchange secret romantic glances across the glass table.",
                    "original_chosen_reaction": "Hit Roman straight with his own ugly off-book Rio history from her December piece to test his denial live on tape.",
                    "new_light_reframe": "Demonstrates real journalistic integrity rather than token ethics theater.",
                    "voice_fingerprint_check": "Crisp on-record interrogation rhythm ('Let the record reflect', 'off-book Rio promoter tabs', 'rent it your voice').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Stay perpetually suspicious and scold Hannah regardless of performance.",
                    "original_chosen_reaction": "Give one terse, earned nod of respect ('Neither of you flinched') and immediately pose the sharpest thematic test—what Roman does if Biscayne offers him a quiet royalty check.",
                    "new_light_reframe": "Foreshadows Beat 76's exact brickell royalty ambush while proving Claire is fair as well as ruthless.",
                    "voice_fingerprint_check": "Economical Manhattan editor steel ('Clean answer, Mr. Halek', 'which side of the glass you work on').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Hannah use his own December reporting against him hurts for two seconds, then fills him with quiet fierce admiration.",
                    "whole_life_pressure": "Keeping his face neutral while Miriam packs her briefcase; phone silent in his breast pocket holding an unread Signal alert.",
                    "sensory_perceptions": {
                        "sight": "Blinking red LED on Hannah's digital recorder and her uncapped felt-tip pen poised flat over her steno pad.",
                        "hearing": "HVAC hum in the glass conference room and Claire's crisp question.",
                        "touch_and_kinesthetics": "Cold glass conference table beneath his ringless left hand.",
                        "smell": "Clean office air and faint lemon zest near Hannah's water glass.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 2 sitting across from Hannah's felt-tip pen when he was still hiding behind Vegas armor."],
                    "emotions": {
                        "surface_emotion": "formal_daylight_command",
                        "hidden_underlying_emotion": "quiet_ache_combined_with_unshakeable_respect_for_hannah_craft",
                    },
                    "needs": ["Answer Claire's royalty test flatly ('Not for a dollar'), walk out cleanly with Miriam, and check the Signal ping waiting downstairs"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Leaning harder into clinical reporter steel specifically to prove to Claire—and herself—that Friday night did not blunt her edge.",
                    "whole_life_pressure": "Drafting interview transcript summary by 5:00 PM; tracking three NY AG complainants.",
                    "sensory_perceptions": {
                        "sight": "Roman's empty left hand steady on the cold glass table.",
                        "hearing": "The slight crisp scrape of Claire's chair shifting in approval.",
                        "touch_and_kinesthetics": "Cool plastic barrel of her felt-tip pen.",
                        "smell": "Paper, toner, and faint cedar from across the table.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["Beat 71 nine hours earlier inside her Crown Heights bedroom—pushing the memory firmly behind glass."],
                    "emotions": {
                        "surface_emotion": "razor_impartial_steel",
                        "hidden_underlying_emotion": "sharp_quiet_pride_that_he_never_once_asked_her_to_go_easy",
                    },
                    "needs": ["Record Roman's answer to the royalty question and close the formal transcript cleanly"],
                    "intentions": "Press stop on the recorder the instant his answer finishes.",
                    "internal_monologue": "I threw his own Rio tabs right at him and he didn't blink once. Claire saw it. My byline stays mine.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Testing whether Roman's Season 1 refusal of Strip money holds when a passive six-figure AI royalty hits the table.",
                    "whole_life_pressure": "4:00 PM publisher budget meeting; Arthur Glick reviewing Delaware's weekend fax.",
                    "sensory_perceptions": {
                        "sight": "Two adults refusing to trade a single coded glance under bright glass.",
                        "hearing": "Miriam Cho's sharp legal precision.",
                        "touch_and_kinesthetics": "Warm steel watch strap on her left wrist.",
                        "smell": "Earl Grey cooling in her ceramic cup.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Beat 52 deciding Hannah Cole was ready to lead the Manhattan investigative desk."],
                    "emotions": {
                        "surface_emotion": "measured_impressed_respect",
                        "hidden_underlying_emotion": "sharp_editorial_appetite_sensing_biscayne_docusign_waiver_is_dirty",
                    },
                    "needs": ["See how Roman handles the royalty test and verify Biscayne's Schedule C paper trail"],
                    "intentions": "Release Hannah to chase Delaware corporate filings the minute the tape clicks off.",
                    "internal_monologue": "Good. Not a crack in the glass. And if Halek's lawyer is demanding the raw DocuSign IP header, Delgado's weekend fax is built on sand.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Keeping watch on every adjective so Delaware Chancery never gets a defamation hook.",
                    "whole_life_pressure": "Drafting a formal preservation letter to Biscayne Signal Labs' Wilmington registered agent by 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Claire's subtle nod toward Hannah's notepad.",
                        "hearing": "The faint whirr of the digital recorder.",
                        "touch_and_kinesthetics": "Leather briefcase clasp resting beside her knee.",
                        "smell": "Clean conference-room glass.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Sitting across from investigative reporters during her NY AG Internet Bureau days."],
                    "emotions": {
                        "surface_emotion": "clinical_vigilance",
                        "hidden_underlying_emotion": "quiet_satisfaction_with_roman_testimony_discipline",
                    },
                    "needs": ["Keep Roman's final answer crisp and walk him cleanly down to West 23rd Street"],
                    "intentions": "Tap Roman's cuff lightly if he starts elaborating past a plain 'No.'",
                    "internal_monologue": "Say 'Not for a dollar,' Mr. Halek, and let's get out of this aquarium before Claire starts asking about your Nevada exhibit pull.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s74},
        "player_handoff": {
            "active_dilemma": "You answered Claire's royalty test flatly ('Not for a dollar'), left West Twenty-Third Street spotless—and downstairs in the cold wind your phone lights up with an encrypted Signal ping from Biscayne Signal Labs' lead audio architect Camila Duarte asking to meet near Foley Square.",
            "prompt": "Step into Monday 5:30 PM EST at a quiet Lower Manhattan coffee counter near Foley Square where Camila Duarte sits with a leather tote, sharp eyes, and zero patience for guilt-trip speeches.",
        },
    }
    beats.append((p74, b74))

    # =========================================================================
    # BEAT 75: Reframing Reveal — The Audio Architect
    # (Mon Jan 11, 2027, 5:30 PM EST / 22:30 UTC — Foley Square Coffee Counter)
    # =========================================================================
    p75 = (
        "Three hours and fifteen minutes later at 5:30 PM EST, biting January dusk settles over Foley Square as I slip into a quiet corner booth behind a steaming espresso machine opposite Camila Duarte (thirty-three, sharp dark blazer, leather conference tote from the Midtown AI summit, zero nervous fidgeting) who reached out via Dennis's public PyTorch email inquiry. "
        "I keep both hands visible on the laminate table, skip every ounce of charm or moralizing, and talk to her like one adult specialist facing real exposure to another: "
        "\"Thanks for taking twenty minutes out of your Midtown summit, Camila. "
        "I am not here to give you a lecture on ethics or beg for charity, because an engineer who builds low-latency voice models knows math better than sermons. "
        "My San Jose colleague already clocked the uncompressed forty-four-point-one kilohertz Rio ballroom stems inside Velvet Live, and my lawyer pulled the Nevada Gaming index showing your boss's Schedule C waiver was signed at three-fourteen in the morning from outside Nevada. "
        "Tell me straight what you actually found in Biscayne's vault this week, and what you need on paper before you decide which side of a federal FTC investigation you want to stand on.\""
    )
    s75 = "\n".join([
        "INT. FOLEY SQUARE COFFEE COUNTER - EVENING",
        "",
        "Dusk glints off courthouse granite outside. CAMILA DUARTE, 33, sets her conference badge flat beside a cortado, studying Roman with cool, unsentimental precision.",
        "",
        "ROMAN",
        f"Thanks for taking twenty minutes out of your Midtown summit, Camila. I am not here to give you a lecture on ethics or beg for charity, because an engineer who builds low-latency voice models knows math better than sermons. My San Jose colleague already clocked the uncompressed forty-four-point-one kilohertz Rio ballroom stems inside Velvet Live, and my lawyer pulled the Nevada Gaming index showing your boss's Schedule C waiver was signed at three-fourteen in the morning from outside Nevada. Tell me straight what you actually found in Biscayne's vault this week, and what you need on paper before you decide which side of a federal FTC investigation you want to stand on. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'foley_square_coffee_counter', 'emotional': 'formal_daylight_command -> sharp_peer_candor'}, 'Roman skips moralizing and speaks to Camila Duarte strictly on engineering proof and legal exposure')}",
        "",
        "CAMILA DUARTE",
        f"Good. If you had walked in here trying to guilt-trip me like a lifestyle podcaster, I would have walked straight back onto the 4 train. Here is the math, Mr. Halek: Victor Delgado hired me out of Boston in July with a hundred-ninety-thousand-dollar base and two points of Biscayne Signal Labs equity to build a conversational cadence engine. He handed me a clean compliance memo claiming Schedule C cleared every minute of your 2023 and 2024 Rio seminar masters. {sc('W', 'person_or_agent', 'npc_camila_duarte', 50, {'location': 'foley_square_coffee_counter', 'age': 33, 'role': 'biscayne_lead_audio_synthesis_architect', 'emotional': 'cool_engineering_precision -> cold_self_protective_clarity'}, 'Camila Duarte lays out her exact Brickell hiring terms and Delgado compliance representation')}",
        "",
        "She slides a folded index card an inch forward without letting go of it.",
        "",
        "CAMILA DUARTE",
        f"Forty-eight hours ago, Chase chargebacks spiked fourteen percent citing live impersonation, so I queried our Brickell ingestion vault myself. Not only did Delgado's pipeline ingest raw hotel board stems and your unlogged March sixteenth Leblon audio without a verified consent hash, the PDF metadata on Schedule C was modified in Wilmington six months after November twenty twenty-three. That means Delgado exposed my engineering signature to FTC consumer-fraud aiding liability. {sc('M', 'person_or_agent', 'npc_camila_duarte', 50, {'knowledge_gained': 'verified_schedule_c_pdf_metadata_altered_in_wilmington_six_months_after_nov_2023_and_ingested_march_16_rio_audio'}, 'Camila confirms Schedule C metadata tampering and raw March 16 Rio ingestion inside Biscayne vault')}",
        "",
        "Camila slips the card neatly back into her blazer pocket.",
        "",
        "CAMILA DUARTE",
        f"I hold the cryptographic SHA-256 training manifest proving every single Rio file inside Velvet Live's weights, Mr. Halek. You do not get one byte of it off a handshake. Your former AG deputy Miriam Cho gets me a written New York Attorney General proffer immunity slot before Friday, protecting my license and shielding me from Biscayne's clawback, or I wipe my local cache and resign quietly tomorrow morning. Your call. {sc('W', 'object', 'obj_sha256_training_manifest', 50, {'spatial_location': 'camila_duarte_encrypted_drive', 'functional_or_digital_state': 'cryptographic_sha256_manifest_proving_raw_2023_2024_rio_ingestion_gated_behind_ny_ag_proffer_immunity'}, 'Camila reveals the SHA-256 training manifest and sets hard legal immunity terms')}",
    ])
    b75 = {
        "turn_metadata": {
            "beat_id": 75,
            "scene_title": "The Audio Architect",
            "location_id": "loc_foley_square_coffee",
            "in_world_timestamp": "2027-01-11T22:30:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 | 5:30 PM EST (22:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h15m from Monday 2:15 PM EST (19:15 UTC) to 5:30 PM EST (22:30 UTC).",
            "why_cut_here": "Introduces Season 2's third major adult cast member—pragmatic audio architect Camila Duarte—who hands Roman the forensic key to cracking `trg_s2_synthetic_consent_trap` while demanding hard NY AG proffer immunity.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Camila's SHA-256 training manifest to shatter Biscayne's Schedule C trap; Camila wants Miriam Cho to secure her written NY AG proffer immunity before Biscayne detects her vault query.",
                    "what_if_they_fail": "Camila wipes her local cache and resigns silently tomorrow, leaving Roman stuck against a $500k Delaware fee-shifting wall.",
                    "why_now": "Camila is in Manhattan for the Midtown summit only through Thursday, and her Brickell vault query left an audit log Delgado could spot at any hour.",
                },
                "value_charge_flip": "Biscayne's Schedule C forgery: suspected -> confirmed by an insider holding SHA-256 dataset proof, gated strictly behind formal NY AG immunity",
                "active_opposition_and_clock": "Biscayne's Brickell AWS audit logs (ticking bomb on Camila's query); Friday immunity deadline; Miriam Cho's proffer negotiation.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Camila Duarte is not a repentant activist—she is a sharp engineer protecting her career from Delgado's fraud, holding the exact cryptographic proof that ends Velvet Live. SHOULD: Earn her trust strictly through real legal protection, zero manipulation.",
            "pressure_and_dilemma": "Bring Camila straight to Miriam Cho to negotiate a Thursday NY AG proffer slot, while keeping Camila's very existence completely walled off from Hannah under `trg_s2_brooklyn_firewall_fracture`.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Camila confirms Velvet Live ingested both 2023 Rio board stems AND Roman's March 16, 2024 Leblon audio, and that Schedule C's PDF metadata was altered in Wilmington six months later.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman now holds the single biggest whistleblower in Season 2 and cannot breathe Camila's name inside Hannah's apartment tonight.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Withholding Camila Duarte from Hannah deepens the exact personal chill built into the Witness-Privilege Split.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Camila's SHA-256 manifest plus Wilmington metadata tampering satisfies Miriam's exact hard invariant—if Miriam lands the NY AG proffer slot in time.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["Schedule C PDF metadata was modified in Wilmington six months after Nov 2023", "Velvet Live ingested raw 2023 Rio board stems plus March 16, 2024 Leblon audio", "She holds the SHA-256 training manifest on an encrypted drive"],
                    "falsely_believes": ["Delgado hasn't checked her Monday Brickell AWS vault query logs yet"],
                    "hides": ["Quiet fury at being played by a Strip promoter after leaving a clean Boston speech-lab career"],
                    "must_not_know": ["About Roman's personal relationship with Hannah Cole"],
                    "nested_tom": ["Camila believes Roman understands self-interest far better than moral lectures."],
                },
            },
            "cause_and_effect": "Beat 74 on-record demand for DocuSign audit trail -> Because Roman meets Camila Duarte strictly as a pragmatic specialist, she reveals Wilmington metadata tampering and the SHA-256 manifest gated behind NY AG immunity -> Sets up Tuesday's explosive Brickell video clash with Delgado.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Weep with guilt over building an AI model and hand over a USB drive immediately out of conscience.",
                    "original_chosen_reaction": "Set crisp self-protective terms—citing her $190k base, 2 points of equity, and FTC aiding liability—and refuse to surrender one byte without Miriam Cho securing NY AG proffer immunity.",
                    "new_light_reframe": "Creates a razor-sharp, morally complex adult specialist straight out of HBO prestige drama.",
                    "voice_fingerprint_check": "Crisp ML-engineer pragmatism ('conversational cadence engine', 'verified consent hash', 'one byte off a handshake', 'the 4 train').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing instantly that Camila's self-protective steel makes her ten times more credible in court than a dramatic crusader.",
                    "whole_life_pressure": "Getting Miriam Cho on the phone right after Camila leaves; returning to Crown Heights tonight holding Camila's name completely locked behind his teeth.",
                    "sensory_perceptions": {
                        "sight": "Courthouse granite across Foley Square glowing pale under streetlights as Camila pockets her index card.",
                        "hearing": "Espresso grinder whirring behind the counter and Camila's flat, unhurried Boston/Miami cadence.",
                        "touch_and_kinesthetics": "Cold vinyl booth seat beneath him.",
                        "smell": "Espresso steam and cold wool.",
                        "taste": "Plain dark roast.",
                    },
                    "triggered_memories": ["Beat 49 sitting across from Tarek at Sunset Grill recognizing that clean self-interest is the most reliable anchor in a crisis."],
                    "emotions": {
                        "surface_emotion": "sharp_peer_candor",
                        "hidden_underlying_emotion": "quiet_exhilaration_knowing_schedule_c_was_altered_six_months_later_in_wilmington",
                    },
                    "needs": ["Connect Camila straight to Miriam Cho for NY AG proffer negotiation and face Victor Delgado's Tuesday morning settlement conference call without tipping Camila's hand"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Calculating legal survival odds down to the hour while hiding how badly Delgado's deception stung her pride.",
                    "whole_life_pressure": "Midtown hotel checkout Thursday morning; two months of Brickell lease left; monitoring her Miami Slack channel for audit alerts.",
                    "sensory_perceptions": {
                        "sight": "Roman's unhurried stillness and zero flattery.",
                        "hearing": "Distant siren rolling down Centre Street.",
                        "touch_and_kinesthetics": "Small encrypted steel thumb drive tucked inside her leather tote zipper pocket.",
                        "smell": "Steamed milk and dark Cuban roast.",
                        "taste": "Bitter cortado.",
                    },
                    "triggered_memories": ["Leaving MIT-adjacent speech research in Boston believing Biscayne was a legitimate B2B coaching startup."],
                    "emotions": {
                        "surface_emotion": "cold_self_protective_clarity",
                        "hidden_underlying_emotion": "quiet_anger_at_letting_delgado_use_her_engineering_name_as_camouflage",
                    },
                    "needs": ["Get Miriam Cho on a privileged attorney-client call tonight and lock an NY AG proffer window before Friday"],
                    "intentions": "Walk cleanly to the 4 train if Roman agrees to bring Cho in immediately.",
                    "internal_monologue": "He didn't preach once. That means he actually wants to win in court instead of winning a podcast clip. Get Cho on the phone tonight, Halek.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s75},
        "player_handoff": {
            "active_dilemma": "Camila Duarte holds the SHA-256 training manifest proving Wilmington Schedule C tampering—gated behind NY AG proffer immunity—and tomorrow morning Victor Delgado requested a formal counsel-to-counsel video bridge from Brickell thinking he still holds all the cards.",
            "prompt": "Step into Tuesday, January 12 at 11:00 AM EST inside Miriam Cho's conference room as Victor Delgado beams in from sun-drenched Brickell on a 4K screen, flanked by Delaware corporate counsel, sliding a poisoned 15% royalty offer across the table.",
        },
    }
    beats.append((p75, b75))

    # =========================================================================
    # BEAT 76: Reversal — Fifteen Percent of Your Own Ghost
    # (Tue Jan 12, 2027, 11:00 AM EST / 16:00 UTC — Miriam Cho's Office, Video to Brickell)
    # (Friction Beat! Echoes Beat 60's $45k temptation at a colder, scalable pitch!)
    # =========================================================================
    p76 = (
        "Sixteen hours and thirty minutes later at Tuesday, January 12 at 11:00 AM EST inside Miriam Cho's conference room, Victor Delgado beams onto a crisp wall monitor from a sunlit Brickell high-rise beside his stiff Delaware corporate counsel, completely unaware Camila Duarte met me near Foley Square last night and is already speaking with Miriam's proffer liaison. "
        "Delgado grins smoothly, waves his scanned 'Schedule C' binder toward the camera, mocks my twelve two-hundred-seventy-five-dollar coffee-shop chairs, and slides a poisoned olive branch across the recorded bridge: Biscayne will waive all Delaware fee-shifting AND cut me a fifteen percent recurring revenue royalty (eighteen thousand dollars a month) to retroactively sign off on Velvet Live as an authorized legacy voice. "
        "I sit completely still beside Miriam Cho, do not raise my voice an inch, and answer him straight into the lens: "
        "\"Keep your fifteen percent, Victor, and keep your eighteen grand a month. "
        "You tried to run me out of Scottsdale in October over a twelve-hundred-dollar coffee roaster deposit, and now you want to rent my worst 2024 self to bilk three thousand divorced guys out of two hundred bucks a month while I collect a silent check. "
        "Tell your Wilmington lawyer we are not signing a retroactive waiver, and while you're pulling the original PDF of Schedule C for court, check why the DocuSign stamp reads three-fourteen a.m. Pacific from an East Coast IP six months before your metadata edits.\""
    )
    s76 = "\n".join([
        "INT. MIRIAM CHO CONFERENCE ROOM - DAY",
        "",
        "On a wall monitor, VICTOR DELGADO leans back in sunlit Brickell glass beside stone-faced Delaware counsel while MIRIAM CHO takes crisp notes beside Roman.",
        "",
        "DELGADO (ON SCREEN)",
        f"Let's stop pretending you enjoy folding metal chairs in a Phoenix coffee shop for two seventy-five a head, Roman. Three thousand subscribers cleared billing last week. Sign our retroactive authorization today, we drop the half-million Delaware fee-shifting notice immediately, and Biscayne wires you fifteen percent recurring every month. Eighteen grand passive by April, zero flights, zero journalists breathing down your collar. {sc('M', 'person_or_agent', 'npc_delgado', 50, {'location': 'brickell_miami_glass_office', 'emotional': 'cold_frantic_self_extraction -> sleek_predatory_smugness'}, 'Delgado dangles an $18,000/month passive royalty to tempt Roman into legitimizing Velvet Live')}",
        "",
        "ROMAN",
        f"Keep your fifteen percent, Victor, and keep your eighteen grand a month. You tried to run me out of Scottsdale in October over a twelve-hundred-dollar coffee roaster deposit, and now you want to rent my worst 2024 self to bilk three thousand divorced guys out of two hundred bucks a month while I collect a silent check. Tell your Wilmington lawyer we are not signing a retroactive waiver, and while you're pulling the original PDF of Schedule C for court, check why the DocuSign stamp reads three-fourteen a.m. Pacific from an East Coast IP six months before your metadata edits. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'miriam_cho_manhattan_office', 'emotional': 'sharp_peer_candor -> icy_unmovable_command'}, 'Roman flatly rejects the $18k/month royalty and drops the 3:14 AM Schedule C metadata anomaly live')}",
        "",
        "Delgado's easy smile freezes flat for two full seconds. His Delaware lawyer turns sharply toward him off-mic.",
        "",
        "DELGADO (ON SCREEN)",
        f"Cute speech, Halek. Real touching for a guy who used to laugh about four-grand lonely coders in Leblon. Since you want to play saint on a coffee-shop budget, tell your little Scottsdale studio partner to check his Yelp and Reddit notifications around three o'clock Arizona time. Let's see how loyal twelve chairs look when every subscriber in Maricopa County thinks you endorsed our app and ducked their refunds. {sc('M', 'person_or_agent', 'npc_delgado', 50, {'emotional': 'sleek_predatory_smugness -> rattled_vindictive_venom', 'knowledge_gained': 'roman_knows_schedule_c_has_314am_east_coast_ip_and_six_month_metadata_edit'}, 'Stung by Roman metadata pinpoint, Delgado retaliates with an immediate Phoenix smear threat while realizing somebody leaked vault metadata')}",
        "",
        "The Brickell screen clicks abruptly black. MIRIAM CHO caps her pen cleanly.",
        "",
        "MIRIAM CHO",
        f"Well, Mr. Halek, you just made two things happen in ninety seconds. First, his Delaware lawyer looked ready to throw up when you said 'six months before your metadata edits,' which confirms our trap is real. Second, Delgado is about to check his Brickell vault access logs inside an hour, which means our audio architect's clock just shrunk from Friday to tomorrow afternoon. {sc('N', 'rule_or_effect', 'trg_s2_synthetic_consent_trap', 50, {'activation_status': 'active -> firing', 'intensity_level': 'delgado_rattled_by_metadata_drop_compressing_camila_vault_audit_window_severely'}, 'Delgado alarm over Schedule C metadata accelerates the legal race against Camila audit logs', trigger_id='trg_s2_synthetic_consent_trap', targets=['pc_roman', 'npc_miriam_cho', 'npc_delgado', 'npc_camila_duarte'])}",
    ])
    b76 = {
        "turn_metadata": {
            "beat_id": 76,
            "scene_title": "Fifteen Percent of Your Own Ghost",
            "location_id": "loc_miriam_cho_office",
            "in_world_timestamp": "2027-01-12T16:00:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 | 11:00 AM EST (16:00 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 30 minutes",
            "calendar_check": "Advances monotonically +17h30m from Monday 5:30 PM EST (22:30 UTC) to Tuesday 11:00 AM EST (16:00 UTC).",
            "why_cut_here": "Delivers Season 2's thematic mirror to Beat 60 ($45k Halvorsen check)—Roman rejects $18k/month passive money to sell out Evan Prieto—yet pays an immediate steep tactical cost: dropping the metadata phrase spooks Delgado into auditing Brickell logs AND launching an instant Phoenix smear.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado wants to buy Roman's silence cheaply for 15% passive revenue; Roman wants to expose Schedule C's forgery cleanly without folding.",
                    "what_if_they_fail": "Roman's sharp metadata needle rattles Delgado into retaliating against Phoenix immediately and checking who queried Brickell's compliance vault.",
                    "why_now": "Delgado called the Tuesday settlement bridge expecting a broke coffee-shop coach to jump at $18,000/month.",
                },
                "value_charge_flip": "Roman's clean refusal: moral victory -> 'yes, but at a steep cost' as Delgado threatens Phoenix by 3 PM AND triggers an imminent Brickell vault audit threatening Camila",
                "active_opposition_and_clock": "Phoenix bot-farm smear hitting Scottsdale within hours; Delgado auditing Brickell vault logs within 60 minutes (shrinking Camila's window from Friday to Thursday).",
                "someone_behaves_badly": "Victor Delgado mocks Roman's modest studio, throws his Leblon quote back in his face, and explicitly threatens a targeted consumer-fraud smear against Scottsdale before hanging up.",
            },
            "core_problem": "IS: Scalable exploitation offers effortless $18,000/month checks if you just look the other way; refusing it draws immediate asymmetric retaliation against your modest livelihood. SHOULD: Stand firm beside Evan and Marcus while racing to shield Camila before Delgado burns her.",
            "pressure_and_dilemma": "Call Marcus and Evan in Phoenix immediately to absorb Delgado's bot-farm ambush, while Miriam scrambles to move Camila's NY AG proffer slot up to Thursday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Delgado weaponizes Velvet Live's social bot farm against Roman's real Scottsdale studio the moment Roman refuses the 15% royalty.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman passed Claire's exact royalty test from yesterday—without being able to tell Hannah a single word about Delgado's call.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Delgado's retaliation and Camila's shrinking audit clock remain strictly behind Roman's legal wall.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Delaware counsel's visible shock confirms Schedule C's vulnerability, yet triggers Delgado's immediate vault-log hunt for the leak.",
                },
            ],
            "who_knows_what": {
                "npc_delgado": {
                    "knows": ["Roman refused $18k/month passive revenue flatly", "Roman knows about both the 3:14 AM DocuSign stamp AND the six-month Wilmington metadata edit"],
                    "falsely_believes": ["A quick Scottsdale bot-smear will break Roman's cash flow while he hunts down whoever queried Brickell's vault"],
                    "hides": ["Cold sudden panic that someone inside Biscayne Signal Labs pulled the compliance vault"],
                    "must_not_know": ["Yet that Camila Duarte is physically meeting Roman and Miriam Cho in Manhattan—until he checks the AWS logs tonight"],
                    "nested_tom": ["Delgado believes Roman thinks throwing out a metadata detail scares off Miami."],
                },
                "npc_miriam_cho": {
                    "knows": ["Delaware counsel flinched hard at 'six months before your metadata edits'", "Delgado will audit Brickell vault logs within hours, putting Camila in immediate danger"],
                    "falsely_believes": ["Camila will strictly keep her outreach solely inside Miriam's legal channel (unaware Camila may also hedge with press)"],
                    "hides": ["Sharp tactical urgency to push the NY AG Internet Bureau for a Thursday 2:00 PM proffer slot"],
                    "must_not_know": ["About Hannah's personal proximity to Roman in Crown Heights tonight"],
                    "nested_tom": ["Miriam believes Roman realized a half-second too late that mentioning 'metadata edits' just lit a fuse under Camila's access log."],
                },
            },
            "cause_and_effect": "Beat 75 Camila reveals Wilmington metadata tampering -> Because Roman rejects Delgado's 15% royalty and needles him with the metadata edit live, Delgado retaliates against Scottsdale AND begins auditing Brickell vault logs -> Triggers both Phoenix's afternoon smear (Beat 77) and Camila's credential lockout (Beat 78).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_delgado",
                    "obvious_cliche_reaction": "Confess angrily or crumble on screen the second Roman mentions the 3:14 AM timestamp.",
                    "original_chosen_reaction": "Freeze for exactly two telltale seconds, weaponize Roman's own Leblon quote back at him, launch an asymmetric social smear against Scottsdale by 3 PM, and cut the feed coldly to hunt his internal leak.",
                    "new_light_reframe": "Enforces 'yes, but at a steep cost': Roman's sharp line earns a reveal AND immediately compresses his own clock.",
                    "voice_fingerprint_check": "Sleek Brickell predator cadence ('folding metal chairs', 'eighteen grand passive by April', 'play saint on a coffee-shop budget').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Registering immediately that Miriam is right—his sharpest tactical jab just cost Camila forty-eight hours of breathing room.",
                    "whole_life_pressure": "Warning Marcus and Evan before 3:00 PM Arizona time; watching his modest $5,400 studio reserve after paying Miriam's retainer.",
                    "sensory_perceptions": {
                        "sight": "Blank black 4K screen reflecting Miriam's fluorescent office ceiling.",
                        "hearing": "The sharp click of Miriam's silver pen cap.",
                        "touch_and_kinesthetics": "Cool oak armrest beneath his forearm.",
                        "smell": "Dry winter heat and paper files.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 60 handing Greg Halvorsen his $45,000 check back—realizing temptations always come back dressed cleaner."],
                    "emotions": {
                        "surface_emotion": "icy_unmovable_command",
                        "hidden_underlying_emotion": "sharp_self_check_for_compressing_camila_clock_alongside_pride_at_refusing_the_cut",
                    },
                    "needs": ["Warn Marcus and Evan in Phoenix immediately and help Miriam lock Camila's NY AG proffer window"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Instant prosecutor adrenaline shifting from defensive posture to rapid proffer-slot sprint.",
                    "whole_life_pressure": "Calling her former deputy chief at 28 Liberty Street right now to beg an emergency Thursday 2:00 PM slot.",
                    "sensory_perceptions": {
                        "sight": "Delgado's Delaware counsel turning pale just before the screen went dark.",
                        "hearing": "Her clerk typing outside the glass.",
                        "touch_and_kinesthetics": "Desk phone handset cool in her left hand.",
                        "smell": "Sencha tea and toner.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Racing an insider witness into 28 Liberty Street ahead of a corporate injunction in 2023."],
                    "emotions": {
                        "surface_emotion": "razor_litigation_urgency",
                        "hidden_underlying_emotion": "admiration_that_roman_did_not_hesitate_half_a_second_turning_down_eighteen_grand_a_month",
                    },
                    "needs": ["Call 28 Liberty Street right now and alert Camila Duarte to lock down her encrypted drive"],
                    "intentions": "Dial the NY AG Internet Bureau chief the second Roman steps out to call Phoenix.",
                    "internal_monologue": "Eighteen grand a month passive and he didn't even blink. Now I have to get Camila Duarte into 28 Liberty Street before Delgado wipes her Brickell laptop remotely.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Cold predatory survival instinct kicking into high gear the second his Delaware counsel asks who touched the Wilmington Schedule C PDF.",
                    "whole_life_pressure": "Biscayne Holdings' silent Miami equity chair expecting clean Q1 subscription growth ahead of Series A expansion.",
                    "sensory_perceptions": {
                        "sight": "Biscayne Bay blinding white outside twentieth-floor glass.",
                        "hearing": "His Delaware lawyer swearing quietly under his breath.",
                        "touch_and_kinesthetics": "Warm glass tabletop under his fist.",
                        "smell": "Expensive cologne and cold AC.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 51 watching Ray Mendoza's Brickell SMTP header blow up in Old Town Scottsdale."],
                    "emotions": {
                        "surface_emotion": "rattled_vindictive_venom",
                        "hidden_underlying_emotion": "icy_dread_of_what_his_miami_equity_backers_do_if_schedule_c_is_exposed",
                    },
                    "needs": ["Hit Roman's Phoenix reputation immediately and pull every Brickell AWS compliance-vault access log from the past 72 hours"],
                    "intentions": "Order IT to audit compliance-vault queries and fire the Phoenix Yelp/Reddit bot campaign immediately.",
                    "internal_monologue": "Six months before my metadata edits. Only three logins in Brickell can even see that compliance bucket. Pull the AWS log right now.",
                    "offscreen_activity": "Triggers the automated Phoenix Yelp/Reddit smear campaign against Roman's Scottsdale studio and orders an immediate Brickell AWS compliance-vault audit that flags Camila Duarte's Monday query.",
                },
            ],
        },
        "screenplay_beat": {"script": s76},
        "player_handoff": {
            "active_dilemma": "You turned down $18,000/month cleanly, rattled Delgado's Delaware counsel—and triggered an immediate Phoenix bot-farm smear hitting Scottsdale at 3:00 PM MST while Delgado hunts Camila's Brickell vault log.",
            "prompt": "Step into Tuesday 4:10 PM EST inside Hannah's empty Crown Heights apartment while she works late on West 23rd Street, taking a live video call from Marcus and Evan Prieto at the Scottsdale roastery as Delgado's smear lands.",
        },
    }
    beats.append((p76, b76))

    # =========================================================================
    # BEAT 77: Progressive Complication — Twelve Chairs Hold
    # (Tue Jan 12, 2027, 4:10 PM EST / 21:10 UTC — Crown Heights Apt, Video to Scottsdale)
    # =========================================================================
    p77 = (
        "Five hours and ten minutes later at Tuesday 4:10 PM EST (2:10 PM MST in Arizona), I sit alone at Hannah's butcher-block table in Crown Heights while she works late on West Twenty-Third Street, my laptop propped beside a glass of water on a joint video call with Marcus and Evan Prieto standing inside Ray Mendoza's Scottsdale roastery. "
        "Delgado made good on his three-o'clock threat early: dozens of coordinated Reddit posts and Yelp reviews hit Phoenix feeds an hour ago clipping synthetic Velvet Live audio to make it look like I endorsed the app and pocketed subscriber refunds. "
        "I watch Marcus read the studio email count beside Evan holding Miriam Cho's printed New York consumer affidavit, and keep my voice steady and plain: "
        "\"Give me the real headcount first, Marcus, no sugarcoating, how many January waitlist deposits just wobbled, and did Kyle stay on the board? "
        "And Evan, before you put a pen anywhere near Miriam Cho's affidavit on camera, understand that signing it puts your real name onto a New York consumer-fraud filing where Delgado's lawyers can read it. "
        "Nobody in Scottsdale is asking you to fight Miami for free if you'd rather just take your Chase refund and walk clean.\""
    )
    s77 = "\n".join([
        "INT. CROWN HEIGHTS KITCHEN - LATE AFTERNOON",
        "",
        "Gray Brooklyn dusk presses against the window. On Roman's laptop screen, MARCUS and EVAN PRIETO stand by the roastery counter in bright Phoenix sun.",
        "",
        "ROMAN",
        f"Give me the real headcount first, Marcus, no sugarcoating, how many January waitlist deposits just wobbled, and did Kyle stay on the board? And Evan, before you put a pen anywhere near Miriam Cho's affidavit on camera, understand that signing it puts your real name onto a New York consumer-fraud filing where Delgado's lawyers can read it. Nobody in Scottsdale is asking you to fight Miami for free if you'd rather just take your Chase refund and walk clean. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'crown_heights_brooklyn_kitchen', 'emotional': 'icy_unmovable_command -> grounded_accountable_steadiness'}, 'Roman faces Delgado Phoenix smear directly and warns Evan honestly of legal exposure before signing')}",
        "",
        "MARCUS (ON SCREEN)",
        f"Two of the nine January waitlist guys asked to pause their deposits twenty minutes ago after reading a fake Reddit thread calling you a crypto-bro voice scammer. All twelve active chairs held firm, though, and Gavin's brother Kyle actually replied-all offering to post his own workshop notes if we want. Ray told me to tell you the roastery door stays unlocked either way. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 50, {'cohesion': 'twelve_active_chairs_hold_firm_two_january_waitlist_deposits_pause_under_delgado_bot_smear', 'alert_level': 'biscayne_social_bot_smear_active_in_phoenix'}, 'Delgado bot smear pauses two waitlist deposits while all twelve active seats including Kyle hold steady')}",
        "",
        "Evan leans into the laptop camera frame, holding a blue ballpoint pen steady over Miriam Cho's notary sheet.",
        "",
        "EVAN (ON SCREEN)",
        f"Funny thing, Halek: I took Marcus's advice last night, called Diane after her hospital shift, and told her straight I paid a stupid internet bot to act aloof on Friday. She laughed for thirty seconds and agreed to tacos this Thursday. So no, I'm not hiding from some Miami shell company anymore. {sc('M', 'person_or_agent', 'npc_evan_prieto', 50, {'emotional': 'cold_stung_clarity -> resolute_unashamed_agency', 'social_relational': 'reconciles_honestly_with_diane_and_commits_publicly_to_miriam_cho_affidavit'}, 'Evan drops his embarrassment after honest dinner invite with Diane and commits publicly to the NY affidavit')}",
        "",
        "Evan signs the last page cleanly and holds it up to the lens beside two printed Discord screenshots.",
        "",
        "EVAN (ON SCREEN)",
        f"Signed, notarized at the UPS store on Dobson Road, and scanning straight to your lawyer Miriam right now. Plus two other guys from the Velvet Live Discord, an accountant out of Rochester and a logistics manager in Queens, saw your studio getting bot-bombed and want to sign affidavits too. Turns out nobody likes getting billed two hundred bucks a month by a fake ghost once they hear the breath seam. {sc('W', 'object', 'obj_velvet_live_receipts', 50, {'spatial_location': 'miriam_cho_ny_filing_queue', 'functional_or_digital_state': 'notarized_evan_prieto_affidavit_plus_two_new_york_discord_complainants_ready_for_ag_proffer'}, 'Evan delivers notarized affidavit plus two New York state subscriber witnesses strengthening Miriam NY AG case')}",
        "",
        "MARCUS (ON SCREEN)",
        "Keep your head down in New York, Roman. Twelve chairs are still warm down here, and we didn't fold for forty-five grand in November. Sure as hell aren't folding for Reddit bots in January.",
    ])
    b77 = {
        "turn_metadata": {
            "beat_id": 77,
            "scene_title": "Twelve Chairs Hold",
            "location_id": "loc_crown_heights_kitchen",
            "in_world_timestamp": "2027-01-12T21:10:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 | 4:10 PM EST (21:10 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h10m from Tuesday 11:00 AM EST (16:00 UTC) to 4:10 PM EST (21:10 UTC).",
            "why_cut_here": "Pays off both the real cost of Delgado's retaliation (two paused January waitlist deposits) and the quiet power of honest unscalable craft (Kyle & all 12 chairs hold; Evan reconciles honestly with Diane and delivers two New York state complainants!).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants honest Scottsdale damage numbers and clean informed consent from Evan; Evan wants his notarized signature and two NY Discord complainants weaponized cleanly against Biscayne.",
                    "what_if_they_fail": "If Phoenix fractures under bot smears, Roman's modest livelihood bleeds out while Delgado stalls Delaware discovery.",
                    "why_now": "Delgado's 3:00 PM bot-farm retaliation just hit Phoenix feeds while Miriam Cho needs New York consumer complainants to unlock Thursday's NY AG proffer window.",
                },
                "value_charge_flip": "Delgado's Phoenix smear: damaging (-2 waitlist deposits) -> backfires asymmetrically by uniting Evan and two NY Discord victims behind Miriam Cho's filing",
                "active_opposition_and_clock": "Biscayne's active Phoenix bot campaign; Delgado auditing Brickell vault logs right now (threatening Camila Duarte by Wednesday morning).",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Algorithmic smears can dent small local businesses overnight, yet genuine human trust (Kyle, Ray, Marcus, Evan calling Diane honestly) refuses to crack on command. SHOULD: Real New York complainants now give Miriam Cho live NY AG leverage.",
            "pressure_and_dilemma": "Close the laptop cleanly before Hannah walks in from West Twenty-Third Street so zero affidavits or Scottsdale names sit visible on her table, and brace for Wednesday's proffer crisis with Camila.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Velvet Live's social smear pauses two waitlist seats but triggers two NY Discord victims (Rochester & Queens) to step forward alongside Evan.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman closes the Scottsdale call strictly before Hannah gets home from Manhattan—carrying the smear completely alone.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Two New York complainants (Rochester & Queens) sit right inside Hannah's beat jurisdiction yet remain strictly behind Roman's legal wall.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Live NY state consumer-deception affidavits fall squarely under the FTC/NY AG scope exception to Biscayne's Schedule C waiver trap.",
                },
            ],
            "who_knows_what": {
                "npc_evan_prieto": {
                    "knows": ["Diane laughed and said yes to Thursday tacos after he told the plain truth", "Two NY Discord subscribers (Rochester & Queens) want to sign Miriam Cho's affidavits", "Delgado bot-bombed Roman's Scottsdale studio"],
                    "falsely_believes": ["Getting three sworn consumer affidavits to a New York lawyer will shut Velvet Live down cleanly this week"],
                    "hides": ["Quiet genuine warmth realizing honest clumsiness beat every line the $1,200 app ever sold him"],
                    "must_not_know": ["About Hannah Cole's Manhattan docket or Camila Duarte"],
                    "nested_tom": ["Evan believes Roman knows he signed with his real name because Roman warned him honestly first."],
                },
                "npc_marcus": {
                    "knows": ["Two waitlist deposits paused, all twelve active chairs held, and Kyle offered public support", "Ray Mendoza keeps the studio door open regardless"],
                    "falsely_believes": ["Roman is simply handling lawyers smoothly in Manhattan without personal strain"],
                    "hides": ["Fierce loyalty recalling their Beat 60 stand against Halvorsen"],
                    "must_not_know": ["About Hannah's Witness-Privilege Split or Camila Duarte's Brickell audit danger"],
                    "nested_tom": ["Marcus believes Roman needed to hear that the twelve chairs held solid before walking into Wednesday."],
                },
            },
            "cause_and_effect": "Beat 76 Delgado launches Phoenix bot smear -> Because twelve active chairs hold and Evan reconciles with Diane to deliver two NY state Discord victims, Miriam Cho gains live NY AG consumer-deception leverage under the scope exception of `trg_s2_synthetic_consent_trap` -> Fuels Wednesday's urgent proffer sprint with Camila Duarte.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evan_prieto",
                    "obvious_cliche_reaction": "Turn into a bitter vigilante obsessed purely with revenge.",
                    "original_chosen_reaction": "Casually report that telling Diane the plain, embarrassing truth over the phone earned a 30-second laugh and a real Thursday taco date—then sign his real name on the affidavit cleanly.",
                    "new_light_reframe": "Embodies the story's unspoken core theme (real agency and connection beat synthetic scarcity every time) in two effortless sentences.",
                    "voice_fingerprint_check": "Plain Arizona sincerity ('UPS store on Dobson Road', 'hospital shift', 'breath seam').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Evan got his Thursday taco date simply by telling the unvarnished truth lands warmer than any court victory.",
                    "whole_life_pressure": "Closing the laptop and wiping the butcher block before Hannah climbs the stairs at 6:30 PM; waiting for Miriam's word on Camila's NY AG slot.",
                    "sensory_perceptions": {
                        "sight": "Bright Phoenix sunlight on his laptop monitor contrasting sharply with gray Brooklyn rain outside the window.",
                        "hearing": "Marcus's steady Arizona bass and the hum of the Crown Heights radiator.",
                        "touch_and_kinesthetics": "Cool aluminum laptop lid closing cleanly.",
                        "smell": "Dry steam heat and faint chili oil lingering in the kitchen.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["Beat 1 watching Dennis bomb a memorized opener—now watching Evan win a real date by throwing away an AI script."],
                    "emotions": {
                        "surface_emotion": "grounded_accountable_steadiness",
                        "hidden_underlying_emotion": "quiet_fierce_gratitude_for_marcus_kyle_and_evan",
                    },
                    "needs": ["Keep Brooklyn calm tonight and meet Miriam and Camila tomorrow midday as Delgado's audit closes in"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp survival instinct sensing her Brickell Slack went unusually silent two hours ago.",
                    "whole_life_pressure": "Midtown hotel desk checkout looming; checking her encrypted drive backup twice.",
                    "sensory_perceptions": {
                        "sight": "Red 'Session Expired' prompt flickering on her Miami AWS console.",
                        "hearing": "Midtown hotel AC humming low.",
                        "touch_and_kinesthetics": "Cold hotel desk glass under her palms.",
                        "smell": "Clean hotel linen and cold coffee.",
                        "taste": "Dry mouth from zero lunch.",
                    },
                    "triggered_memories": ["Seeing Delgado's Delaware counsel once crush a departing marketing vendor with a $400k trade-secret suit."],
                    "emotions": {
                        "surface_emotion": "icy_operational_alert",
                        "hidden_underlying_emotion": "hard_realization_that_delgado_just_found_her_monday_vault_query",
                    },
                    "needs": ["Hedge her safety immediately—prepare both Miriam Cho's AG proffer and an anonymous encrypted backup ping to Pacific Monthly's investigative tip line"],
                    "intentions": "Send an encrypted anonymous metadata preview to Pacific Monthly's tip drop Wednesday morning as insurance before meeting Miriam and Roman at noon.",
                    "internal_monologue": "Session expired. Delgado pulled the Brickell audit logs. I am not walking into a $400k Delaware trade-secret trap with only one exit door—Pacific Monthly gets an anonymous preview tomorrow morning.",
                    "offscreen_activity": "Notices her Brickell AWS admin session flagged and prepares an anonymous encrypted metadata preview for Pacific Monthly's tip line as parallel insurance ahead of Wednesday's meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": s77},
        "player_handoff": {
            "active_dilemma": "Twelve chairs hold in Scottsdale and Evan just brought two New York Discord complainants to Miriam—while off-screen Delgado detected Camila's Brickell audit query and locked her out.",
            "prompt": "Time-skip to Wednesday, January 13 at 12:30 PM EST inside a busy Midtown diner off Sixth Avenue where Miriam Cho and Camila Duarte wait in a corner booth with a 5:00 PM Thursday Delaware clawback ultimatum sitting on the laminate.",
        },
    }
    beats.append((p77, b77))

    # =========================================================================
    # BEAT 78: Crisis — The Proffer Window
    # (Wed Jan 13, 2027, 12:30 PM EST / 17:30 UTC — Midtown Diner off Sixth Ave)
    # =========================================================================
    p78 = (
        "Time-skip twenty hours and twenty minutes to Wednesday, January 13 at 12:30 PM EST inside a loud Midtown diner off Sixth Avenue, where steaming ceramic mugs sit beside a printed Delaware trade-secret cease-and-desist letter Biscayne Signal Labs served on Camila Duarte at 10:15 AM after revoking every single Brickell login. "
        "Miriam Cho sits sharp beside Camila while sleet streaks the neon window outside, laying out the compressed clock: Biscayne gave Camila until 5:00 PM tomorrow, Thursday, to surrender her laptop and sign a non-disparagement gag or face a $400,000 breach claim. "
        "I keep my voice steady above the clatter of diner plates and look straight from Miriam to Camila: "
        "\"Let's keep every card face-up right now, because nobody in this booth has twenty-four hours to waste. "
        "Miriam, tell me whether the New York Attorney General Internet Bureau locked our proffer window at Twenty-Eight Liberty Street ahead of Delgado's five o'clock Thursday deadline. "
        "And Camila, tell me straight whether you brought the complete encrypted SHA-256 manifest, and whether you left any other trail outside this booth that Delgado or anyone else in Manhattan is about to trip over.\""
    )
    s78 = "\n".join([
        "INT. MIDTOWN DINER OFF SIXTH AVENUE - DAY",
        "",
        "Plates clatter past rain-streaked neon. MIRIAM CHO taps a Delaware trade-secret ultimatum flat beside CAMILA DUARTE's locked laptop sleeve.",
        "",
        "ROMAN",
        f"Let's keep every card face-up right now, because nobody in this booth has twenty-four hours to waste. Miriam, tell me whether the New York Attorney General Internet Bureau locked our proffer window at Twenty-Eight Liberty Street ahead of Delgado's five o'clock Thursday deadline. And Camila, tell me straight whether you brought the complete encrypted SHA-256 manifest, and whether you left any other trail outside this booth that Delgado or anyone else in Manhattan is about to trip over. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'midtown_diner_sixth_ave', 'emotional': 'grounded_accountable_steadiness -> sharp_compressed_urgency'}, 'Roman demands complete transparency inside the diner as Biscayne 5 PM Thursday deadline closes in')}",
        "",
        "MIRIAM CHO",
        f"Yes. Two p.m. sharp tomorrow, Thursday, Twenty-Eight Liberty Street, Internet Bureau Chief Marcus Levin, three hours ahead of Biscayne's five o'clock Delaware surrender demand. Evan Prieto's notarized affidavit plus those two New York Discord complainants unlocked the door. Once Ms. Duarte delivers the SHA-256 manifest inside that proffer room under written immunity, Biscayne's four-hundred-thousand-dollar gag threat turns into illegal witness obstruction. {sc('M', 'person_or_agent', 'npc_miriam_cho', 50, {'location': 'midtown_diner_sixth_ave', 'knowledge_gained': 'locked_thursday_2pm_ny_ag_proffer_window_at_28_liberty_street'}, 'Miriam secures Thursday 2 PM NY AG proffer window beating Biscayne 5 PM clawback ultimatum by three hours')}",
        "",
        "Camila meets Roman's eyes without blinking once, stirring her black coffee slowly.",
        "",
        "CAMILA DUARTE",
        f"The complete SHA-256 manifest and Wilmington metadata archive are sitting inside my leather tote, Mr. Halek. Including a second investor-deck tab I only decrypted at midnight that you and your lawyer haven't even read yet. And since you asked for cards face-up, here is mine: at nine-thirty this morning, ten minutes after Delgado killed my Brickell Slack, I dropped an anonymous encrypted metadata hash into Pacific Monthly's investigative tip line. {sc('M', 'person_or_agent', 'npc_camila_duarte', 75, {'location': 'midtown_diner_sixth_ave', 'emotional': 'cold_self_protective_clarity -> flinty_unapologetic_hedge', 'knowledge_gained': 'revoked_from_brickell_systems_served_400k_delaware_ultimatum_and_sent_anonymous_tip_to_pacific_monthly'}, 'Camila reveals she hedged her survival by dropping an anonymous encrypted tip to Pacific Monthly this morning')}",
        "",
        "Miriam's coffee mug stops halfway to her lip.",
        "",
        "MIRIAM CHO",
        f"You sent an encrypted file to West Twenty-Third Street before our AG proffer? Ms. Duarte, do you understand that if Biscayne's counsel traces that press leak before two p.m. tomorrow, they can file an emergency prior-restraint motion across both Manhattan and Delaware tonight? {sc('N', 'rule_or_effect', 'trg_s2_brooklyn_firewall_fracture', 75, {'activation_status': 'active -> firing', 'intensity_level': 'camila_anonymous_tip_to_pacific_monthly_places_roman_and_hannah_on_identical_unlogged_source_collision'}, 'Camila anonymous press tip collides directly with Hannah Manhattan docket activating maximum firewall danger', trigger_id='trg_s2_brooklyn_firewall_fracture', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "CAMILA DUARTE",
        "I understand insurance, Ms. Cho. If Biscayne's lawyers bury a quiet AG deal, a Manhattan magazine already holds the hash. I'll be at Twenty-Eight Liberty Street at one-fifty tomorrow. Just make sure nobody in your orbit leaks my name before I walk through the metal detectors.",
    ])
    b78 = {
        "turn_metadata": {
            "beat_id": 78,
            "scene_title": "The Proffer Window",
            "location_id": "loc_midtown_diner",
            "in_world_timestamp": "2027-01-13T17:30:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 12:30 PM EST (17:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 20 minutes",
            "calendar_check": "Advances monotonically +20h20m from Tuesday 4:10 PM EST (21:10 UTC) to Wednesday 12:30 PM EST (17:30 UTC).",
            "why_cut_here": "Compresses both the legal clock (2:00 PM Thursday NY AG proffer vs. 5:00 PM Delaware clawback) AND detonates a brilliant character-driven collision: Camila hedged her own survival by dropping an anonymous encrypted hash straight into Hannah's Pacific Monthly tip line!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam need Camila intact inside 28 Liberty Street at 2:00 PM Thursday; Camila wants bulletproof personal insurance and refuses to put all her survival eggs in one legal basket.",
                    "what_if_they_fail": "Biscayne's prior-restraint motion or a firewall breach destroys both the NY AG proffer AND Hannah's Manhattan lead story simultaneously.",
                    "why_now": "Delgado revoked Camila's Brickell access at 10:15 AM and served a 5:00 PM Thursday $400k clawback demand.",
                },
                "value_charge_flip": "Miriam's Thursday 2 PM proffer lock: relief -> slammed immediately into a two-front firewall crisis as Camila reveals her anonymous Pacific Monthly tip",
                "active_opposition_and_clock": "25.5 hours until Thursday 2:00 PM NY AG proffer; 28.5 hours until Biscayne's 5:00 PM Delaware clawback; Hannah already holding Camila's anonymous hash on West 23rd Street.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Camila's completely rational self-protective hedge just placed Roman and Hannah on top of the exact same live anonymous whistleblower twenty-four hours before Roman flies home to Phoenix. SHOULD: Roman must protect Hannah's byline even if it fractures their final Brooklyn evening.",
            "pressure_and_dilemma": "Roman is scheduled to meet Hannah outside the Franklin Avenue subway stop in six hours for his last evening in New York—knowing one accidental flicker of recognition about her morning tipster could get her pulled off PM-27-014.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Camila reveals a decrypted second investor-deck tab inside her tote that neither Roman nor Miriam has seen yet—setting up Beat 80's bombshell.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Reached breaking stress: both halves of the couple now orbit the identical whistleblower from opposite sides of Claire's glass wall.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Camila's anonymous Pacific Monthly drop creates direct source-overlap contamination risk the instant Roman sees Hannah tonight.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Thursday 2:00 PM proffer + incoming certified Nevada Exhibit 4-C will shatter Schedule C completely if Camila survives the next 25 hours.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["Delgado revoked her Brickell logins and served a $400k Delaware ultimatum due 5 PM Thursday", "She holds a decrypted investor-deck tab nobody else has seen yet", "She dropped an anonymous encrypted hash into Pacific Monthly's tip line at 9:30 AM"],
                    "falsely_believes": ["Her anonymous tip to Pacific Monthly is completely disconnected from Roman's personal life"],
                    "hides": ["The exact explosive contents of that second investor-deck tab until she stands safely outside 28 Liberty Street with Miriam"],
                    "must_not_know": ["That Roman is romantically involved with Pacific Monthly's lead reporter Hannah Cole"],
                    "nested_tom": ["Camila believes Miriam Cho is furious solely about legal prior-restraint optics, not personal conflict."],
                },
                "npc_miriam_cho": {
                    "knows": ["NY AG Internet Bureau locked Thursday 2:00 PM at 28 Liberty Street", "Camila dropped an anonymous encrypted tip to Pacific Monthly at 9:30 AM", "Certified Nevada Exhibit 4-C arrives from Carson City tomorrow morning"],
                    "falsely_believes": ["Roman can keep his mouth shut effortlessly tonight without personal collateral damage"],
                    "hides": ["Real worry that Biscayne will rush a Delaware prior-restraint filing if West 23rd Street pings Wilmington for comment too early"],
                    "must_not_know": ["How acutely Camila's press tip is about to split Roman and Hannah tonight in Brooklyn"],
                    "nested_tom": ["Miriam believes Camila hedged with Pacific Monthly because she doesn't fully trust any single lawyer yet."],
                },
            },
            "cause_and_effect": "Beat 77 NY Discord complainants unlock the NY AG door -> Because Delgado locks Camila out and triggers her self-protective press hedge to Pacific Monthly, Roman and Hannah's Witness-Privilege Split hits critical mass six hours before they meet in Brooklyn -> Drives directly into Beat 79's painful split in the rain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Follow Roman's instructions blindly and panic when Delgado locks her out.",
                    "original_chosen_reaction": "Treat her survival like a systems architect—build redundancy by sending an anonymous encrypted hash to Pacific Monthly ten minutes after her Slack dies, unapologetically calling it 'insurance.'",
                    "new_light_reframe": "Turns a smart, autonomous NPC choice into the exact structural bomb that tests Roman and Hannah's bi-coastal bond.",
                    "voice_fingerprint_check": "Cool, unapologetic systems logic ('I understand insurance', 'walk through the metal detectors', 'decrypted at midnight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Instant cold clarity realizing the anonymous tip sitting on Hannah's desk right now is the woman stirring black coffee two feet across from him.",
                    "whole_life_pressure": "Meeting Hannah outside Franklin Avenue subway at 6:45 PM before his Thursday night flight back to Phoenix; deciding whether staying inside her apartment tonight puts her byline in mortal danger.",
                    "sensory_perceptions": {
                        "sight": "Red neon reflection shivering across wet Sixth Avenue glass and Camila's calm hands resting on her tote.",
                        "hearing": "Diner silverware clanking and Miriam's clipped legal warning.",
                        "touch_and_kinesthetics": "Warm heavy ceramic diner mug under his thumb.",
                        "smell": "Burnt drip coffee, grilled onions, and wet wool.",
                        "taste": "Sharp diner coffee.",
                    },
                    "triggered_memories": ["Beat 72 Hannah telling him calmly over moka-pot coffee: 'One off-record slip and Claire pulls my byline off the docket instantly.'"],
                    "emotions": {
                        "surface_emotion": "sharp_compressed_urgency",
                        "hidden_underlying_emotion": "heavy_ache_knowing_tonight_brooklyn_goodbye_just_turned_radioactive",
                    },
                    "needs": ["Protect Hannah's Manhattan lead desk cleanly tonight even at real personal cost, then get Camila safely through 28 Liberty Street at 2:00 PM tomorrow"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Litigator vigilance calculating how fast Biscayne's Wilmington counsel reacts when Pacific Monthly asks for comment.",
                    "whole_life_pressure": "Waiting on her clerk's certified Nevada Exhibit 4-C courier packet; prepping proffer letter for 28 Liberty Street.",
                    "sensory_perceptions": {
                        "sight": "Camila's completely unflinching eyes across the laminate booth.",
                        "hearing": "Rain drumming hard against the diner awning.",
                        "touch_and_kinesthetics": "Cool folder corners aligned flush against her forearm.",
                        "smell": "Coffee and wet pavement.",
                        "taste": "Plain hot tea.",
                    },
                    "triggered_memories": ["Watching a major NY AG tech fraud case nearly derail over a premature press comment request in 2022."],
                    "emotions": {
                        "surface_emotion": "sharp_contained_exasperation",
                        "hidden_underlying_emotion": "grudging_respect_for_camila_ice_cold_survival_instincts",
                    },
                    "needs": ["Keep Camila alive legally until 2:00 PM Thursday and review Exhibit 4-C the second it lands tomorrow morning"],
                    "intentions": "Walk Camila through the exact NY AG proffer agreement before leaving the booth.",
                    "internal_monologue": "She played insurance on me. Smart, reckless, and utterly unsentimental. Pray West Twenty-Third Street doesn't ping Wilmington before two o'clock tomorrow.",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Keeping that decrypted investor-deck tab locked inside her head until tomorrow because once she shares it, there is zero turning back.",
                    "whole_life_pressure": "Twenty-eight hours before Biscayne's 5:00 PM Delaware clawback deadline; booking an extra night at a different hotel under her middle name.",
                    "sensory_perceptions": {
                        "sight": "Roman's split-second stillness the moment she named Pacific Monthly.",
                        "hearing": "Diner door jingling in the January wind.",
                        "touch_and_kinesthetics": "Encrypted drive sitting heavy inside her tote zipper.",
                        "smell": "Black coffee and diner toast.",
                        "taste": "Bitter diner roast.",
                    },
                    "triggered_memories": ["Seeing the second investor-deck tab at midnight listing a Manhattan journalist's scraped podcast audio under 'Ghost Roster v2.1'."],
                    "emotions": {
                        "surface_emotion": "flinty_unapologetic_hedge",
                        "hidden_underlying_emotion": "sharp_curiosity_at_why_roman_went_dead_still_when_she_mentioned_pacific_monthly",
                    },
                    "needs": ["Reach 1:50 PM Thursday outside 28 Liberty Street safely and hand Miriam both the SHA-256 manifest and the Ghost Roster deck"],
                    "intentions": "Finish her coffee, switch Midtown hotels, and stay dark until 1:50 PM tomorrow.",
                    "internal_monologue": "Interesting. Halek barely blinked at Delgado's $400k threat, yet went granite-still the second I said Pacific Monthly. Doesn't matter—tomorrow at one-fifty they see page two of the Ghost Roster.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s78},
        "player_handoff": {
            "active_dilemma": "Camila Duarte just revealed she sent an anonymous encrypted metadata hash to Pacific Monthly at 9:30 AM—meaning you and Hannah are now orbiting the exact same whistleblower twenty-four hours before Thursday's 2:00 PM NY AG proffer.",
            "prompt": "Step into Wednesday 6:45 PM EST outside the Franklin Avenue subway entrance in Crown Heights in freezing rain, carrying your packed canvas duffel to meet Hannah on your final evening in New York.",
        },
    }
    beats.append((p78, b78))

    # =========================================================================
    # BEAT 79: Pinch Point — The Split in the Rain
    # (Wed Jan 13, 2027, 6:45 PM EST / 23:45 UTC — Franklin Ave Subway, Freezing Rain)
    # (Friction Beat! Witness-Privilege Split bites painfully with zero fairytale shortcut!)
    # =========================================================================
    p79 = (
        "Six hours and fifteen minutes later at Wednesday 6:45 PM EST, freezing rain sheets sideways across Franklin Avenue as I stand beneath the dripping green awning outside the subway entrance with my already-packed canvas duffel slung over one shoulder, waiting as Hannah climbs the wet stairs holding a battered black umbrella and her leather work satchel. "
        "Before she even asks why I already packed my bag a full night early before Thursday's Phoenix flight, I see the alert tension in her posture, and I know without either of us breaking a single word of the firewall that an anonymous encrypted tip hit her West Twenty-Third Street desk this morning. "
        "I step out from the crowd into the wet yellow streetlight, set my duffel upright beside my boot, and give her the hard, unvarnished truth cleanly: "
        "\"Before you say one word about your afternoon on West Twenty-Third Street, stop and listen to me, Hannah. "
        "I packed my duffel at four o'clock and booked a ninety-dollar room down by Chambers Street for tonight so I am not sleeping under your roof ahead of tomorrow afternoon. "
        "Do not tell me who pinged your desk this morning, and I am not telling you who I sat across from at lunch, because if Claire ever audits our calendar against tomorrow's filings, one night under the same roof could cost you PM-27-014.\""
    )
    s79 = "\n".join([
        "EXT. FRANKLIN AVENUE SUBWAY ENTRANCE, BROOKLYN - NIGHT",
        "",
        "Freezing rain slashes past streetlights. HANNAH stops under the green awning, eyeing Roman's packed duffel.",
        "",
        "ROMAN",
        f"Before you say one word about your afternoon on West Twenty-Third Street, stop and listen to me, Hannah. I packed my duffel at four o'clock and booked a ninety-dollar room down by Chambers Street for tonight so I am not sleeping under your roof ahead of tomorrow afternoon. Do not tell me who pinged your desk this morning, and I am not telling you who I sat across from at lunch, because if Claire ever audits our calendar against tomorrow's filings, one night under the same roof could cost you PM-27-014. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'franklin_ave_brooklyn_sidewalk', 'emotional': 'sharp_compressed_urgency -> stark_protective_resolve'}, 'Roman checks out of Hannah apartment early in freezing rain to shield her Manhattan byline from source-overlap contamination')}",
        "",
        "Hannah's umbrella dips, spilling cold rain between them.",
        "",
        "HANNAH",
        f"Wait. You packed your bag out of my apartment while I was on the 2 train and waited until Franklin Avenue in freezing sleet to tell me you're staying at a hotel? God, Roman, listen to how clean and surgical that sounds! Yes, an anonymous encrypted hash landed in our drop at nine-thirty, and yes, the second you said 'who I sat across from at lunch' my whole stomach dropped because I knew we were standing on the exact same wire. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'franklin_ave_brooklyn_sidewalk', 'emotional': 'razor_impartial_steel -> stung_hurt_exasperation'}, 'Hannah reacts with real hurt and human anger at being ambushed with a packed duffel in freezing rain')}",
        "",
        "Hannah steps half a pace closer under the awning.",
        "",
        "HANNAH",
        f"Do you have any idea how much it stings that you're right? You didn't even let me get mad at you for breaking our firewall, you just walked cleanly onto the far side of the glass wall with your duffel already zipped so I wouldn't have to ask you to leave. Four days ago we were locked inside that bedroom swearing three thousand miles wouldn't turn us into polite strangers, and tonight I can't even invite you upstairs to dry your coat. {sc('N', 'rule_or_effect', 'trg_s2_brooklyn_firewall_fracture', 75, {'activation_status': 'active -> firing', 'intensity_level': 'roman_moves_to_chambers_street_hotel_in_freezing_rain_leaving_raw_personal_chill_across_firewall'}, 'Witness-Privilege Split forces painful physical separation on Roman final night in New York', trigger_id='trg_s2_brooklyn_firewall_fracture', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "She meets his eyes steadily in the cold streetlamp mist.",
        "",
        "HANNAH",
        f"I am not asking you to drop your lawyer, Roman, and I am not dropping PM-27-014. Take the downtown train to Chambers Street. Text me from the airport gate tomorrow night strictly when you're airborne back to Phoenix, and nothing about tomorrow afternoon until we're both legally clear. Go before you freeze out here. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'stung_hurt_exasperation -> aching_resolute_distance', 'social_relational': 'accepts_painful_hotel_separation_to_protect_both_crafts_without_pretending_it_does_not_hurt'}, 'Hannah refuses false sweetness and sends Roman downtown into the rain to guard both their lives')}",
    ])
    b79 = {
        "turn_metadata": {
            "beat_id": 79,
            "scene_title": "The Split in the Rain",
            "location_id": "loc_franklin_ave_subway",
            "in_world_timestamp": "2027-01-13T23:45:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 6:45 PM EST (23:45 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 15 minutes",
            "calendar_check": "Advances monotonically +6h15m from Wednesday 12:30 PM EST (17:30 UTC) to 6:45 PM EST (23:45 UTC).",
            "why_cut_here": "Pays off `trg_s2_brooklyn_firewall_fracture` with wrenching, grounded HBO emotional truth—no polite hug, no fairytale shortcut: Roman protects Hannah's desk by checking out early, and Hannah lets the sting show honestly in freezing rain.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to protect Hannah's Manhattan lead byline cleanly without asking her to choose; Hannah wants real warmth on their last night yet knows grimly that he is right.",
                    "what_if_they_fail": "Staying upstairs together tonight hands Claire Bennett a lethal conflict-of-interest audit trail linking PM-27-014 directly to tomorrow's NY AG proffer.",
                    "why_now": "Sixteen hours before Camila's 2:00 PM proffer at 28 Liberty Street, with Hannah already holding Camila's anonymous 9:30 AM tip on West 23rd Street.",
                },
                "value_charge_flip": "bi-coastal intimacy: earned warmth (Beat 71) -> fractured sharply into aching wet-sidewalk separation as both protect their craft",
                "active_opposition_and_clock": "19 hours until Thursday 2:00 PM NY AG proffer; Pacific Monthly preparing to request Delaware comment on Camila's anonymous hash.",
                "someone_behaves_badly": "Hannah lashes out with raw, human resentment at how 'clean and surgical' Roman made leaving her apartment in freezing rain—refusing to swallow her hurt behind polite ethics language.",
            },
            "core_problem": "IS: Doing the ethically right thing to save your partner's career can still feel brutally cold on a wet Brooklyn sidewalk. SHOULD: Neither adult lies about how much it hurts, nor asks the other to shrink.",
            "pressure_and_dilemma": "Step onto the downtown train alone to Chambers Street carrying the weight of her hurt, and walk into 28 Liberty Street at 1:50 PM tomorrow knowing both Nevada Exhibit 4-C and Camila's hidden investor-deck tab are about to detonate.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto"],
                    "interaction_or_collision": "Biscayne's synthetic funnel has now physically split Roman and Hannah onto opposite ends of the subway line.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Tested to its absolute limit: both keep brutal honesty ('how much it stings') without breaking their craft invariant.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Peaks in full emotional force as Roman vacates Crown Heights for a $90 Chambers Street hotel room to prevent calendar audit contamination.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Everything now rides on tomorrow's 1:50 PM arrival at 28 Liberty Street and Miriam's certified Nevada Exhibit 4-C packet.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["An anonymous encrypted metadata hash landed in Pacific Monthly's drop at 9:30 AM", "Roman vacated her apartment early for a Chambers Street hotel strictly to shield her byline", "Neither named a single source or fact across the wall"],
                    "falsely_believes": ["Her own name is nowhere inside Biscayne Signal Labs' investor materials—she thinks she is purely an objective reporter on PM-27-014"],
                    "hides": ["Fierce burning hurt walking back up her cold Crown Heights stairs alone after four days that started so warm"],
                    "must_not_know": ["Camila Duarte's identity, Thursday's 2:00 PM NY AG proffer, or that Biscayne already scraped 40 hours of Hannah's own public audio"],
                    "nested_tom": ["Hannah believes Roman knows she pushed him toward the downtown train only because she cannot afford to break in front of him on Franklin Avenue."],
                },
            },
            "cause_and_effect": "Beat 78 Camila's anonymous press tip -> Because Roman refuses to risk Claire auditing his calendar against tomorrow's proffer, he packs out early and absorbs Hannah's real hurt in the rain -> Sets up maximum personal and professional shock when Beat 80 reveals Biscayne targeted Hannah's own voice too.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Applaud Roman's noble sacrifice with tearful gratitude or collapse into a dramatic breakup.",
                    "original_chosen_reaction": "Resent how 'clean and surgical' he made leaving her apartment in sleet, confess aloud how badly it stings that he is right, and send him onto the downtown train with fierce dignity.",
                    "new_light_reframe": "Makes the human cost of integrity ache like real life instead of a noble speech.",
                    "voice_fingerprint_check": "Pure Brooklyn/Manhattan Cole sharpness ('on the 2 train', 'clean and surgical', 'dry your coat', 'strictly when you're airborne').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feeling the sharp, honest sting of standing six feet from the woman he loves in freezing sleet and refusing to offer a comforting lie.",
                    "whole_life_pressure": "Ninety-dollar room near Chambers Street; 1:50 PM Thursday rendezvous outside 28 Liberty Street; 7:30 PM JFK flight back to Phoenix.",
                    "sensory_perceptions": {
                        "sight": "Freezing rain running off Hannah's black umbrella onto the cracked subway concrete and the dark shadow of her leather satchel.",
                        "hearing": "Rumble of the downtown 2 train vibrating beneath the metal sidewalk grate.",
                        "touch_and_kinesthetics": "Wet canvas duffel strap heavy and cold against his left shoulder.",
                        "smell": "Cold asphalt, diesel exhaust, and wet wool.",
                        "taste": "Freezing rain mist.",
                    },
                    "triggered_memories": ["Beat 57 standing curbside at Sky Harbor realizing love across real careers never comes cheap."],
                    "emotions": {
                        "surface_emotion": "stark_protective_resolve",
                        "hidden_underlying_emotion": "raw_quiet_ache_turning_down_the_subway_stairs_alone",
                    },
                    "needs": ["Take the downtown train to Chambers Street cleanly and meet Miriam and Camila outside 28 Liberty Street at 1:50 PM sharp"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Grief over losing their final Brooklyn night colliding head-on with fierce pride that neither of them cheated the line.",
                    "whole_life_pressure": "Drafting the formal Delaware comment inquiry for Claire Bennett's 9:00 AM review; walking back into a quiet apartment with unpacked boxes.",
                    "sensory_perceptions": {
                        "sight": "Roman's broad charcoal shoulders turning toward the glowing green subway globe.",
                        "hearing": "Rain drumming loud against tight umbrella nylon.",
                        "touch_and_kinesthetics": "Cold umbrella handle gripped hard inside her gloved palm.",
                        "smell": "Wet concrete and cold city sleet.",
                        "taste": "Cold January air.",
                    },
                    "triggered_memories": ["Beat 71 nine days ago—no, five nights ago—his thumb warm along her jaw while the radiator clicked off."],
                    "emotions": {
                        "surface_emotion": "aching_resolute_distance",
                        "hidden_underlying_emotion": "deep_stubborn_love_terrified_that_distance_and_firewalls_will_keep_widening",
                    },
                    "needs": ["Walk home cleanly, write tomorrow's Delaware comment memo, and survive until both sides clear legal daylight"],
                    "intentions": "Turn up Franklin Avenue toward her walk-up the moment he steps down the subway stairs.",
                    "internal_monologue": "Of course he's right. That's the worst part. Walk home, Cole, and blow Biscayne's Wilmington shell wide open tomorrow morning.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s79},
        "player_handoff": {
            "active_dilemma": "You left Crown Heights in freezing rain to shield Hannah's byline; now it is Thursday, January 14 at 1:50 PM EST—ten minutes before Camila Duarte's NY AG proffer at 28 Liberty Street and three hours before Biscayne's 5:00 PM Delaware clawback deadline.",
            "prompt": "Step into Beat 80—the Season 2 Act I Cliffhanger—inside the marble lobby of 28 Liberty Street beside Miriam Cho and Camila Duarte as both the newly unsealed Nevada Exhibit 4-C packet and Camila's decrypted page two of the Ghost Roster deck hit the glass simultaneously.",
        },
    }
    beats.append((p79, b79))

    # =========================================================================
    # BEAT 80: Season 2 Act I Cliffhanger — The Second Signature
    # (Thu Jan 14, 2027, 1:50 PM EST / 18:50 UTC — Lobby of 28 Liberty St, NY AG Bureau)
    # =========================================================================
    p80 = (
        "Time-skip nineteen hours and five minutes to Thursday, January 14 at 1:50 PM EST inside the towering marble lobby outside the New York Attorney General Internet Bureau at Twenty-Eight Liberty Street, ten minutes before Camila Duarte's 2:00 PM proffer slot and three hours ahead of Biscayne's 5:00 PM Delaware clawback ultimatum. "
        "Miriam Cho stands beside the glass security turnstiles tearing open the newly arrived certified courier packet from Nevada Gaming Control (Exhibit 4-C from Valeria's public index), while Camila Duarte holds her encrypted drive steady beside a folded printout of her decrypted investor-deck tab. "
        "I check the clock above the elevators, keep my tone crisp and low beside the marble pillar, and look squarely at both women: "
        "\"Ten minutes until Marcus Levin's glass doors open, and three hours before Wilmington tries to bury Camila under a four-hundred-thousand-dollar injunction. "
        "Miriam, read me the exact signing header off certified Nevada Exhibit Four-C right now, who actually forged my name at three-fourteen in the morning? "
        "And Camila, open page two of that investor deck before we step past security, because I want zero surprises once the Attorney General turns the tape on.\""
    )
    s80 = "\n".join([
        "INT. 28 LIBERTY STREET LOBBY, MANHATTAN - AFTERNOON",
        "",
        "MIRIAM CHO tears open a certified Nevada courier packet beside NY AG turnstiles while CAMILA DUARTE unfolds a printed manifest.",
        "",
        "ROMAN",
        f"Ten minutes until Marcus Levin's glass doors open, and three hours before Wilmington tries to bury Camila under a four-hundred-thousand-dollar injunction. Miriam, read me the exact signing header off certified Nevada Exhibit Four-C right now, who actually forged my name at three-fourteen in the morning? And Camila, open page two of that investor deck before we step past security, because I want zero surprises once the Attorney General turns the tape on. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'ny_ag_28_liberty_lobby', 'emotional': 'stark_protective_resolve -> razor_pre_proffer_focus'}, 'Roman demands both certified Exhibit 4-C findings and Camila hidden deck tab ten minutes before proffer')}",
        "",
        "MIRIAM CHO",
        f"Hold on, Mr. Halek. Look at the DocuSign escrow key on certified Exhibit Four-C. That three-fourteen a.m. signature didn't come off Victor Delgado's Miami laptop at all. It was executed through a Wilmington registered-agent escrow key belonging to your old Scottsdale adversary Bradford Keene's Delaware formation firm, and countersigned by Biscayne Holdings' silent Miami equity chair, Rafael Solis of Coral Gables Hospitality Ventures, who backs five Vegas and Brickell hotel groups. {sc('W', 'object', 'obj_rio_av_exhibit_4c', 75, {'spatial_location': 'ny_ag_28_liberty_lobby', 'functional_or_digital_state': 'certified_exhibit_4c_proves_314am_schedule_c_forged_via_bradford_keene_delaware_escrow_key_countersigned_by_miami_equity_chair_rafael_solis'}, 'Certified Exhibit 4-C shatters Schedule C while exposing Bradford Keene Delaware agent and Miami equity chair Rafael Solis')}",
        "",
        "Camila holds her printed manifest page flat against the marble.",
        "",
        "CAMILA DUARTE",
        f"That explains page two of Solis's Series A deck, Ms. Cho. Velvet Live isn't just cloning Mr. Halek anymore. Look at 'Ghost Roster Beta Two-Point-One.' Solis's team cloned six former Vegas coaches, and last month they scraped forty hours of public podcast and panel audio to train an unlicensed female dating-perspective responder under a sister shell. Read line four on that target table, Mr. Halek: Hannah Cole. {sc('N', 'rule_or_effect', 'trg_s2_ai_voice_clone_funnel', 100, {'activation_status': 'active -> firing', 'intensity_level': 'ghost_roster_v2_1_reveals_biscayne_scraped_40_hours_of_hannah_cole_audio_for_sister_clone_app'}, 'Camila manifest reveals Biscayne Ghost Roster v2.1 scraped 40 hours of Hannah Cole public audio', trigger_id='trg_s2_ai_voice_clone_funnel', targets=['pc_roman', 'npc_hannah', 'npc_delgado', 'npc_dennis', 'npc_evan_prieto', 'npc_camila_duarte'])}",
        "",
        "Roman's phone chimes once. Miriam glances down at the glowing screen.",
        "",
        "MIRIAM CHO",
        f"Jesus, Mr. Halek, read that text from Ms. Cole aloud: 'Biscayne just served Claire a Delaware emergency prior-restraint motion on Docket PM-27-014. Stay on your side of the wall, Roman. Something bigger just moved.' If Coral Gables Hospitality Ventures scraped your reporter's own voice while trying to gag her magazine in Delaware, Claire Bennett's firewall just collided head-on with a federal impersonation target! {sc('N', 'rule_or_effect', 'trg_s2_synthetic_consent_trap', 50, {'activation_status': 'active -> firing', 'intensity_level': 'exhibit_4c_exposes_keene_solis_escrow_forgery_while_delaware_fires_prior_restraint_at_pacific_monthly'}, 'Exhibit 4-C shatters Schedule C waiver validity right as Biscayne escalates with a prior-restraint strike', trigger_id='trg_s2_synthetic_consent_trap', targets=['pc_roman', 'npc_miriam_cho', 'npc_delgado', 'npc_camila_duarte'])}",
        "",
        "CAMILA DUARTE",
        "One-fifty-eight, Ms. Cho. Levin's clerk just waved us to the glass doors. Do we walk straight into the Attorney General's office with both pages right now so official counsel hits Delaware first, or do you risk calling West Twenty-Third Street?",
        "",
        "CUT TO BLACK.",
    ])
    b80 = {
        "turn_metadata": {
            "beat_id": 80,
            "scene_title": "The Second Signature",
            "location_id": "loc_ny_ag_28_liberty",
            "in_world_timestamp": "2027-01-14T18:50:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 1:50 PM EST (18:50 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 5 minutes",
            "calendar_check": "Advances monotonically +19h05m from Wednesday 6:45 PM EST (23:45 UTC) to Thursday 1:50 PM EST (18:50 UTC).",
            "why_cut_here": "Delivers a razor-sharp, completely grounded HBO Season 2 Act I cliffhanger uniting Season 1's Bradford Keene thread, Miami equity chair Rafael Solis, Biscayne's Ghost Roster scraping 40 hours of Hannah Cole's own voice, and Biscayne's emergency Delaware prior-restraint strike on Claire Bennett—two minutes before 28 Liberty Street's doors open.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Miriam, and Camila must step into 28 Liberty Street at 2:00 PM sharp to beat Biscayne's 5:00 PM Delaware clawback—just as Hannah becomes both a targeted impersonation victim AND the subject of a Delaware prior-restraint emergency motion.",
                    "what_if_they_fail": "Biscayne's prior-restraint motion chills Pacific Monthly's reporting while Solis scales Ghost Roster v2.1 using Hannah's own scraped audio; breaching the firewall recklessly gets Hannah recused at the exact hour she becomes a victim herself.",
                    "why_now": "1:58 PM EST—two minutes until the NY AG proffer room opens and three hours until Camila's $400k Delaware deadline.",
                },
                "value_charge_flip": "local voice-clone legal fight: personal -> blown wide open into an institutional hospitality-tech conspiracy targeting both Roman and Hannah as Claire faces Delaware prior restraint",
                "active_opposition_and_clock": "2 minutes to NY AG proffer doors; 3 hours to Biscayne's 5:00 PM Delaware clawback; emergency Delaware prior-restraint motion just served on Pacific Monthly Docket PM-27-014.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Biscayne's silent equity chair Rafael Solis used Bradford Keene's Delaware escrow key to forge Schedule C, served Pacific Monthly with emergency prior restraint, AND scraped 40 hours of Hannah Cole's own voice for Ghost Roster v2.1. SHOULD: Decide in two minutes how to wield both pages inside 28 Liberty Street without wrecking Hannah's firewall or leaving her blind.",
            "pressure_and_dilemma": "SEASON 2 ACT I CLIFFHANGER: Walk straight into Marcus Levin's 2:00 PM NY AG proffer with both certified Exhibit 4-C and Camila's Ghost Roster manifest (legally forcing NY AG notice to Pacific Monthly counsel Arthur Glick through official channels), OR pause to warn West Twenty-Third Street directly and risk tripping `trg_s2_brooklyn_firewall_fracture`.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_evan_prieto", "npc_camila_duarte"],
                    "interaction_or_collision": "Expands cleanly from Velvet Live into Rafael Solis's Ghost Roster v2.1 targeting six former coaches plus 40 hours of Hannah Cole's own public audio.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah's text explicitly holds the wall ('Stay on your side of the wall, Roman') even as prior restraint hits West 23rd Street.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Faces an explosive Season 2 Act II paradox: if Hannah herself is a targeted voice-clone victim on line four of Solis's deck, Claire Bennett's conflict rule collides with Hannah's own legal standing.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Certified Exhibit 4-C exposes Bradford Keene's Delaware escrow key + Rafael Solis's countersignature—shattering Schedule C's legitimacy right as Biscayne escalates via prior restraint.",
                },
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["Certified Exhibit 4-C proves the 3:14 AM Schedule C signature ran through Bradford Keene's Wilmington escrow key and Miami equity chair Rafael Solis", "Camila's Ghost Roster v2.1 deck lists 40 hours of Hannah Cole's scraped public audio", "Biscayne just served Pacific Monthly with an emergency Delaware prior-restraint motion"],
                    "falsely_believes": ["This is strictly a legal jurisdiction collision—she doesn't fully know how close Roman and Hannah were five nights ago in Brooklyn"],
                    "hides": ["Fierce former-prosecutor adrenaline realizing Coral Gables Hospitality Ventures just handed the NY AG a blockbuster consumer-fraud and First Amendment racket"],
                    "must_not_know": ["Private personal details of Roman and Hannah's Brooklyn weekend"],
                    "nested_tom": ["Miriam believes Roman has sixty seconds to choose whether official AG notification routes cleanly to Arthur Glick without breaking Claire's wall."],
                },
                "npc_camila_duarte": {
                    "knows": ["Rafael Solis countersigned the forged Schedule C and approved Ghost Roster v2.1 scraping Hannah Cole's audio", "Marcus Levin's clerk just waved them to the 2:00 PM proffer glass doors"],
                    "falsely_believes": ["Walking straight into 28 Liberty Street cleanly protects her before Biscayne's 5:00 PM Delaware clawback"],
                    "hides": ["Quiet vindication watching Miriam's jaw tighten at the sight of Rafael Solis's name on Exhibit 4-C"],
                    "must_not_know": ["About Dante Morales's full Season 1 history with Bradford Keene"],
                    "nested_tom": ["Camila believes Roman finally understands why she waited until the marble lobby to show him line four."],
                },
                "npc_hannah": {
                    "knows": ["Biscayne just served Claire Bennett and Arthur Glick with an emergency Delaware prior-restraint motion on Docket PM-27-014", "She warned Roman strictly on-record to stay on his side of the wall"],
                    "falsely_believes": ["She is solely an investigative journalist fighting a corporate prior-restraint bluff—completely unaware Solis's Ghost Roster v2.1 scraped 40 hours of her own voice"],
                    "hides": ["Sharp electric focus standing beside Claire and Arthur Glick on West Twenty-Third Street"],
                    "must_not_know": ["About Bradford Keene's escrow key, Rafael Solis, Camila's 2:00 PM proffer, or line four of Ghost Roster v2.1"],
                    "nested_tom": ["Hannah believes Roman is heading toward JFK this evening unaware that Biscayne just escalated against Pacific Monthly."],
                },
            },
            "cause_and_effect": "Beat 79 painful Brooklyn separation -> Because Valeria's certified Nevada Exhibit 4-C exposes Bradford Keene's Delaware escrow key and Coral Gables equity chair Rafael Solis at the exact second Camila reveals Hannah Cole on line four of Ghost Roster v2.1 and Claire is hit with Delaware prior restraint -> END OF SEASON 2 ACT I (Chunk 07 Cliffhanger launching Chunk 08, Beats 81-96).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Gasp melodramatically and urge Roman to call Hannah immediately regardless of ethics.",
                    "original_chosen_reaction": "Read the Wilmington escrow key and Rafael Solis's hospitality fund cleanly off certified Exhibit 4-C, clock the federal impersonation collision instantly, and leave the tactical call crisp at 1:58 PM.",
                    "new_light_reframe": "Elevates Season 2 from a one-off app scam into an authentic corporate-hospitality, IP, and First Amendment thriller without losing grounded realism.",
                    "voice_fingerprint_check": "Sharp prosecutor cadence ('Wilmington registered-agent escrow key', 'Coral Gables Hospitality Ventures', 'federal impersonation target').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Bradford Keene's Delaware agent, Rafael Solis's five hotel groups, AND Hannah Cole's name on line four locks every piece of Season 1 and Season 2 into crystal clarity.",
                    "whole_life_pressure": "Two minutes before 2:00 PM NY AG proffer doors; 7:30 PM return flight to Phoenix (now almost certainly needing rebooking); Claire under Delaware prior-restraint fire.",
                    "sensory_perceptions": {
                        "sight": "Hannah's name printed crisp on line four of Camila's manifest beside her glowing text on his phone screen against dark Manhattan marble.",
                        "hearing": "Turnstile buzzer clicking at 28 Liberty Street and Miriam's taut question.",
                        "touch_and_kinesthetics": "Cold phone casing gripped steady in his open ringless left hand.",
                        "smell": "Cold marble lobby air and rain blowing through revolving doors.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 51 watching Bradford Keene panic in Old Town Scottsdale—realizing Keene's Delaware formation shell was already wiring Biscayne's paper back in 2023."],
                    "emotions": {
                        "surface_emotion": "razor_pre_proffer_focus",
                        "hidden_underlying_emotion": "icy_protective_fury_seeing_solis_scrape_hannah_own_voice_while_trying_to_gag_her_magazine",
                    },
                    "needs": ["Enter 28 Liberty Street cleanly at 2:00 PM with both pages so NY AG counsel—not a firewall leak—hits Solis, Keene's shell, and Delaware's prior-restraint motion simultaneously"],
                    "intentions": "Awaiting Season 2 Act II (Chunk 08 — Beats 81-96).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former NY AG deputy instincts firing at full pitch seeing both forgery proof and a live prior-restraint strike converge at 1:58 PM.",
                    "whole_life_pressure": "Marcus Levin's clerk holding the proffer glass door open; 5:00 PM Delaware clawback clock ticking.",
                    "sensory_perceptions": {
                        "sight": "Certified Nevada Gaming Control stamp gleaming under marble lobby track lights.",
                        "hearing": "The quiet tap of Levin's clerk signaling two minutes.",
                        "touch_and_kinesthetics": "Crisp certified courier paper folded tight in her fingers.",
                        "smell": "Paper, cold rain, and stone.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Leading her biggest consumer-fraud injunction from this exact 28 Liberty Street lobby four years ago."],
                    "emotions": {
                        "surface_emotion": "focused_litigator_adrenaline",
                        "hidden_underlying_emotion": "grim_satisfaction_that_rafael_solis_just_overplayed_his_hand_spectacularly",
                    },
                    "needs": ["Walk Camila Duarte cleanly past the turnstile at 2:00 PM sharp with both certified Exhibit 4-C and the Ghost Roster manifest"],
                    "intentions": "Wait for Roman's nod and step straight into Marcus Levin's proffer room.",
                    "internal_monologue": "Bradford Keene's Delaware agent, Rafael Solis's hospitality fund, and forty hours of Hannah Cole's own voice. Step through the glass doors, Mr. Halek—let's hand Marcus Levin the whole board.",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm right before crossing the point of no return—her encrypted drive is her armor.",
                    "whole_life_pressure": "Three hours and two minutes until Biscayne's 5:00 PM Delaware clawback deadline.",
                    "sensory_perceptions": {
                        "sight": "Roman reading Hannah's text right after reading Hannah's name on line four.",
                        "hearing": "Lobby echoes and turnstile hum.",
                        "touch_and_kinesthetics": "Cold steel thumb drive clasped cleanly inside her gloved palm.",
                        "smell": "Cold stone and wet winter wool.",
                        "taste": "Lingering black coffee.",
                    },
                    "triggered_memories": ["Deciding at midnight not to bury page two just to get an easier severance deal."],
                    "emotions": {
                        "surface_emotion": "cool_unflinching_readiness",
                        "hidden_underlying_emotion": "sharp_realization_that_hannah_cole_means_something_deeply_personal_to_roman_halek",
                    },
                    "needs": ["Sign written NY AG proffer immunity at 2:00 PM sharp and deliver both the SHA-256 manifest and Ghost Roster deck"],
                    "intentions": "Step through the glass doors beside Miriam Cho the second Roman decides.",
                    "internal_monologue": "So Hannah Cole isn't just a reporter to him. Good thing I didn't leave page two back in the hotel safe. One-fifty-eight—your move, Halek.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline of an emergency First Amendment prior-restraint fight sharpening every investigative instinct on West 23rd Street.",
                    "whole_life_pressure": "Arthur Glick drafting an emergency First Amendment opposition brief by 4:30 PM; Claire Bennett pacing behind glass.",
                    "sensory_perceptions": {
                        "sight": "Delaware Chancery emergency prior-restraint filing spread across Claire's desk.",
                        "hearing": "Arthur Glick barking into his speakerphone to local Wilmington counsel.",
                        "touch_and_kinesthetics": "Felt-tip pen tapping once against her legal pad.",
                        "smell": "Fresh printer toner and hot Earl Grey.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Beat 42 refusing to blink when Bradford Keene served his Maricopa Rule 45 subpoena—sensing the exact same playbook wearing a cleaner Delaware suit."],
                    "emotions": {
                        "surface_emotion": "razor_first_amendment_defiance",
                        "hidden_underlying_emotion": "quiet_hope_roman_stays_safe_on_his_side_of_the_wall",
                    },
                    "needs": ["Verify Camila's anonymous 9:30 AM metadata hash cleanly so Arthur Glick crushes Biscayne's prior-restraint motion in Delaware"],
                    "intentions": "Hold her side of the wall cleanly while preparing PM-27-014 for emergency legal verification.",
                    "internal_monologue": "Prior restraint in Delaware? They wouldn't swing that hard unless that anonymous 9:30 AM hash hit a nerve straight through the bone. Stay on your side of the wall, Roman.",
                    "offscreen_activity": "Works beside Claire Bennett and Arthur Glick on West Twenty-Third Street preparing an emergency First Amendment opposition to Biscayne's Delaware prior-restraint filing.",
                },
            ],
        },
        "screenplay_beat": {"script": s80},
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT I CLIFFHANGER: At 1:58 PM outside 28 Liberty Street, certified Exhibit 4-C exposes Bradford Keene's Delaware escrow key and Coral Gables hospitality chair Rafael Solis, Camila's Ghost Roster v2.1 reveals Biscayne scraped 40 hours of Hannah Cole's own voice, and Hannah texts that Biscayne just hit Claire Bennett with an emergency Delaware prior-restraint motion.",
            "prompt": "Season 2 Act II Launchpad (Chunk 08 — Beats 81-96): Two minutes before Marcus Levin's NY AG proffer doors lock, do you step straight inside with both pages so federal/state legal channels notify West Twenty-Third Street cleanly without breaking Hannah's firewall, or risk everything to warn her first?",
        },
    }
    beats.append((p80, b80))

    return beats


CHUNK_07_ARC_SUMMARY = {
    "chunk_index": 7,
    "beat_range": "65-80",
    "timespan": "2027-01-04T17:15:00Z -> 2027-01-14T18:50:00Z",
    "summary": (
        "Two weeks after Season 1, defrauded Mesa HVAC estimator Evan Prieto stormed Roman's solvent twelve-chair Scottsdale studio blasting Velvet Live's $199/month synthetic clone of Roman's 2024 Rio voice. "
        "San Jose engineer Dennis and Maya traced uncompressed 44.1 kHz hotel soundboard stems to Brickell architect Camila Duarte and a claimed '2023 Rio Master Promotional License,' while Claire Bennett opened Manhattan docket PM-27-014 across Roman and Hannah's bi-coastal firewall. "
        "After Valeria flagged public NGC-26-4092 Exhibit 4-C's 3:14 AM out-of-state DocuSign anomaly, Roman flew east for one unguarded Crown Heights night before Biscayne's Delaware Schedule C warning locked the Witness-Privilege Split and Manhattan litigator Miriam Cho diagnosed a $500,000 fee-shifting trap. "
        "Surviving an impartial on-record West 23rd St interrogation, Roman refused Victor Delgado's $18,000/month royalty, held twelve Phoenix chairs through bot smears with Evan's NY complainants, and vacated Hannah's walk-up in freezing rain when Camila hedged with an anonymous press tip—reaching 28 Liberty Street as certified Exhibit 4-C linked Bradford Keene's Delaware escrow key to Miami equity chair Rafael Solis, Camila revealed Ghost Roster v2.1 scraped 40 hours of Hannah's own audio, and Biscayne hit Pacific Monthly with Delaware prior restraint."
    ),
}


def build_chunk_07_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 2 Act I & Season 1->2 distant-callback multi-hop QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_valeria",
            "evidence_beats": [17, 50, 58, 69, 80],
            "question": "Trace how Season 1's Nevada Gaming Enforcement docket (`NGC-26-4092`) and Valeria's promoted compliance desk pay off across Season 2 Act I to crack Biscayne Holdings' Schedule C waiver in Beat 80.",
            "ground_truth": {
                "s1_origin": "Beat 17-58's ANX-ELV-04 investigation produced public docket NGC-26-4092 revoking Dante Morales's clearance and promoting Valeria to senior guest-relations compliance.",
                "beat_69_lawful_lead": "Honoring daylight ethics, Valeria refuses to email internal files illegally and gives Roman the public exhibit index (`NGC-26-4092`, Exhibit 4-C) revealing a 3:14 AM non-Nevada DocuSign anomaly.",
                "beat_80_payoff": "Miriam Cho's certified pull of Exhibit 4-C arrives outside 28 Liberty Street proving the 3:14 AM Schedule C signature ran through Bradford Keene's Wilmington escrow key and Miami equity chair Rafael Solis.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_gavin",
            "evidence_beats": [13, 63, 65, 77],
            "question": "How does Beat 13's unconditional $4,000 refund to Gavin echo through Beat 63, Beat 65, and Beat 77 during Victor Delgado's Phoenix bot-farm smear?",
            "ground_truth": {
                "beat_13_63": "Roman refunded Gavin $4,000 cleanly in Suite 1408, leading Gavin to refer his younger brother Kyle to Roman's January Scottsdale waitlist.",
                "beat_65_studio_test": "When Evan Prieto storms the studio blasting Roman's synthetic voice, Kyle stays calm on the patio citing Gavin's report that Roman never flinched in Vegas.",
                "beat_77_smear_resilience": "When Delgado's Reddit/Yelp bots pause two waitlist deposits, Kyle and all twelve active chairs hold firm, with Kyle offering to post his real workshop notes publicly.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_dennis",
            "evidence_beats": [1, 27, 61, 67],
            "question": "How do Dennis and Maya's Season 1 arcs feed directly into Beat 67's audio forensics against Biscayne Signal Labs?",
            "ground_truth": {
                "s1_foundation": "Dennis dropped Strip scripts, built a genuine relationship with audio-hardware engineer Maya in San Jose, and handed Roman the initial Biscayne whistleblower printout in Beat 61.",
                "beat_67_forensics": "Using strictly public artifacts plus Maya's preamp-engineer ear, they detect a 44.1 kHz high-pass shelf and 300 Hz room hum proving Velvet Live trained on uncompressed 2023 Rio hotel soundboard stems, and identify lead architect Camila Duarte via public PyTorch commits.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_2_trigger_chain",
            "target_entity": "trg_s2_synthetic_consent_trap",
            "evidence_beats": [67, 73, 75, 76, 78, 80],
            "question": "Explain the full mechanics, scope exceptions, and hard invariants of `trg_s2_synthetic_consent_trap` (The Rio Master-Rights Waiver Trap) and trace how Roman and Miriam Cho navigate it across Beats 73-80.",
            "ground_truth": {
                "trap_mechanics": "Biscayne's Wilmington counsel asserts a perpetual 2023 Rio 'Schedule C' license with a $500,000 Delaware Chancery fee-shifting clause blocking any hasty civil injunction.",
                "scope_exception": "Does not shield Biscayne from FTC or NY AG consumer-deception liability for posing an AI model as live human coaching, nor cover unlogged 2024 Rio voice memos.",
                "resolution_path": "Evan Prieto's notarized affidavit plus two NY Discord complainants unlock Thursday's 2:00 PM NY AG proffer under the consumer-deception exception, while Camila's SHA-256 manifest and certified Exhibit 4-C prove Wilmington forgery.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_2_trigger_chain",
            "target_entity": "trg_s2_brooklyn_firewall_fracture",
            "evidence_beats": [68, 70, 71, 72, 74, 78, 79, 80],
            "question": "Trace how `trg_s2_bicoastal_firewall_pact` tightens into `trg_s2_brooklyn_firewall_fracture` (The Witness-Privilege Split) and explain why Roman checks out of Hannah's Crown Heights apartment in Beat 79.",
            "ground_truth": {
                "escalation": "Claire opens Docket PM-27-014 (Beat 68) and logs Roman as a named material witness after Biscayne's Saturday Schedule C fax (Beat 72), requiring a formal recorded West 23rd St interrogation (Beat 74).",
                "collision_trigger": "In Beat 78, Camila Duarte reveals she hedged her legal risk by sending an anonymous encrypted hash straight to Pacific Monthly's tip line at 9:30 AM.",
                "beat_79_cost": "Realizing both of them now orbit the identical anonymous whistleblower, Roman packs out early to a Chambers Street hotel in freezing rain so Claire's calendar audit can never strip Hannah's lead byline.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "season_2_thematic_mirror",
            "target_entity": "pc_roman",
            "evidence_beats": [60, 66, 74, 76, 77],
            "question": "Compare Roman's Season 1 Beat 60 refusal ($45,000 Halvorsen luxury retreat) with his Season 2 Beat 76 refusal (Victor Delgado's 15% / $18,000-per-month passive royalty), including the immediate asymmetric costs he pays.",
            "ground_truth": {
                "s1_vs_s2_temptation": "Beat 60 offered $45k to resell redemption as Strip spectacle; Beat 76 escalates into effortless passive scale ($18k/month recurring) to legitimize cloning his own past self across 3,000 lonely subscribers.",
                "immediate_cost": "Rejecting Delgado and dropping the metadata anomaly triggers a Scottsdale Reddit/Yelp bot smear pausing two waitlist seats AND alerts Delgado to audit Brickell vault logs, locking Camila out of Biscayne systems within 24 hours.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "season_2_new_cast_arc",
            "target_entity": "npc_evan_prieto",
            "evidence_beats": [65, 66, 77],
            "question": "Trace defrauded Mesa HVAC estimator Evan Prieto's arc from Beat 65's studio confrontation to Beat 77's notarized NY affidavit.",
            "ground_truth": {
                "beat_65_66": "Furious over paying $1,797 to Velvet Live and blowing a Friday dinner with night-shift nurse Diane on a 2:14 AM bot message, Evan hears the missing breath seam live, exports his raw `.m4a` cache before disputing Chase, and makes Roman promise no quiet payout.",
                "beat_77_payoff": "After calling Diane honestly and earning a real Thursday taco date, Evan signs Miriam Cho's notarized NY consumer affidavit with his real name and recruits two New York Discord subscribers (Rochester & Queens) who unlock the NY AG proffer window.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 7:04d}",
            "category": "season_2_act_1_cliffhanger",
            "target_entity": "npc_camila_duarte",
            "evidence_beats": [75, 78, 80],
            "question": "Summarize the three convergent bombshells that detonate at 1:50 PM outside 28 Liberty Street in Beat 80 ('The Second Signature') to launch Season 2 Act II.",
            "ground_truth": {
                "bombshell_1_exhibit_4c": "Certified Nevada Exhibit 4-C proves the 3:14 AM Schedule C DocuSign signature ran through Bradford Keene's Wilmington formation agent escrow key and was countersigned by Coral Gables Hospitality Ventures chair Rafael Solis.",
                "bombshell_2_ghost_roster": "Camila's decrypted page two of Solis's Series A deck ('Ghost Roster Beta 2.1') reveals Biscayne cloned six former coaches AND scraped 40 hours of Hannah Cole's own public audio for a sister AI responder.",
                "bombshell_3_prior_restraint": "Hannah texts strictly on-record from West 23rd Street that Biscayne just served Claire Bennett an emergency Delaware prior-restraint motion on Docket PM-27-014.",
            },
        },
    ]


SEASON_2_ACT_1_HANDOFF_PREAMBLE = """# Season 2 Act I Settled Ledger & Act II Launchpad — Chunk 08 Handoff

> **Season 2 Act I Complete (`Beats 65–80`, `2027-01-04T17:15:00Z` -> `2027-01-14T18:50:00Z`)**
> *The Synthetic Voice* Act I concluded on Beat 80 (*"The Second Signature"*) at `1:50 PM EST` inside the marble lobby of the New York Attorney General Internet Bureau (28 Liberty Street), two minutes before Camila Duarte's proffer window opens and three hours before Biscayne's 5:00 PM Delaware clawback deadline.

## Season 2 Act I Verified Continuity State (Beats 65–80)
1. **Scottsdale & Phoenix Ground Truth:** Roman's modest 12-chair roastery studio ($275/head, Marcus + landlord Ray Mendoza, including Beat 13 Gavin's younger brother Kyle) held all 12 active chairs firm through Victor Delgado's Tuesday Reddit/Yelp bot-farm smear (losing 2 paused January waitlist deposits). Defrauded Mesa HVAC estimator **Evan Prieto (34)** reconciled honestly with night-shift nurse Diane, signed Miriam Cho's notarized NY consumer-fraud affidavit, and brought two NY Discord subscribers (Rochester & Queens) who unlocked the NY AG Internet Bureau proffer slot.
2. **Forensic & Legal Architecture:** San Jose engineer **Dennis** (with audio-hardware partner **Maya**) identified uncompressed 44.1 kHz hotel soundboard stems & a 300 Hz mic hum inside *Velvet Live*'s training signature and traced lead audio architect **Camila Duarte (33)**. Vegas senior compliance officer **Valeria** lawfully pointed Roman to public `NGC-26-4092` Exhibit 4-C. Lower Manhattan IP/consumer-protection litigator **Miriam Cho (41)** diagnosed Biscayne's $500,000 Delaware fee-shifting trap (`trg_s2_synthetic_consent_trap`), pulled certified Exhibit 4-C, and locked Thursday 2:00 PM NY AG proffer immunity with Internet Bureau Chief Marcus Levin.
3. **Bi-Coastal Relational Cost:** After one deeply grounded, phone-free Crown Heights weekend (Beat 71), Biscayne's Saturday Schedule C legal fax to Claire Bennett and Arthur Glick triggered `trg_s2_brooklyn_firewall_fracture`. Roman and Hannah survived an immaculate on-record interrogation in West 23rd St Conference Room B (Beat 74), before Camila's self-protective Wednesday morning anonymous tip to *Pacific Monthly* forced Roman to pack out early to a $90 Chambers Street hotel in freezing rain (Beat 79) to shield Hannah's lead byline.
4. **Beat 80 Act I Cliffhanger (Three Convergent Bombshells):**
   - **Certified Exhibit 4-C:** Proves the forged 3:14 AM Nov 19, 2023 Schedule C signature ran through **Bradford Keene's Delaware formation firm escrow key** and was countersigned by Biscayne Holdings' silent Miami equity chair **Rafael Solis** (*Coral Gables Hospitality Ventures*, backing five Vegas & Brickell hotel groups).
   - **Ghost Roster Beta v2.1:** Camila Duarte's decrypted Series A investor deck reveals Biscayne cloned six former Vegas coaches AND **scraped 40 hours of Hannah Cole's own public podcast & panel audio** to train an unlicensed AI female responder under a sister shell.
   - **Emergency Prior Restraint:** Hannah texts strictly on-record from West 23rd Street that Biscayne just served Claire Bennett an emergency Delaware prior-restraint motion on Docket `PM-27-014`.
5. **Active Conditional Triggers (`4` Live Triggers):**
   - `trg_s2_ai_voice_clone_funnel` (`active` / firing)
   - `trg_s2_bicoastal_firewall_pact` (`active` / firing)
   - `trg_s2_brooklyn_firewall_fracture` (`active` / firing — Witness-Privilege Split)
   - `trg_s2_synthetic_consent_trap` (`active` / firing — Rio Master-Rights Waiver Trap)

---

"""


def main() -> None:
    # Load reproducibly from Chunk 6 Season 1 Finale checkpoint (beat_count == 64).
    # Auto-rebuild via build_chunk_06.py if beat_count != 64 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 64:
            import build_chunk_06

            build_chunk_06.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_06

        build_chunk_06.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 64, f"Expected Chunk 6 checkpoint beat_count == 64, got {engine.beat_count}"

    beats = build_chunk_07_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 7 (Beats 65-80), got {len(beats)}"

    chunk7_visible_words = 0
    chunk7_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=65):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        clean_script, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        strict_dial = true_dialogue_ratio(clean_script)
        print(
            f"Beat {offset:02d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} "
            f"words={clean_words} val_dial={v.metrics['dialogue_ratio']:.3f} true_dial={strict_dial:.3f} "
            f"sc={v.metrics['inline_state_changes']} em={v.metrics['em_dashes']}"
        )
        if v.errors:
            for err in v.errors:
                print(f"  ERROR: {err}")
        if v.warnings:
            for warn in v.warnings:
                print(f"  WARN:  {warn}")
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} produced warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, (
            f"Beat {offset} visible word count {clean_words} outside required 350-500 range"
        )
        assert strict_dial >= 0.80, (
            f"Beat {offset} true dialogue ratio {strict_dial:.3f} below required 0.80"
        )
        assert "—" not in player_input and "—" not in clean_script, (
            f"Beat {offset} contains forbidden em-dash"
        )
        assert not re.search(r"\bPERMA\b", clean_script, re.IGNORECASE), (
            f"Beat {offset} names PERMA aloud"
        )

        rec = engine.apply_beat(player_input, beat_json)
        chunk7_visible_words += rec["visible_words"]
        chunk7_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 80, f"Expected 80 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 80, f"Expected 80 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 2 Act I chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_07_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 80 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_txt:
        fountain_txt = fountain_txt.replace("—", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    # Regenerate benchmark_qa.jsonl (auto + preserved Season 1 multi-hop + Season 2 Act I multi-hop/distant callbacks)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06

    s1_qa = build_chunk_06.build_season_1_multi_hop_qa(engine)
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s1_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_qa = build_chunk_07_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa = qa_info["total_qa_items"] + len(s1_qa) + len(s2_qa)

    # Generate chunk_08_handoff.md (Season 2 Act II Launchpad: Beats 81-96)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=8,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_08_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_ACT_1_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    expired_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "expired"
    ]

    summary = {
        "status": "CHUNK_07_SEASON_2_ACT_1_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk7_beats_added": 16,
        "chunk7_visible_words": chunk7_visible_words,
        "chunk7_words_with_notes": chunk7_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_season_2_triggers": active_triggers,
        "expired_season_1_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_season1_multihop": len(s1_qa),
        "benchmark_qa_chunk7_multihop": len(s2_qa),
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 07 (SEASON 2 ACT I) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()


