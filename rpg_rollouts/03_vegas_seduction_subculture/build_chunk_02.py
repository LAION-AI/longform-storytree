#!/usr/bin/env python3
"""Build & Validate Chunk 2 (Beats 9-16) of 'The Velvet Routine' (03_vegas_seduction_subculture).

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 1 checkpoint (beat_count == 8)
- Validates every beat (Beats 9-16) via validate_beat() asserting 0 errors, 0 warnings, and 350-500 clean words
- Applies all 8 sequential beats across W/M/N layers and conditional triggers (planting 2 new complex triggers)
- Saves updated world_state.json & beats.jsonl (16 cumulative beats)
- Exports FULL_SCREENPLAY.fountain (all 16 beats), benchmark_qa.jsonl, and chunk_03_handoff.md
"""

from __future__ import annotations

import json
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

OUT_DIR = REPO_ROOT / "rpg_rollouts" / "03_vegas_seduction_subculture"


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


def build_chunk_02_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 8 tightly connected (player_input, beat_json) turns for Chunk 2 (Beats 9-16)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 9: Progressive Complication — Terms on the Formica (Peppermint Diner)
    # =========================================================================
    p9 = (
        "I keep both hands flat on the Formica, refusing to flinch at Valeria's glare or touch the LLC printout, "
        "and lay down an explicit three-way visibility pact across the booth so every adult sets their own line: "
        "\"Nobody cancels ten o'clock, Valeria, and nobody makes Dennis a punchline, Hannah. Here are the terms: "
        "Dennis stays first-name-only with zero employer details. Valeria's casino stays off the page if her security desk tracks "
        "where Dante Morales booked Tarek's nine-thirty room. And Hannah gets uncensored access to both rooms tomorrow with zero coaching from me. "
        "Bad trade? Walk out now.\""
    )
    s9 = "\n".join([
        "INT. LATE-NIGHT VEGAS DINER - NIGHT",
        "",
        "Pink neon buzzes against rain-streaked glass. Roman keeps both palms flat on the Formica while Dennis, Valeria, and Hannah hold still around the booth.",
        "",
        "ROMAN",
        "Nobody cancels ten o'clock, Valeria, and nobody makes Dennis a punchline, Hannah. Here are the terms: Dennis stays first-name-only with zero employer details. Valeria's casino stays off the page if her security desk tracks where Dante Morales booked Tarek's nine-thirty room. And Hannah gets uncensored access to both rooms tomorrow with zero coaching from me. Bad trade? Walk out now.",
        "",
        "Valeria snaps the Nevada LLC printout out from beneath Hannah's coffee saucer.",
        "",
        "VALERIA",
        f"You don't broker my casino across a sticky diner table, Roman. If Dante put my lounge on an alumni blast without sign-off, compliance won't care about a reporter's promise. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'emotional': 'stunned_alarmed -> sharp_territorial_anger'}, 'Valeria seizes the LLC sheet to verify Dante Morales exposure')}",
        "",
        "Hannah tucks her press lanyard cleanly inside her tote and turns straight to Dennis.",
        "",
        "HANNAH",
        f"Look at me, Dennis. First name only, no employer, no San Jose details, nothing without your consent after tonight. Standard source protection at Pacific Monthly, not a favor to Roman. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'location': 'vegas_diner', 'emotional': 'committed_on_record -> steady_protective'}, 'Hannah affirms clean source protection directly to Dennis')}",
        "",
        "Dennis rubs his phone case against his thumb, staring straight across the Formica.",
        "",
        "DENNIS",
        "You laughed at me Friday night in front of strangers. Why should I trust your notebook when you already got your joke?",
        "",
        "HANNAH",
        f"I laughed at a fifteen-year-old forum opener I've read in four PDFs, Dennis, not at you. At noon today I sat two tables behind you at a coffee shop while you talked vintage audio amps for twelve minutes without a single trick. You looked like a real man who forgot he was being graded. That's the part I want on tape. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'panicked_loyal -> guarded_dignified', 'cognitive_beliefs': 'realizes_hannah_saw_his_real_coffee_shop_growth'}, 'Hannah replaces Dennis fear of mockery with witnessed respect')}",
        "",
        "Dennis exhales slowly and sets his phone face down beside the salt.",
        "",
        "DENNIS",
        f"First name only. No company name. And Roman, don't feed me lines tomorrow. If I sound awkward on tape, I'd rather sound awkward as myself than smooth like Tarek. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 75, {'name': 'The First-Name Glass Wall', 'targets': ['npc_hannah', 'npc_dennis', 'npc_valeria'], 'condition': 'Dennis stays on record under strict first-name-only zero-employer attribution, Valeria casino remains unnamed if her staff respects guest privacy, and Hannah receives uncensored access to both Sunday rooms; if Roman coaches Dennis lines, Dennis withdraws consent immediately; if Valeria uses security to intimidate Hannah, the casino returns to the lead paragraph.', 'exceptions': ['Does not shield Tarek Haddad or Dante Morales because they used Velvet and the lounge brand commercially without consent', 'Void immediately if Roman whispers scripted talking points to Dennis before or during recording'], 'hard_invariants': ['Hannah never trades editorial conclusions for access', 'Dennis refuses to be used as either a punchline or a PR prop'], 'intensity_driver': 'three_way_visibility_truce_armed', 'cooldown_or_timer_hours': 12.0, 'activation_status': 'active'}, 'Roman brokers an explicit three-way visibility and consent pact across the diner booth', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Valeria pockets the LLC printout without asking and points two fingers toward the parking lot.",
        "",
        "VALERIA",
        f"Cute truce. Doesn't keep me employed if New York changes the headline. My VIP back office, forty minutes. Alone. Convince me why I pull Dante's room instead of burying your whole weekend before sunrise. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'social_relational': 'demands_private_back_office_reckoning_with_roman'}, 'Valeria withholds her security leverage pending a private meeting')}",
        "",
        "Valeria pushes out through the jingling door. Hannah rests her chin on one knuckle, watching red taillights flare across the wet glass.",
        "",
        "HANNAH",
        f"She's going to offer you an easy exit in forty minutes, Roman. Ring's still in my pocket. Try not to come back wearing the velvet blazer. {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 25, {'activation_status': 'active -> firing', 'intensity_level': 'valeria_temptation_warning_issued'}, 'Hannah reminds Roman the silver ring toggle remains active before Valeria private meeting', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
    ])
    b9 = {
        "turn_metadata": {
            "beat_id": 9,
            "scene_title": "Terms on the Formica",
            "location_id": "loc_vegas_diner",
            "in_world_timestamp": "2026-10-24T23:55:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026 | 11:55 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances +3m monotonically from 23:52:00Z to 23:55:00Z; continuous inside Peppermint Diner booth.",
            "why_cut_here": "Cuts right after Dennis locks his dignity terms and Valeria walks out demanding a private forty-minute showdown in her casino office, leaving Hannah's pointed warning hanging in the neon booth.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants an explicit consent truce binding Dennis, Hannah, and Valeria; Dennis wants dignity without being turned into a joke; Valeria wants Roman alone away from the reporter to protect her casino floor.",
                    "what_if_they_fail": "Dennis walks out and stops trusting Roman, or Valeria refuses to track down Dante Morales's 9:30 AM pirate suite before morning.",
                    "why_now": "Tarek's counter-seminar opens in nine hours thirty-five minutes and nobody knows which hotel suite Dante booked.",
                },
                "value_charge_flip": "four-way panic: fractured -> razor-thin truce with a private test from Valeria",
                "active_opposition_and_clock": "9h 35m until Tarek's 9:30 AM coup seminar; Valeria demanding a private 12:40 AM back-office reckoning.",
                "someone_behaves_badly": "Valeria snatches Hannah's Nevada LLC filing off the diner table without asking and pockets it on her way out.",
            },
            "core_problem": "IS: Four competing survival interests are colliding over one booth table. SHOULD: Roman wants clean adult terms where no one has to lie or be exploited.",
            "pressure_and_dilemma": "Go meet Valeria alone knowing she will push him back toward his old transactional Vegas deals, OR blow off Valeria and walk blind into Tarek's 9:30 AM ambush without knowing the suite number.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis rejects scripted talking points outright, weakening Tarek's narrative that students only want canned armor.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Remains suppressed because Roman offered open, non-manipulative visibility rules without trying to flatter Hannah or hide Dennis.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Hannah explicitly reminds Roman that the ring stays in her coat pocket as he heads into a private room with Valeria.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Clock ticks down toward 9:30 AM; Valeria holds the only fast path to locating Dante Morales's rented suite.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Newly planted three-way pact: protects Dennis's real name and employer while barring Roman from coaching Dennis on tape.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Dennis consented under strict first-name-only zero-employer terms", "Valeria took the LLC sheet and summoned Roman to her VIP back office in 40 minutes", "Roman refused to cancel the 10 AM invite"],
                    "falsely_believes": ["Valeria may still persuade Roman to cut a quiet back-room deal tonight"],
                    "hides": ["She is genuinely impressed by how cleanly Roman protected Dennis's agency without begging her for a favor"],
                    "must_not_know": ["Which exact hotel suite Dante Morales booked for Tarek at 9:30 AM"],
                    "nested_tom": ["Hannah believes Valeria thinks she can pull Roman back into their old Rio dynamic once they are alone."],
                },
                "npc_dennis": {
                    "knows": ["Hannah witnessed his unscripted twelve-minute coffee shop conversation and respected it", "He has a binding first-name-only agreement with zero employer details"],
                    "falsely_believes": ["Valeria will probably help Roman locate the suite once she cools down"],
                    "hides": ["Quiet relief that he does not have to pretend to be someone else tomorrow"],
                    "must_not_know": ["Valeria is planning to pressure Roman into dropping Hannah tonight"],
                    "nested_tom": ["Dennis believes Hannah genuinely sees him as a real person now rather than a bad bar joke."],
                },
                "npc_valeria": {
                    "knows": ["Roman intentionally invited Hannah knowing she is a Pacific Monthly writer", "Tarek and Dante registered Apex Social LLC three days ago"],
                    "falsely_believes": ["Roman is still susceptible to their old high-roller Vegas chemistry once the journalist leaves the room"],
                    "hides": ["She already knows a concierge clerk at the Mirage Tower Annex who can pull Dante's room block in five minutes"],
                    "must_not_know": ["Hannah already made a backup photo of the Nevada LLC filing on her phone"],
                    "nested_tom": ["Valeria believes Roman thinks she is bluffing about shutting down his floor privileges."],
                },
                "npc_tarek": {
                    "knows": ["Five alumni plus Gavin have confirmed for 9:30 AM at Suite 1408"],
                    "falsely_believes": ["Roman has not seen the alumni email blast yet"],
                    "hides": ["He owes Dante Morales fifty percent of Sunday's $3,000 upsell pitch"],
                    "must_not_know": ["Dennis warned Roman", "Valeria is hunting Dante's suite reservation", "Hannah is a Pacific Monthly reporter"],
                    "nested_tom": ["Tarek believes Gavin's chargeback will panic Roman into offering him an instant 50/50 split tomorrow morning."],
                },
            },
            "cause_and_effect": "Beat 8 press exposure -> Because Roman refuses to fold and establishes clean adult terms (`trg_consent_alias_protocol`), Dennis regains his footing with Hannah -> Valeria confiscates the LLC sheet and forces a private midnight showdown in her VIP office before releasing Dante's suite intel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Immediately forgive Hannah and give a tearful speech about believing in himself.",
                    "original_chosen_reaction": "Confront Hannah bluntly about laughing at him at the bar, then accept her terms only with a firm warning to Roman not to script him tomorrow.",
                    "new_light_reframe": "Elevates Dennis into an autonomous adult setting boundaries with both his coach and the press.",
                    "voice_fingerprint_check": "Plainspoken, pragmatic engineer boundary-setting ('first name only', 'awkward as myself').",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Storm out swearing never to speak to Roman again.",
                    "original_chosen_reaction": "Snatch the Nevada filing like a floor boss seizing evidence and summon Roman to her turf alone in forty minutes.",
                    "new_light_reframe": "Reasserts Valeria's power and sets up the seductive transactional test in Beat 10.",
                    "voice_fingerprint_check": "Sharp casino-operations cadence ('syrup sticky table', 'compliance chief', 'burying your whole weekend').",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Argue with Valeria over the paper or promise to go easy on Roman.",
                    "original_chosen_reaction": "Ignore the paper grab entirely, ground Dennis with concrete observed detail from the coffee shop, and drop one wry warning to Roman about the velvet blazer.",
                    "new_light_reframe": "Shows Hannah's unshakeable poise and keeps the silver ring rule humming underneath.",
                    "voice_fingerprint_check": "Crisp literary-journalist specificity ('fifteen-year-old forum opener', 'vintage audio amps', 'velvet blazer').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Keeping both hands flat away from the props steadies his own old reflex to dominate a tense table with charm.",
                    "whole_life_pressure": "Forty minutes to reach Valeria's casino back office while running on four hours of sleep from Friday night.",
                    "sensory_perceptions": {
                        "sight": "Valeria's taillights flaring red across the wet parking lot; Dennis's shoulders finally dropping half an inch; Hannah's calm eyes over her mug.",
                        "hearing": "Diner brass door settling shut; refrigerator hum behind the pie case.",
                        "touch_and_kinesthetics": "Cool laminate table under his palms; faint crease on his bare ringless finger.",
                        "smell": "Burnt coffee, maple syrup, lingering rose perfume.",
                        "taste": "Bitter espresso residue.",
                    },
                    "triggered_memories": ["Signing a venue non-disclosure in Reno three years ago when he still believed every problem in Vegas could be solved with cash and a grin."],
                    "emotions": {
                        "surface_emotion": "composed_directness",
                        "hidden_underlying_emotion": "quiet_respect_for_dennis_standing_his_ground",
                    },
                    "needs": ["Get Dante Morales's 9:30 AM suite number from Valeria without selling out his word to Hannah"],
                    "intentions": "Awaiting player move for the VIP back-office meeting.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_silver_ring_anchor heightens her attention to how Roman handles Valeria's looming private offer.",
                    "whole_life_pressure": "Still needs to plug her phone into a charger before her battery dies completely.",
                    "sensory_perceptions": {
                        "sight": "Dennis setting his phone face down; Valeria's trench hem disappearing past the neon sign.",
                        "hearing": "Dennis asking Roman not to script him tomorrow.",
                        "touch_and_kinesthetics": "Cool metal of Roman's ring inside her wool coat pocket.",
                        "smell": "Diner fry oil and cool desert mist.",
                        "taste": "Cold black coffee.",
                    },
                    "triggered_memories": ["Watching a poker pro in Atlantic City fold pocket queens purely because he refused to play a rigged table."],
                    "emotions": {
                        "surface_emotion": "wry_steadiness",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_valeria_still_means_to_roman",
                    },
                    "needs": ["Keep source trust intact with Dennis", "See whether Roman survives forty minutes with Valeria without reverting to old habits"],
                    "intentions": "Walk back to her hotel to charge her phone and prep her recorder for Sunday morning.",
                    "internal_monologue": "Dennis just drew a cleaner boundary than half the executives I've interviewed this year. Now Valeria is pulling Roman back onto her home turf to remind him how comfortable the old life was. Let's see which version of Halek walks out of that office.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing his coffee shop conversation described without mockery dissolves the lingering sting from Friday night.",
                    "whole_life_pressure": "Has a 6:30 PM Sunday flight back to San Jose and an early Monday sprint review at work.",
                    "sensory_perceptions": {
                        "sight": "Hannah's steady gaze; his own phone resting dark beside the salt shaker.",
                        "hearing": "Hannah recalling the vintage audio amp conversation accurately.",
                        "touch_and_kinesthetics": "Warmth returning to his fingertips against the vinyl seat.",
                        "smell": "Coffee and toasted sourdough.",
                        "taste": "Slight dryness easing.",
                    },
                    "triggered_memories": ["Presenting a clean schematic review to a skeptical lead engineer and realizing nobody can rattle you when the math is honest."],
                    "emotions": {
                        "surface_emotion": "grounded_caution",
                        "hidden_underlying_emotion": "unexpected_pride_at_setting_his_own_terms",
                    },
                    "needs": ["Get six hours of sleep before Sunday morning", "Keep his name out of HR search results"],
                    "intentions": "Head back to his hotel room and show up early at the penthouse tomorrow.",
                    "internal_monologue": "She actually watched the coffee shop talk and didn't twist it into a punchline. First name only is fair. And I meant what I told Roman: nobody hands me lines tomorrow, not Tarek and not him.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Territorial alarm mixed with an old unspoken pull toward the version of Roman who used to own every room beside her.",
                    "whole_life_pressure": "Quarterly host review with casino leadership is on Tuesday morning; zero margin for press blowback.",
                    "sensory_perceptions": {
                        "sight": "Cold neon glare across the asphalt outside the diner.",
                        "hearing": "Heels striking pavement as she unlocks her sedan.",
                        "touch_and_kinesthetics": "Stiff paper of the LLC printout folded inside her trench pocket.",
                        "smell": "Cool night air and petrol.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Counting bottle-service receipts with Roman at 3 AM in Rio after a weekend that netted forty thousand dollars."],
                    "emotions": {
                        "surface_emotion": "clipped_command",
                        "hidden_underlying_emotion": "annoyed_reluctance_to_let_roman_blow_up_their_lucrative_history",
                    },
                    "needs": ["Protect her casino lounge from Pacific Monthly", "Test whether Roman is truly walking away from the life they both thrived in"],
                    "intentions": "Call her Mirage Annex concierge contact on the drive back and prepare a clean offer for Roman in her office.",
                    "internal_monologue": "He thinks he can square a magazine reporter and a casino compliance officer at the same Formica table. Fine. I'll pull Dante's suite number on the drive over, pour two glasses of mezcal, and see if Roman Halek still remembers what real leverage feels like.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Growing overconfidence masking a thin wire of financial pressure.",
                    "whole_life_pressure": "FedEx print shop charged $240 on his personal debit card for thirty fresh Apex Social binders.",
                    "sensory_perceptions": {
                        "sight": "Stacks of black plastic binders lined along his hotel dresser.",
                        "hearing": "Air conditioner humming in his off-Strip room.",
                        "touch_and_kinesthetics": "Ink smudge on his right index finger.",
                        "smell": "Warm laser-printer toner.",
                        "taste": "Stale mint.",
                    },
                    "triggered_memories": ["Setting up chairs alone for Roman's Dallas seminar while Roman drank upstairs with promoters."],
                    "emotions": {
                        "surface_emotion": "wired_satisfaction",
                        "hidden_underlying_emotion": "nervous_edge_over_dante_fifty_percent_cut",
                    },
                    "needs": ["Close at least three $3,000 upsells tomorrow to pay Dante and break even"],
                    "intentions": "Set his alarm for 7:30 AM and review Gavin's complaint points to use as live proof.",
                    "internal_monologue": "Binders printed, suite paid for, six bodies confirmed. Let Roman preach honesty to an empty penthouse.",
                    "offscreen_activity": "Loads thirty newly printed Apex Social workbooks into his trunk and texts Dante Morales to have coffee service set up in Suite 1408 by 9:00 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s9},
        "player_handoff": {
            "active_dilemma": "Dennis and Hannah accepted your three-way visibility pact, but Valeria confiscated the LLC sheet and summoned you alone to her VIP back office in forty minutes before she will help locate Dante Morales's 9:30 AM pirate suite.",
            "prompt": "How do you play the private midnight meeting in Valeria's office without betraying your word to Hannah or walking blind into Tarek's ambush?",
        },
    }
    beats.append((p9, b9))

    # =========================================================================
    # BEAT 10: Pinch Point — Emerald Silk and Old Math (VIP Back Office)
    # =========================================================================
    p10 = (
        "Time-skip forty-five minutes to Sunday 12:40 AM inside Valeria's quiet VIP host office above the casino floor. "
        "When she locks the brass latch, pours two glasses of mezcal, and slides the November-December exclusivity contract beside her perfume wrist, "
        "I don't step back clumsily and I don't take the bait. I pick up her gold pen, set it flat across the unsigned contract, and look her dead in the eye: "
        "\"Dante Morales already put your lounge's name on an unauthorized email blast, Valeria. Shutting him out tomorrow protects your boss from gaming compliance, not me. "
        "I'm not barring Hannah at ten o'clock, and I'm not signing November tonight. Tell me the truth before you pour a second glass: do you actually miss who I was in Rio, or just how easy I was to invoice?\""
    )
    s10 = "\n".join([
        "INT. CASINO VIP BACK OFFICE - NIGHT",
        "",
        "Amber sconces glow over dark walnut shelving. Valeria clicks the brass door latch, pours two low tumblers of mezcal, and slides the November booking contract across the desk.",
        "",
        "She steps around the walnut corner until her emerald silk sleeve brushes Roman's cuff, voice dropping half an octave.",
        "",
        "VALERIA",
        f"Quiet floor after midnight. Remember how clean this used to be, Roman? One signature, my security chief pulls the plug on Dante's rented suite at nine, you disinvite the reporter before breakfast, and by Tuesday nobody remembers Tarek's last name. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'location': 'vip_back_office', 'emotional': 'sharp_territorial_anger -> velvet_persuasion'}, 'Valeria deploys close proximity and old high-roller ease to tempt Roman back')}",
        "",
        "Roman sets her gold pen flat across the unsigned exclusivity slip without stepping away.",
        "",
        "ROMAN",
        f"Dante Morales already put your lounge's name on an unauthorized email blast, Valeria. Shutting him out tomorrow protects your boss from gaming compliance, not me. I'm not barring Hannah at ten o'clock, and I'm not signing November tonight. Tell me the truth before you pour a second glass: do you actually miss who I was in Rio, or just how easy I was to invoice? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vip_back_office'}, 'Roman declines the exclusivity deal and refuses to bar Hannah')}",
        "",
        "Valeria holds inches from his shoulder for two beats, then laughs softly, lifting both mezcal tumblers and setting one down cleanly out of his reach.",
        "",
        "VALERIA",
        f"Oh, don't flatter yourself with the reformed-sinner routine, Roman. You always did know how to sound noble right before you break someone's window. You want to know what I liked about Rio? Neither of us pretended the bottle service was a church sermon. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'emotional': 'velvet_persuasion -> sharp_unvarnished_sting', 'cognitive_beliefs': 'realizes_roman_refuses_to_revert_to_old_transactional_pact'}, 'Valeria drops seductive leverage and hits back with blunt Rio truth')}",
        "",
        "She steps back behind the walnut desk, opens a crimson leather binder, and pulls out a torn concierge slip with four digits written in pencil.",
        "",
        "VALERIA",
        "Suite fourteen-oh-eight, Mirage Tower Annex. Booked under a Scottsdale marketing shell card belonging to Dante Morales for nine a.m. to noon. Coffee service for ten, tripod whiteboard, no hotel press clearance.",
        "",
        "She drops the paper slip onto the unsigned contract without pushing it toward him.",
        "",
        "VALERIA",
        f"I'm giving you the room number for one reason: if Dante pitches unlicensed upsells using my lounge's name, my floor director eats a fine and I eat the blame. So go ruin Tarek's morning on your own tab. {sc('W', 'object', 'obj_suite_slip', 50, {'spatial_location': 'vip_back_office_desk', 'functional_or_digital_state': 'reveals_suite_1408_mirage_tower_annex'}, 'Valeria reveals Dante Morales exact conference suite booking')}",
        "",
        "Valeria takes a slow sip of mezcal, her dark gaze cool over the rim of the glass.",
        "",
        "VALERIA",
        f"And listen closely, because I'm only saying this once without the silk smile. Your writer friend is smart, and she already has you watching your own hands like a choirboy. Fine. Keep your conscience. Just remember my boundary under your little diner pact: if Pacific Monthly prints a single syllable linking my lounge to your circus or Rio, I pull your floor privileges across three Strip properties by Monday noon. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'valeria_strip_ban_counterweight_locked'}, 'Valeria reinforces the casino-anonymity clause with a hard Monday-noon Strip ban threat', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "She turns the brass door latch back open with a crisp metallic click.",
        "",
        "VALERIA",
        f"Take the slip, Roman. And if you're really done selling Vegas what it wants to buy, start checking how much rent is left on that penthouse. {sc('M', 'person_or_agent', 'pc_roman', 25, {'knowledge_gained': 'tarek_and_dante_booked_suite_1408_mirage_tower_annex'}, 'Roman secures the 9:30 AM counter-seminar address at steep commercial cost')}",
    ])
    b10 = {
        "turn_metadata": {
            "beat_id": 10,
            "scene_title": "Emerald Silk and Old Math",
            "location_id": "loc_vip_back_office",
            "in_world_timestamp": "2026-10-25T00:40:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 12:40 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances +45m monotonically across midnight from Saturday 23:55:00Z to Sunday 00:40:00Z; moved from diner to Valeria's VIP back office.",
            "why_cut_here": "Cuts on Valeria opening the office latch after giving Roman Suite 1408 alongside a cold reminder of the financial cost of abandoning Velvet's old Vegas math.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Valeria wants Roman to sign Nov-Dec exclusivity and drop Hannah; Roman wants Dante's suite location without breaking his pact with Hannah.",
                    "what_if_they_fail": "Roman loses all Strip venue backing if Hannah names the lounge, while declining the exclusivity pact leaves his post-weekend revenue hanging by a thread.",
                    "why_now": "Nine hours before Tarek opens Suite 1408 to poached Velvet alumni.",
                },
                "value_charge_flip": "easy Vegas protection: offered -> declined at real financial cost (yes, but with Strip ban hanging over Monday)",
                "active_opposition_and_clock": "8h 50m to Tarek's 9:30 AM seminar + Valeria's Monday-noon Strip floor-privilege ultimatum + penthouse lease overhead.",
                "someone_behaves_badly": "Valeria pulls the second mezcal glass back out of Roman's reach and mocks his 'reformed-sinner routine' as just a subtler form of manipulation.",
            },
            "core_problem": "IS: Transactional Vegas power is warm, familiar, profitable, and standing inches away in emerald silk. SHOULD: Roman wants to survive tomorrow without retreating into the old Rio costume.",
            "pressure_and_dilemma": "Roman got Suite 1408 without selling out Hannah, but now Valeria has zero sentimental shield left for him if a single word of the press piece touches her casino.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Valeria independently echoes Tarek's thesis: abandoning Vegas's transactional formula threatens Roman's rent and Strip standing.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah is absent, though Roman honors the honesty boundary even behind a locked door.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Valeria notices Roman watching his own hands without the ring and refuses to compete with a reporter's moral test.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Location of the 9:30 AM rival suite (Suite 1408, Mirage Tower Annex) is now unlocked.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Valeria enforces her side of the visibility wall with an explicit Monday-noon Strip-ban consequence.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Roman refused both Nov-Dec exclusivity and barring Hannah", "Roman now has Suite 1408, Mirage Tower Annex"],
                    "falsely_believes": ["Roman's moral pivot might collapse once his lease comes due next month"],
                    "hides": ["A brief pang of real sting when he asked whether she missed him or only invoicing him"],
                    "must_not_know": ["That Tarek still keeps archived 2024 Rio seminar drives he can weaponize"],
                    "nested_tom": ["Valeria believes Roman thinks her loyalty can be taken for granted because of Rio."],
                },
                "npc_hannah": {
                    "knows": ["Roman went to meet Valeria alone at the casino"],
                    "falsely_believes": ["Valeria may have tried to buy Roman off with an exclusivity deal"],
                    "hides": ["She cannot sleep and is already reviewing her notes from Friday and Saturday"],
                    "must_not_know": ["The exact suite number (Suite 1408) until morning"],
                    "nested_tom": ["Hannah believes Roman knows she is watching to see if he returns unchanged."],
                },
                "npc_dennis": {
                    "knows": ["First-name-only source protection is locked"],
                    "falsely_believes": ["Roman will handle the logistics before 10 AM"],
                    "hides": ["Still annoyed by a mocking message Gavin sent in the student group chat earlier"],
                    "must_not_know": ["About Roman's private midnight meeting with Valeria"],
                    "nested_tom": ["Dennis believes Gavin thinks Dennis is too timid to face him tomorrow."],
                },
                "npc_tarek": {
                    "knows": ["Suite 1408 is booked 9 AM to noon"],
                    "falsely_believes": ["Valeria has no idea Dante booked the Mirage Tower Annex"],
                    "hides": ["Backed himself into a corner with Dante's 50% upsell split"],
                    "must_not_know": ["Valeria just handed Roman the exact suite number"],
                    "nested_tom": ["Tarek believes Roman is scrambling blindly in the dark."],
                },
            },
            "cause_and_effect": "Beat 9 diner summons -> Because Roman refuses to trade Hannah's access for Valeria's easy Vegas shield, Valeria drops the seductive offer and speaks plain truth -> Roman walks out with Suite 1408's address, but loses his Nov-Dec safety net and inherits a hard Monday-noon Strip ultimatum.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Kiss Roman dramatically or bitterly refuse to help him at all.",
                    "original_chosen_reaction": "Test the old chemistry briefly, pivot instantly to sharp casino self-interest when he declines, hand over Suite 1408 cleanly, and hit him where it hurts on his penthouse rent.",
                    "new_light_reframe": "Honors Valeria as an adult operator with real agency and biting insight rather than a jealous trope.",
                    "voice_fingerprint_check": "Crisp Strip-host realism ('bottle service was a church sermon', 'shell card', 'three Strip properties').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old Rio muscle memory registers the warmth of Valeria's proximity even as he chooses the harder road.",
                    "whole_life_pressure": "Needs to visit the 24-hour casino cage or bank kiosk for refund paperwork before grabbing a few hours of sleep.",
                    "sensory_perceptions": {
                        "sight": "Amber wall sconces reflecting off dark walnut; pencil digits '1408' on the concierge slip.",
                        "hearing": "Distant chime of slot machines muffled beneath the office floorboards; brass latch clicking open.",
                        "touch_and_kinesthetics": "Brief brush of emerald silk at his cuff; cool gold pen under his fingertips.",
                        "smell": "Smoky mezcal and rosewood perfume.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Standing on a Rio terrace in 2024 realizing the room felt loudest right before everyone went home empty."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_resolve",
                        "hidden_underlying_emotion": "sharp_awareness_that_valeria_is_right_about_the_financial_cliff",
                    },
                    "needs": ["Prepare a clean Sunday morning counter-move at Suite 1408 before 9:30 AM"],
                    "intentions": "Awaiting player move for Sunday morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Pride stung by Roman seeing straight through the Rio pitch, pushing her into crisp unsentimental professionalism.",
                    "whole_life_pressure": "Must email her floor director a clean compliance note distancing her lounge from Dante Morales before 2 AM.",
                    "sensory_perceptions": {
                        "sight": "Unsigned exclusivity contract under her gold pen; Roman's unmoved stance.",
                        "hearing": "Soft clink of the mezcal glass on the walnut blotter.",
                        "touch_and_kinesthetics": "Cool glass tumbler between her fingers; smooth leather binder spine.",
                        "smell": "Agave smoke and cedar desk polish.",
                        "taste": "Peaty mezcal.",
                    },
                    "triggered_memories": ["Signing her first casino host promotion three years ago and swearing she would never tie her livelihood to a man's ego."],
                    "emotions": {
                        "surface_emotion": "cool_unsentimental_command",
                        "hidden_underlying_emotion": "flicker_of_bruised_respect_that_he_didnt_fold",
                    },
                    "needs": ["Keep her casino clean of Pacific Monthly", "Make sure Dante Morales never steps onto her floor again"],
                    "intentions": "File the compliance memo on Dante and alert floor security to keep watch Sunday morning.",
                    "internal_monologue": "Damn him for asking if I missed the man or the invoice. Both, maybe, for five seconds. Doesn't matter—he's burning his own safety net for a magazine writer's respect, and I'm not letting my career go up in the same smoke.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Restless intellectual hum; weighing whether her growing pull toward Roman compromises her piece.",
                    "whole_life_pressure": "Editor Claire Bennett expects an outline confirmation by Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Hotel desk lamp lighting her notebook; Roman's silver ring resting beside her laptop trackpad.",
                        "hearing": "Soft hum of Strip traffic twenty floors down.",
                        "touch_and_kinesthetics": "Wool socks tucked under her legs on the hotel armchair.",
                        "smell": "Hotel linen and peppermint tea.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Her first investigative profile in Chicago when a source tried to charm her out of printing a footnote."],
                    "emotions": {
                        "surface_emotion": "focused_insomnia",
                        "hidden_underlying_emotion": "uncomfortable_recognition_that_she_hopes_roman_doesnt_cave_to_valeria",
                    },
                    "needs": ["Get five hours of sleep and track the cohort's Sunday morning movements"],
                    "intentions": "Charge her phone and set an 8:00 AM alarm to walk past the cohort's hotel lobby.",
                    "internal_monologue": "If he walks out of Valeria's office with a shiny excuse to cancel ten o'clock, my draft writes itself. God help me, I don't want that draft.",
                    "offscreen_activity": "Charges her phone, backs up her audio transcripts and LLC photos to cloud storage, and sets an 8:00 AM alarm.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Light, restless sleep punctuated by checking his RSVP count.",
                    "whole_life_pressure": "Rent on his Henderson condo is due on the first.",
                    "sensory_perceptions": {
                        "sight": "Dark ceiling lit by phone screen glow.",
                        "hearing": "Air vent cycling on.",
                        "touch_and_kinesthetics": "Stiff hotel pillow.",
                        "smell": "Bleached sheets.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Watching Roman pocket eighty percent of a Miami weekend while Tarek handled every refund call."],
                    "emotions": {
                        "surface_emotion": "restless_ambition",
                        "hidden_underlying_emotion": "fear_of_walking_into_a_half_empty_room",
                    },
                    "needs": ["Sleep until 7:30 AM and dominate Suite 1408"],
                    "intentions": "Rest up for the 9:30 AM takeover.",
                    "internal_monologue": "Six confirmed. One clean morning and Apex Social owns the whole calendar.",
                    "offscreen_activity": "Checks his phone one final time to verify Gavin confirmed 9:30 AM, then turns off the lamp.",
                },
            ],
        },
        "screenplay_beat": {"script": s10},
        "player_handoff": {
            "active_dilemma": "You secured Tarek and Dante's exact morning venue—Suite 1408 at the Mirage Tower Annex—at the cost of losing Valeria's Nov-Dec exclusivity cushion and carrying her Monday-noon Strip ban threat.",
            "prompt": "It's Sunday morning before the 9:30 AM clash. How do you prepare the penthouse, handle Dennis and Hannah, and walk into Suite 1408?",
        },
    }
    beats.append((p10, b10))

    # =========================================================================
    # BEAT 11: Reversal — Nine-Thirty Means Nine-Twenty (Bootcamp Penthouse)
    # =========================================================================
    p11 = (
        "Time-skip eight hours and ten minutes to Sunday 8:50 AM in the sunlit bootcamp penthouse. "
        "I lay two bank cashier's checks for four thousand dollars each next to the Mirage Tower Suite 1408 slip on the glass table. "
        "When Dennis arrives early with coffee and Hannah walks in right behind him after spotting Gavin checking out toward the Annex, "
        "I tell Dennis he has zero obligation to play soldier and can stay upstairs if he wants. Then I turn straight to Hannah without reaching for the ring on her thumb: "
        "\"Don't wait until ten, Hannah. Walk into Suite fourteen-oh-eight with me at nine-twenty-five. Keep your recorder visible in your hand, not hidden. "
        "Let's see how Tarek's philosophy holds up under fluorescent lights when every man in that room can walk out with his four grand in cash.\""
    )
    s11 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - DAY",
        "",
        "Bright Sunday desert light floods the glass table. Two crisp cashier's checks sit beside Valeria's penciled Suite 1408 slip. DENNIS sets down two cardboard coffees as HANNAH steps through the open doorway, digital recorder tucked visibly against her notebook, Roman's silver ring sliding loosely on her thumb.",
        "",
        "HANNAH",
        f"Your friend Gavin just dragged a garment bag through the Mirage lobby heading toward the Annex elevators. Figured you'd want forty minutes' notice before ten o'clock turns into a ghost town. {sc('W', 'person_or_agent', 'npc_hannah', 25, {'location': 'bootcamp_penthouse'}, 'Hannah arrives early at the penthouse after spotting Gavin heading to the Annex')}",
        "",
        "Roman points once at the cashier's checks without touching them, nodding calmly to Dennis before looking straight at Hannah.",
        "",
        "ROMAN",
        f"Don't wait until ten, Hannah. Walk into Suite fourteen-oh-eight with me at nine-twenty-five. Keep your recorder visible in your hand, not hidden. Let's see how Tarek's philosophy holds up under fluorescent lights when every man in that room can walk out with his four grand in cash. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'bootcamp_penthouse'}, 'Roman prepares unconditional refund checks and invites Hannah into Suite 1408')}",
        "",
        "Hannah stops three paces from the glass table. She turns the silver ring once around her thumb, her expression sharpening into cool reporter scrutiny.",
        "",
        "HANNAH",
        f"Hold on, Roman. That sounds awfully clean. Too clean. You want me walking through Tarek's doorway waving a Pacific Monthly press lanyard like a sheriff's badge so his alumni scatter before he finishes his slide deck? {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'suppressed -> active', 'intensity_level': 'press_weaponization_suspicion_flared'}, 'Hannah suspects Roman is using her press presence as a tactical club against Tarek', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She sets her canvas tote firmly on a dining chair and lifts the slim silver recorder two inches off the table.",
        "",
        "HANNAH",
        f"Let's get one boundary straight while the ring's still on my hand. I am not your hired prosecutor. If I walk into Suite fourteen-oh-eight with you at nine-twenty-five, I'm giving Tarek and Gavin the exact same open microphone I'm giving you. And if Tarek has receipts on the old Velvet playbook that make you look worse than him, they go straight into the draft. Still want me in the elevator? {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 50, {'activation_status': 'active -> firing', 'intensity_level': 'editorial_independence_hard_test'}, 'Hannah invokes the silver ring boundary to verify Roman accepts symmetrical journalistic scrutiny', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "Before the silence stretches, Dennis tears the cardboard lid off his coffee, looking steadier than he has all weekend.",
        "",
        "DENNIS",
        f"I'm coming down to fourteen-oh-eight too. Not to defend Velvet, Roman. Gavin dropped a message in our group chat at seven a.m. calling me a gullible mark who fell for your therapy act. I'm not hiding upstairs while a guy from Denver writes my story for me. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'location': 'bootcamp_penthouse', 'emotional': 'guarded_dignified -> resolute_self_possessed', 'social_relational': 'chooses_autonomously_to_confront_gavin_and_tarek'}, 'Dennis voluntarily chooses to attend Suite 1408 to stand on his own dignity')}",
        "",
        "Hannah glances at Dennis with a brief, genuine nod, then looks back at Roman, checking the wall clock: 8:56 AM.",
        "",
        "HANNAH",
        f"He's ready. Your checks are on the glass. If we walk into that suite, Roman, nobody gets to edit what comes out of Tarek's mouth. Your call. {sc('W', 'object', 'obj_refund_checks', 50, {'spatial_location': 'penthouse_glass_table', 'functional_or_digital_state': 'two_4000_cashiers_checks_ready'}, 'Cashier refund checks armed for the Suite 1408 confrontation')}",
    ])
    b11 = {
        "turn_metadata": {
            "beat_id": 11,
            "scene_title": "Nine-Thirty Means Nine-Twenty",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-25T08:50:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 8:50 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 10 minutes",
            "calendar_check": "Strategic time-skip +8h10m monotonically from Sunday 00:40:00Z to Sunday 08:50:00Z; relocated to sunlit bootcamp penthouse.",
            "why_cut_here": "Cuts right as Hannah flares suspicious that Roman is weaponizing her press pass and forces him to accept symmetrical exposure—including whatever dirt Tarek throws back—before they step into the elevator.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Hannah and his refund checks inside Suite 1408 before 9:30 AM; Hannah wants assurance she is not being used as a tactical weapon; Dennis wants to face Gavin on his own terms.",
                    "what_if_they_fail": "Hannah stays behind and loses the real clash, or Roman walks into Suite 1408 unprepared for Tarek weaponizing Roman's own past on live tape.",
                    "why_now": "Gavin is already heading up to the Mirage Tower Annex and Tarek's seminar opens in thirty-four minutes.",
                },
                "value_charge_flip": "tactical surprise: + -> double-edged risk (Hannah's recorder points at Roman's past too)",
                "active_opposition_and_clock": "34 minutes to 9:30 AM counter-workshop; Hannah's journalistic skepticism re-armed (`trg_hannah_tell_tracker` back to active).",
                "someone_behaves_badly": "Hannah sharply calls out Roman's move as suspiciously slick, refusing to act as his press club.",
            },
            "core_problem": "IS: Roman's sharpest strategic gambit looks dangerously close to the exact social-engineering chess Hannah distrusts. SHOULD: Both sides must accept full unfiltered exposure if they step into Suite 1408.",
            "pressure_and_dilemma": "Bring Hannah's live recorder into Tarek's room knowing Tarek will almost certainly air Roman's ugliest 2024 history on tape, OR leave Hannah behind and look like he has something to hide.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Gavin's 7 AM group-chat jab directly echoes Tarek's 'Roman lost his edge' framing, provoking Dennis's dignified resistance.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Reactivates (`suppressed -> active`) because inviting a journalist to ambush a rival smells like a calculated compliance play.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Hannah checks the ring on her thumb and enforces symmetrical scrutiny before agreeing to enter Suite 1408.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Final countdown: 34 minutes before Tarek launches his hijacked roster.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis steps forward voluntarily without coaching from Roman, keeping the consent protocol clean.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Tarek and Dante are in Suite 1408", "Gavin already headed to the Mirage Annex", "Roman brought two $4,000 cashier's checks"],
                    "falsely_believes": ["Roman may be underestimating how hard Tarek will retaliate once he sees a live recorder"],
                    "hides": ["She actually respects Dennis's decision to face Gavin more than any pitch Roman could make"],
                    "must_not_know": ["What specific March 2024 Rio dirt Tarek is holding in reserve"],
                    "nested_tom": ["Hannah believes Roman thinks she will naturally side against Tarek once she sees Dante Morales."],
                },
                "npc_dennis": {
                    "knows": ["Gavin mocked him in the group chat at 7 AM", "Roman offered him full freedom to stay upstairs"],
                    "falsely_believes": ["Gavin filed the chargeback purely out of frustration rather than Tarek's coaching"],
                    "hides": ["Hands are slightly steady for the first time since arriving in Nevada"],
                    "must_not_know": ["Valeria's Strip-ban warning to Roman"],
                    "nested_tom": ["Dennis believes Gavin expects him to stay quiet and embarrassed."],
                },
                "npc_tarek": {
                    "knows": ["Gavin just arrived early at Suite 1408", "Four returning alumni are checking in"],
                    "falsely_believes": ["Roman is still upstairs waiting for an empty 10 AM class"],
                    "hides": ["Dante Morales is already pressuring him to close three upsells before noon"],
                    "must_not_know": ["Roman, Dennis, and a Pacific Monthly journalist are walking over in thirty minutes"],
                    "nested_tom": ["Tarek believes Dennis is hiding in his hotel room embarrassed."],
                },
                "npc_valeria": {
                    "knows": ["Roman has the Suite 1408 slip"],
                    "falsely_believes": ["Roman will probably keep the reporter out of the Annex to avoid a scene"],
                    "hides": ["Has already placed a floor security supervisor on standby near the Annex elevators"],
                    "must_not_know": ["Roman is bringing Hannah straight into Suite 1408"],
                    "nested_tom": ["Valeria believes Roman will handle Tarek quietly behind closed doors."],
                },
            },
            "cause_and_effect": "Beat 10 Suite 1408 reveal -> Because Roman prepares unconditional refund checks and invites Hannah openly into the Annex, Hannah's press skepticism snaps back awake (`trg_hannah_tell_tracker`) -> She forces Roman to accept symmetrical exposure on tape while Dennis voluntarily chooses to stand beside him.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Eagerly team up with Roman to take down the bad guy Tarek.",
                    "original_chosen_reaction": "Call out the risk of press weaponization immediately and warn Roman that Tarek gets the exact same open microphone.",
                    "new_light_reframe": "Protects Hannah's hard editorial invariant and raises genuine danger for Roman in Suite 1408.",
                    "voice_fingerprint_check": "Sharp investigative ethics ('sheriff's badge', 'hired prosecutor', 'straight into the draft').",
                },
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Cower upstairs or blindly pledge loyalty to Roman.",
                    "original_chosen_reaction": "Choose to go downstairs specifically because Gavin mocked him in the group chat—not for Velvet, for his own self-respect.",
                    "new_light_reframe": "Completes Dennis's shift from anxious mark to self-respecting adult.",
                    "voice_fingerprint_check": "Grounded, unsentimental plain speech ('therapy act', 'writes my story for me').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feels the familiar thrill of springing an asymmetric trap, tempered immediately by Hannah calling out the edge of it.",
                    "whole_life_pressure": "Two $4,000 cashier's checks just drained $8,000 out of his operating account.",
                    "sensory_perceptions": {
                        "sight": "Bright morning light across the glass table; silver ring turning on Hannah's thumb; Dennis's steady stance.",
                        "hearing": "Coffee cup lid ripping cleanly; soft hum of the penthouse AC.",
                        "touch_and_kinesthetics": "Crisp edge of the bank envelope against his sleeve.",
                        "smell": "Fresh dark roast coffee and desert dust.",
                        "taste": "Clean morning water.",
                    },
                    "triggered_memories": ["Sitting in a quiet poker room years ago realizing the only way to beat a bluffer is to turn your own cards face up."],
                    "emotions": {
                        "surface_emotion": "cool_readiness",
                        "hidden_underlying_emotion": "quiet_gratitude_that_hannah_keeps_him_honest",
                    },
                    "needs": ["Enter Suite 1408 before 9:30 AM and expose Dante's fifty-percent cut without flinching from whatever Tarek throws back"],
                    "intentions": "Awaiting player move to enter Suite 1408.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker back online: hyper-alert to whether Roman is running a sophisticated meta-game.",
                    "whole_life_pressure": "Needs clean, balanced on-record audio from both instructors to pass Pacific Monthly fact-checking.",
                    "sensory_perceptions": {
                        "sight": "Two cashier's checks lined up neatly on the glass; Roman's empty ring finger.",
                        "hearing": "Dennis stating clearly he isn't hiding upstairs.",
                        "touch_and_kinesthetics": "Cool metal recorder in her palm; silver band warming on her thumb.",
                        "smell": "Fresh roasted coffee.",
                        "taste": "Black coffee from the lobby kiosk.",
                    },
                    "triggered_memories": ["An investigative piece in Phoenix where a whistleblower tried to steer her away from his own earlier emails."],
                    "emotions": {
                        "surface_emotion": "crisp_professional_guard",
                        "hidden_underlying_emotion": "growing_respect_for_dennis_and_wary_admiration_for_roman",
                    },
                    "needs": ["Preserve total journalistic independence inside Suite 1408"],
                    "intentions": "Enter Suite 1408 only if Roman accepts unfiltered recording of both sides.",
                    "internal_monologue": "He didn't flinch when I warned him Tarek gets the same mic. Either Roman really is done hiding behind the brochure, or he's the highest-stakes gambler in Nevada. Either way, my tape stays on.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Calm determination replacing Friday night's nervous shame.",
                    "whole_life_pressure": "Checkout is at 11 AM; his backpack is already packed by the penthouse door.",
                    "sensory_perceptions": {
                        "sight": "His packed backpack near the foyer; the two $4,000 checks on the glass.",
                        "hearing": "Hannah laying down fair terms for Tarek.",
                        "touch_and_kinesthetics": "Hot cardboard coffee sleeve between his palms.",
                        "smell": "Dark roast coffee.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Standing up in a college lab critique when a teammate tried to dump a failed build on him."],
                    "emotions": {
                        "surface_emotion": "quiet_steadiness",
                        "hidden_underlying_emotion": "mild_nerves_offset_by_real_self_respect",
                    },
                    "needs": ["Look Gavin in the eye and show him he isn't anyone's mark"],
                    "intentions": "Walk down to Suite 1408 alongside Roman and Hannah.",
                    "internal_monologue": "Four thousand dollars was a lot of money, sure. Feeling like I can walk into a room without apologizing for breathing is worth showing up for.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "High-energy performance mode kicking in as alumni fill the folding chairs.",
                    "whole_life_pressure": "Dante Morales just reminded him the suite invoice clears at noon.",
                    "sensory_perceptions": {
                        "sight": "Five alumni and Gavin taking seats facing his whiteboard.",
                        "hearing": "Coffee urn gurgling beside Dante Morales.",
                        "touch_and_kinesthetics": "Dry-erase marker capped tight in his fist.",
                        "smell": "Stale pastries and cologne.",
                        "taste": "Double espresso.",
                    },
                    "triggered_memories": ["His first night closing a $2,000 deposit on his own without Roman in the room."],
                    "emotions": {
                        "surface_emotion": "commanding_swagger",
                        "hidden_underlying_emotion": "tight_urgency_to_close_three_upsells",
                    },
                    "needs": ["Open strong at 9:30 AM and pivot fast to the $3,000 Mastermind sign-ups"],
                    "intentions": "Use Gavin's chargeback story as the opening hook for Apex Social.",
                    "internal_monologue": "Six paying men in chairs, Dante pouring coffee, binders on every lap. Time to take the wheel.",
                    "offscreen_activity": "Writes 'APEX SOCIAL - ZERO FLUFF' across the tripod whiteboard in Suite 1408 while Gavin shakes hands with alumnus Marcus in the front row.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Watching the Annex security feed from her desk with brisk professional detachment.",
                    "whole_life_pressure": "Sunday brunch VIP arrivals start at 10:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Security log ping confirming Dante Morales's shell card in Suite 1408.",
                        "hearing": "Quiet chime of her desk tablet.",
                        "touch_and_kinesthetics": "Black blazer collar crisp against her neck.",
                        "smell": "Fresh espresso.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Escorting an unlicensed promoter off property during Formula 1 week."],
                    "emotions": {
                        "surface_emotion": "clinical_vigilance",
                        "hidden_underlying_emotion": "curiosity_about_whether_roman_pulls_this_off",
                    },
                    "needs": ["Document Dante's unauthorized use of the lounge brand before security intervenes"],
                    "intentions": "Wait for floor security's confirmation from the Annex hallway before intervening.",
                    "internal_monologue": "Let Roman have his thirty minutes. The second Dante pitches an unlicensed package using our name, security walks them both to the curb.",
                    "offscreen_activity": "Alerts her Annex floor security supervisor to log any unauthorized lounge signage outside Suite 1408.",
                },
            ],
        },
        "screenplay_beat": {"script": s11},
        "player_handoff": {
            "active_dilemma": "Hannah agreed to walk into Suite 1408 only if Tarek and Gavin get the exact same open microphone—putting your own past playbook in the firing line—while Dennis is standing ready beside you.",
            "prompt": "It's 9:25 AM outside Suite 1408. Walk inside and execute your move in front of Tarek, Dante Morales, Gavin, the alumni, and Hannah's live recorder.",
        },
    }
    beats.append((p11, b11))

    # =========================================================================
    # BEAT 12: Midpoint — The Fifty-Percent Curtain (Suite 1408, Mirage Annex)
    # =========================================================================
    p12 = (
        "At 9:26 AM I push open the unlocked door of Suite 1408 with Dennis beside me and Hannah holding her red-lit recorder in full view. "
        "I walk past Tarek's whiteboard, place Gavin's $4,000 cashier's check and refund slip in front of Gavin, and establish an open-book refund mirror in front of the room: "
        "\"Skip the bank dispute, Gavin. Sign that sheet and take your four grand right now. Same for anyone else, or come upstairs at ten for free with zero upsells. "
        "Before you pick a room, ask Tarek one question on tape: what percentage of today's three-grand Mastermind pitch goes straight to Dante Morales behind the coffee urn?\""
    )
    s12 = "\n".join([
        "INT. SUITE 1408, MIRAGE TOWER ANNEX - DAY",
        "",
        "Fluorescents hum over folding chairs and black binders. TAREK freezes beside a whiteboard reading 'APEX SOCIAL - ZERO FLUFF.' Five alumni, including Phoenix CPA MARCUS (34), turn as Roman enters with Dennis and Hannah, her red recorder light glowing visibly. DANTE MORALES (38) straightens behind the coffee urn.",
        "",
        "Roman places a cashier's check and refund slip in front of GAVIN.",
        "",
        "ROMAN",
        f"Skip the bank dispute, Gavin. Sign that sheet and take your four grand right now. Same for anyone else, or come upstairs at ten for free with zero upsells. Before you pick a room, ask Tarek one question on tape: what percentage of today's three-grand Mastermind pitch goes straight to Dante Morales behind the coffee urn? {sc('N', 'rule_or_effect', 'trg_ledger_inversion_gambit', 75, {'name': 'The Open-Book Refund Mirror', 'targets': ['npc_tarek', 'npc_gavin', 'npc_dennis'], 'condition': 'Roman offers unconditional immediate refunds or an upsell-free 10 AM seat while exposing Dante Morales 50% cut on live tape; any student witnessing Tarek dodge the revenue split loses faith in Tarek tough-honesty brand, pushing Tarek toward scorched-earth retaliation using Roman archived 2024 Rio recordings if upsell revenue collapses.', 'exceptions': ['Does not convert students who genuinely prefer scripted cold-approach drills over emotional candor', 'Pauses while casino security or legal counsel is physically present in the hallway'], 'hard_invariants': ['Tarek will never admit financial desperation in front of paying men; he will escalate to character assassination before conceding'], 'intensity_driver': 'fifty_percent_upsell_cut_exposed_live', 'cooldown_or_timer_hours': 16.0, 'activation_status': 'active'}, 'Roman flips Tarek transactional pitch inside out in front of the cohort and live recorder', trigger_id='trg_ledger_inversion_gambit', targets=['npc_tarek', 'npc_gavin', 'npc_dennis'])}",
        "",
        "Dante sets a coffee carafe down sharply with a slick promoter grin.",
        "",
        "DANTE",
        "Easy, gentlemen. Standard venue underwriting and VIP hospitality access. Nothing hidden about paying for Strip tables.",
        "",
        "Marcus flips his binder shut, squinting at Dante's gold watch.",
        "",
        "MARCUS",
        f"I'm a CPA, Tarek. Venue underwriting isn't fifty percent of a three-grand upsell. You emailed us claiming Roman got greedy. Did you actually rent our inbox to a club promoter? {sc('W', 'group_or_faction', 'grp_velvet_cohort', 50, {'cohesion': 'fractured_split_between_coaches -> tarek_coup_cracking_open'}, 'Alumnus Marcus challenges Dante Morales promoter split in front of the room')}",
        "",
        "Tarek locks onto Hannah's Pacific Monthly lanyard and red recorder light, grinning viciously.",
        "",
        "TAREK",
        f"Look what Saint Roman dragged in, guys. A magazine reporter! Tell me, sweetheart, did Roman mention why he's handing out refunds like Mother Teresa? {sc('M', 'person_or_agent', 'npc_tarek', 50, {'location': 'suite_1408', 'emotional': 'brazen_mutinous -> scorched_earth_counterattack', 'knowledge_gained': 'hannah_is_pacific_monthly_journalist_recording_live'}, 'Tarek discovers Hannah press identity and pivots to public character assassination')}",
        "",
        "Hannah keeps the recorder aimed evenly between both men.",
        "",
        "HANNAH",
        "Hannah Cole, Pacific Monthly. You're on the record, Tarek. Did you promise Dante fifty percent of today's upsells, and what are you saying Roman left out?",
        "",
        "TAREK",
        f"Yeah, Dante fronts rooms and takes a cut, that's Vegas! At least I don't lie about the invoice! Ask Roman about March twenty twenty-four at the Rio, Ms. Cole! Ask who signed booth invoices for hired club girls to laugh at his students' openers so they'd swipe six grand for Platinum Tier! He pocketed eighty percent and now wants to burn my half down and call it enlightenment! {sc('N', 'rule_or_effect', 'trg_status_mirror', 75, {'activation_status': 'active -> firing', 'intensity_level': 'rio_2024_hired_booth_allegation_aired_on_tape'}, 'Tarek counter-attacks on live tape by exposing Roman March 2024 Rio bootcamp practices', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Two alumni grab their jackets and bolt into the hallway. Gavin lifts the four-thousand-dollar check between two fingers, staring from Tarek to Roman.",
        "",
        "GAVIN",
        f"Is that true about Rio, Roman? I came down here thinking at least one guy in this company wasn't bullshitting me. {sc('M', 'person_or_agent', 'npc_gavin', 50, {'location': 'suite_1408', 'emotional': 'vindicated -> jarred_skeptical', 'cognitive_beliefs': 'distrusts_both_tarek_upsell_and_roman_past'}, 'Gavin catches both coaches exposed and demands an honest answer')}",
        "",
        "Dennis meets Gavin's gaze cleanly, nodding toward the hall.",
        "",
        "DENNIS",
        "Bring your check upstairs at ten, Gavin. Ask him on her recorder. If he lies, cash it.",
        "",
        "Hannah lowers her recorder two inches, unforgiving on Roman.",
        "",
        "HANNAH",
        f"Nine-thirty-five, Roman. Five minutes until your room opens. You heard the question on my tape. {sc('N', 'rule_or_effect', 'trg_velvet_audit_clock', 50, {'activation_status': 'active -> firing', 'intensity_level': 'cohort_scattering_rio_reckoning_demanded_at_10am'}, 'Tarek counter-workshop fractures while Rio accusation sets a lethal 10 AM test for Roman', trigger_id='trg_velvet_audit_clock', targets=['npc_tarek', 'npc_dennis', 'npc_valeria'])}",
    ])
    b12 = {
        "turn_metadata": {
            "beat_id": 12,
            "scene_title": "The Fifty-Percent Curtain",
            "location_id": "loc_suite_1408",
            "in_world_timestamp": "2026-10-25T09:26:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 9:26 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "36 minutes",
            "calendar_check": "Advances +36m monotonically from 08:50:00Z to 09:26:00Z; moved from bootcamp penthouse to Suite 1408 at Mirage Tower Annex.",
            "why_cut_here": "Cuts on the exact midpoint whiplash: Roman cracks Tarek's coup by exposing Dante's 50% cut, and Tarek immediately counter-punches on Hannah's live tape by exposing Roman's March 2024 Rio staged booth invoices.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to dismantle Tarek's hijacked room via total financial transparency; Tarek wants to destroy Roman's moral high ground on Hannah's live recorder; Gavin wants to know which coach isn't lying.",
                    "what_if_they_fail": "Tarek loses his upsell room and owes Dante money; Roman risks getting buried in Pacific Monthly over March 2024 Rio if he dodges the question at 10 AM.",
                    "why_now": "Five minutes until the 10:00 AM closing session while the cohort is literally walking out into the hallway.",
                },
                "value_charge_flip": "Roman's coup counter-strike: + -> double-edged bomb (Tarek's coup breaks, but Roman's 2024 Rio dirt is now on Hannah's tape)",
                "active_opposition_and_clock": "Tarek's scorched-earth Rio accusation + Dante Morales's fury + 10:00 AM open-mic reckoning.",
                "someone_behaves_badly": "Tarek calls Hannah 'sweetheart' and detonates Roman's March 2024 Rio VIP booth history in front of paying students and live press.",
            },
            "core_problem": "IS: Exposing Tarek's dirty math works, but it drags Roman's own 2024 Rio skeleton straight onto Hannah's tape. SHOULD: Roman must decide whether to spin Rio at 10 AM or own the ugliest chapter of his own career.",
            "pressure_and_dilemma": "Own the March 2024 Rio staged booth invoices publicly on tape (risking total reputation destruction and Gavin cashing the $4,000 check), OR minimize Rio and instantly re-trigger Hannah's exposé axe.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek flips the script viciously—accusing Roman of hypocritical sanctimony built on the exact 2024 Rio playbook he taught Tarek.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah records Tarek's Rio allegation verbatim and puts Roman on the clock for a straight answer at 10 AM.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Ring stays on Hannah's hand; any slick dodge on Rio at 10 AM triggers immediate failure.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Tarek's 9:30 AM counter-workshop fractures immediately as two alumni bolt and Marcus questions Dante's cut.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis speaks autonomously to Gavin with zero coaching from Roman, holding the protocol intact.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Newly planted trigger detonates Tarek's upsell pitch—and arms Tarek's hard-invariant retaliation clock using the archived 2024 Rio files.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Hannah is Hannah Cole of Pacific Monthly", "Roman offered unconditional $4,000 refunds and exposed Dante's 50% cut", "Two alumni already walked out"],
                    "falsely_believes": ["Roman will panic and cancel the 10 AM interview to keep Rio out of print"],
                    "hides": ["He still has an encrypted backup drive of the March 2024 Rio seminar videos and promoter payout spreadsheets in his duffel bag"],
                    "must_not_know": ["Valeria's floor security is already on the way up to shut down Suite 1408"],
                    "nested_tom": ["Tarek believes Hannah will now treat Roman as a bigger fraud than Tarek."],
                },
                "npc_hannah": {
                    "knows": ["Tarek admitted Dante gets a cut", "Tarek accused Roman of paying hired club promoters in March 2024 Rio to fake booth closes for $6,000 upsells", "Gavin is rattled and holding Roman's $4,000 check"],
                    "falsely_believes": ["Valeria's earlier 'Rio weekend' joke at the bar might have been a direct nod to those paid booth stunts"],
                    "hides": ["Sharp jolt of disappointment mixed with journalist adrenaline—she desperately wants to hear whether Roman lies about Rio"],
                    "must_not_know": ["That Tarek actually possesses raw video and spreadsheets from Rio 2024"],
                    "nested_tom": ["Hannah believes Roman knows she has to print the Rio allegation unless he answers it cleanly."],
                },
                "npc_dennis": {
                    "knows": ["Tarek just accused Roman of running rigged booth setups in Rio in 2024", "Gavin is genuinely shaken"],
                    "falsely_believes": ["Roman probably cut Dante loose because he hated the hired-girls trick"],
                    "hides": ["Fresh flicker of unease—he hopes Roman doesn't dodge Gavin's question"],
                    "must_not_know": ["Full details of what happened in Rio 2024"],
                    "nested_tom": ["Dennis believes Gavin will respect Roman only if Roman answers straight without spin."],
                },
                "npc_gavin": {
                    "knows": ["Roman put a real $4,000 cashier's check in his hand", "Tarek is splitting upsells with Dante Morales", "Tarek accused Roman of staging Rio 2024 closes"],
                    "falsely_believes": ["Both coaches might just be two halves of the same Vegas hustle"],
                    "hides": ["Quiet embarrassment over calling Dennis gullible in the morning group chat"],
                    "must_not_know": ["Anything about Valeria's involvement"],
                    "nested_tom": ["Gavin believes Roman expects him to tear up the check for dramatic effect."],
                },
            },
            "cause_and_effect": "Beat 11 penthouse readiness -> Because Roman confronts Suite 1408 with unconditional refunds and exposes Dante's 50% cut (`trg_ledger_inversion_gambit`), Tarek's coup collapses -> Cornered, Tarek weaponizes Hannah's live recorder by airing Roman's March 2024 Rio staged booth invoices, setting a brutal truth test for 10:00 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Stammer excuses about Dante or storm out defeated.",
                    "original_chosen_reaction": "Own Dante's cut unapologetically ('at least I don't lie about the invoice!') and detonate Roman's March 2024 Rio skeletons directly into Hannah's live mic.",
                    "new_light_reframe": "Proves Tarek is a dangerous, ideologically consistent rival who fights back with real facts rather than cartoon villainy.",
                    "voice_fingerprint_check": "Aggressive, street-level sales cynicism ('Mother Teresa', 'swipe six grand', 'call it enlightenment').",
                },
                {
                    "character_id": "npc_gavin",
                    "obvious_cliche_reaction": "Instantly rip up his refund check and applaud Roman.",
                    "original_chosen_reaction": "Hold onto the $4,000 check skeptically and demand to know whether Tarek is telling the truth about Rio.",
                    "new_light_reframe": "Keeps real paying-client friction alive instead of letting Roman win a cheap power fantasy.",
                    "voice_fingerprint_check": "Blunt, burned-customer directness ('wasn't bullshitting me').",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Defend Roman or glare angrily at Tarek for calling her 'sweetheart.'",
                    "original_chosen_reaction": "Ignore the patronizing nickname completely, keep the mic squarely on both men, and hold Roman to the five-minute clock.",
                    "new_light_reframe": "Demonstrates real pro-journalist steel—she follows the truth, not her personal warmth.",
                    "voice_fingerprint_check": "Crisp, procedural on-record focus ('You're on the record', 'heard the question on my tape').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing March 2024 Rio spoken aloud into Hannah's red-lit recorder strips away every remaining tactical buffer.",
                    "whole_life_pressure": "Five minutes until the 10:00 AM closing session upstairs; $4,000 check sits live in Gavin's fingers.",
                    "sensory_perceptions": {
                        "sight": "Two alumni pushing through the hallway door; Gavin pinching the blue bank check; Hannah's steady dark eyes behind the recorder.",
                        "hearing": "Fluorescent ceiling buzz; Dante muttering to Tarek behind the coffee urn.",
                        "touch_and_kinesthetics": "Cool door handle behind his shoulder; stillness in his wrists.",
                        "smell": "Stale Danish pastry, burnt conference-room coffee, cologne.",
                        "taste": "Metallic dryness.",
                    },
                    "triggered_memories": ["Signing that Rio venue settlement in March 2024 and telling himself it was just 'atmosphere staffing' while knowing better."],
                    "emotions": {
                        "surface_emotion": "unblinking_stillness",
                        "hidden_underlying_emotion": "cold_reckoning_that_the_past_invoice_just_landed",
                    },
                    "needs": ["Walk upstairs to the 10:00 AM session and answer the Rio question completely honestly on tape"],
                    "intentions": "Awaiting player move for the 10:00 AM closing session.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "trg_ledger_inversion_gambit hard invariant firing full blast: refuses to look financially cornered, escalating straight to mutual destruction.",
                    "whole_life_pressure": "Dante Morales is already glaring at the emptying chairs, calculating his lost suite deposit.",
                    "sensory_perceptions": {
                        "sight": "Empty folding chairs where two alumni just sat; Marcus packing his binder slowly.",
                        "hearing": "Dante whispering harshly behind his shoulder.",
                        "touch_and_kinesthetics": "Plastic marker denting his palm.",
                        "smell": "Coffee steam and dry-erase ink.",
                        "taste": "Acidic espresso.",
                    },
                    "triggered_memories": ["Saving a full backup copy of the March 2024 Rio seminar folder onto an encrypted pocket drive two years ago 'just in case.'"],
                    "emotions": {
                        "surface_emotion": "savage_vindication",
                        "hidden_underlying_emotion": "boiling_rage_at_watching_his_coup_bleed_out",
                    },
                    "needs": ["Make sure Roman bleeds worse in Pacific Monthly than Tarek loses today"],
                    "intentions": "Tear down Suite 1408, calm Dante, and pull the archived 2024 Rio drive from his luggage.",
                    "internal_monologue": "You want transparency, Roman? Fine. You just killed my room with a magazine writer, so tonight I'm handing her boss in New York the whole 2024 Rio folder—videos, wire receipts, everything.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker humming at peak focus: Rio just turned a character piece into a real consumer-fraud investigation.",
                    "whole_life_pressure": "Recorder battery down to two bars; needs clean audio for 10 AM.",
                    "sensory_perceptions": {
                        "sight": "Tarek's flushed triumph; Gavin clutching the $4,000 check; Roman standing completely still.",
                        "hearing": "Chair legs scraping across low-pile carpet as alumni leave.",
                        "touch_and_kinesthetics": "Warm aluminum body of her recorder.",
                        "smell": "Stale cinnamon rolls and heavy cologne.",
                        "taste": "Faint coffee bitterness.",
                    },
                    "triggered_memories": ["Interviewing a hedge-fund founder in Boston who confessed only after his partner flipped in the hallway."],
                    "emotions": {
                        "surface_emotion": "laser_editorial_focus",
                        "hidden_underlying_emotion": "sharp_ache_hoping_roman_doesnt_try_to_spin_rio",
                    },
                    "needs": ["Get Roman's unfiltered answer on Rio 2024 on tape at 10 AM"],
                    "intentions": "Follow Roman, Dennis, Marcus, and Gavin upstairs and keep recording.",
                    "internal_monologue": "Hired club girls at the Rio for six-grand upsells. That's what Valeria meant at the bar. Alright, Halek—no ring, no armor, five minutes until ten. Let's hear who you really are.",
                },
                {
                    "character_id": "npc_gavin",
                    "entity_type": "human",
                    "unconscious_effects": "Skepticism peaked after seeing both instructors expose each other's ledgers in ninety seconds.",
                    "whole_life_pressure": "Paid the $4,000 tuition on a credit card carrying 22% APR.",
                    "sensory_perceptions": {
                        "sight": "Real bank watermark on Roman's cashier's check; Dante Morales looking guilty behind the coffee urn.",
                        "hearing": "Dennis speaking quietly without anger.",
                        "touch_and_kinesthetics": "Crisp check paper folded neatly between his fingers.",
                        "smell": "Over-brewed conference coffee.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Getting burned by a crypto trading seminar in Denver two years ago."],
                    "emotions": {
                        "surface_emotion": "hard_eyed_skepticism",
                        "hidden_underlying_emotion": "reluctant_curiosity_about_dennis_calmness",
                    },
                    "needs": ["Protect his $4,000 and hear whether Roman actually owns Rio"],
                    "intentions": "Walk upstairs to the penthouse holding the check and judge Roman's answer firsthand.",
                    "internal_monologue": "Tarek's definitely splitting fees with that promoter, no question. Still doesn't mean Roman's a saint. I'll sit upstairs for twenty minutes with this check in my pocket and see if he lies.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet steadiness holds even after Tarek's Rio grenade.",
                    "whole_life_pressure": "Flight departs at 6:30 PM; needs to check out by 11:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Gavin finally looking him in the eye as an equal.",
                        "hearing": "Tarek's shouting echoing off beige acoustic tile.",
                        "touch_and_kinesthetics": "Relaxed shoulders inside his flannel.",
                        "smell": "Cologne and coffee.",
                        "taste": "Clean.",
                    },
                    "triggered_memories": ["Realizing his older brother's loud arguments never made him right."],
                    "emotions": {
                        "surface_emotion": "calm_resolve",
                        "hidden_underlying_emotion": "hoping_roman_tells_the_plain_truth_about_rio",
                    },
                    "needs": ["Finish Sunday morning cleanly and honestly"],
                    "intentions": "Head upstairs with Gavin, Marcus, Roman, and Hannah for the 10 AM wrap.",
                    "internal_monologue": "Whatever Roman did in 2024, he's about to answer for it with a live microphone on the table. And for once, Gavin isn't laughing at me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Alert, waiting on her security lead's radio confirmation.",
                    "whole_life_pressure": "VIP brunch arrivals beginning downstairs.",
                    "sensory_perceptions": {
                        "sight": "Security tablet showing two men walking out of Suite 1408.",
                        "hearing": "Radio static crackling softly at her earpiece.",
                        "touch_and_kinesthetics": "Tablet edge cool in her palm.",
                        "smell": "Lobby lilies and espresso.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Cutting Dante Morales off her guest list the first time."],
                    "emotions": {
                        "surface_emotion": "focused_control",
                        "hidden_underlying_emotion": "annoyance_that_hannah_actually_entered_the_annex",
                    },
                    "needs": ["Clear Dante Morales off property cleanly without a hallway brawl"],
                    "intentions": "Dispatch security to Suite 1408 at 9:45 AM to terminate Dante's unauthorized room use.",
                    "internal_monologue": "Security confirms two alumni already bailed and a woman with a recorder walked out beside Roman. Give them ten minutes to clear the hall, then escort Dante and Tarek straight to the taxi curb.",
                    "offscreen_activity": "Instructs Annex security to wait ten minutes for guests to disperse, then formally revoke Dante Morales's Suite 1408 access for unauthorized brand solicitation.",
                },
            ],
        },
        "screenplay_beat": {"script": s12},
        "player_handoff": {
            "active_dilemma": "You cracked Tarek's 9:30 AM coup, but Tarek detonated your March 2024 Rio staged booth invoices straight onto Hannah's live recorder. Gavin, Marcus, Dennis, and Hannah are walking upstairs to your 10:00 AM closing session waiting for your answer.",
            "prompt": "With Hannah's red recorder light glowing on the glass table beside your silver ring, how do you answer the March 2024 Rio accusation and close the workshop?",
        },
    }
    beats.append((p12, b12))

    # =========================================================================
    # BEAT 13: Climax — The Tape on the Glass (Bootcamp Penthouse, 10:08 AM)
    # =========================================================================
    p13 = (
        "At 10:08 AM back around the sunlit penthouse glass table—with Dennis, Marcus, Gavin still holding his unsigned $4,000 check, "
        "and Hannah's digital recorder glowing two inches from my untouched silver ring—I don't touch the ring, don't blame Dante, and don't soften March 2024. "
        "I look straight at Gavin and Hannah's open mic: \"Tarek didn't invent Rio, Gavin. In March twenty twenty-four I let Dante pack a VIP booth with paid promoters so three nervous guys would feel like kings for forty minutes and upgrade to Platinum. "
        "I fired Dante the next week because the bill made me sick, not because I was a saint—I still kept the eighty percent split and the shiny blazer for two more years. "
        "That's the invoice you're looking at, Hannah. And Dennis, I'm not asking you to defend me. Just tell Gavin in your own words what actually happened at the coffee shop yesterday.\""
    )
    s13 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - DAY",
        "",
        "Morning sun cuts across the glass table. Hannah's silver recorder glows red beside Roman's untouched silver ring. GAVIN holds his $4,000 cashier's check flat against the glass; MARCUS listens with folded forearms beside DENNIS.",
        "",
        "ROMAN",
        "Tarek didn't invent Rio, Gavin. In March twenty twenty-four I let Dante pack a VIP booth with paid promoters so three nervous guys would feel like kings for forty minutes and upgrade to Platinum. I fired Dante the next week because the bill made me sick, not because I was a saint. I still kept the eighty percent split and the shiny blazer for two more years. That's the invoice you're looking at, Hannah. And Dennis, I'm not asking you to defend me. Just tell Gavin in your own words what actually happened at the coffee shop yesterday.",
        "",
        "Nobody speaks for three seconds. Hannah glances down at the untouched silver band beside her microphone, then slowly lowers her pen onto her closed notebook.",
        "",
        "HANNAH",
        f"That's on the record, Roman. Every word of it. No off-the-record cleanups later. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'active -> suppressed', 'intensity_level': 'disarmed_by_full_rio_confession_on_tape'}, 'Roman total unscripted accountability on Rio 2024 disarms Hannah routine detector', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "Dennis leans his elbows lightly on the glass, looking directly across at Gavin rather than at Hannah's recorder.",
        "",
        "DENNIS",
        f"I didn't stay because Roman's a hero, Gavin. Friday night I ran Tarek's memorized opener and felt like a burglar standing in my own shoes. Yesterday afternoon I walked into a strip-mall coffee shop with zero lines, talked to a woman about broken stereo receivers for twelve minutes, and didn't ask for her number once. First time all year I didn't feel like I was grading myself out of ten. That's all I came to Vegas for. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'authentic_uncoached_student_testimony_recorded'}, 'Dennis delivers completely unscripted personal truth under first-name-only protection', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Gavin looks down at the blue bank check under his knuckles. He exhales a short, dry laugh and taps the corner of the paper once.",
        "",
        "GAVIN",
        f"I'm still keeping the check, Roman. I didn't fly out from Denver to unpack my feelings over stereo amps, and hearing you ran rigged booths in twenty twenty-four means I'm done paying Velvet four grand. {sc('M', 'person_or_agent', 'npc_gavin', 50, {'emotional': 'jarred_skeptical -> unsentimental_closure', 'social_relational': 'accepts_4000_refund_without_malice'}, 'Gavin keeps the full refund honestly without buying a sudden conversion')}",
        "",
        "Gavin slides the signed refund receipt back across the glass, then nods once toward Dennis.",
        "",
        "GAVIN",
        "Sorry about the group chat text this morning, Dennis. You're not a mark. And Roman? At least you finally told the truth before the bank had to drag it out of you.",
        "",
        "Gavin stands, shoulders his garment bag, and heads cleanly out the front door. Marcus stays seated, tapping one finger against his folded Phoenix business card.",
        "",
        "MARCUS",
        f"Well, that just cost you four thousand dollars, Roman. Also the first honest forty minutes I've seen in this industry in six years. If you rebuild whatever comes after Velvet without the nightclub theater, send me the syllabus. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 50, {'cohesion': 'old_velvet_model_ended -> small_honest_core_formed', 'resources': 'gavin_refunded_4000_cleanly'}, 'Old Velvet illusion collapses honestly as Gavin exits refunded and Marcus backs a genuine rebuild')}",
        "",
        "Hannah reaches out and presses the silver stop button on her digital recorder with an audible click. She leaves Roman's silver ring resting on the glass between them.",
        "",
        "HANNAH",
        f"Tape's stopped, Roman. You just handed me the cleanest confession in Clark County, and probably gutted your own business doing it. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'steady_protective -> deeply_moved_yet_clear_eyed', 'cognitive_beliefs': 'confirms_roman_will_pay_real_cost_for_truth'}, 'Hannah stops recording after witnessing Roman pay a steep real price for honesty')}",
    ])
    b13 = {
        "turn_metadata": {
            "beat_id": 13,
            "scene_title": "The Tape on the Glass",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-25T10:08:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 10:08 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "42 minutes",
            "calendar_check": "Advances +42m monotonically from 09:26:00Z to 10:08:00Z; returned from Suite 1408 to bootcamp penthouse for the 10 AM closing session.",
            "why_cut_here": "Cuts on the crisp click of Hannah stopping her recorder after Roman pays a real $4,000 + public-confession price for honesty, Gavin takes his refund with unsentimental fairness, and Dennis closes his arc with quiet adult dignity.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to stop hiding behind Velvet's armor even if it costs him Gavin's tuition and his clean reputation; Gavin wants straight accountability; Hannah wants to see if Roman pays the real price on tape.",
                    "what_if_they_fail": "If Roman had spun Rio, Hannah would have burned him as a fraud and Dennis would have lost faith.",
                    "why_now": "Live tape rolling during the final closing session of the weekend.",
                },
                "value_charge_flip": "commercial brand survival: + -> gutted honestly; authentic dignity & trust: fractured -> earned at real cost",
                "active_opposition_and_clock": "Immediate $4,000 loss + Rio confession now permanently on Pacific Monthly tape + Tarek's offscreen retaliation brewing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Telling the unvarnished truth costs real money and hands a national reporter your worst mistake. SHOULD: Real self-respect cannot be bought with stage lighting or rigged booths.",
            "pressure_and_dilemma": "Roman kept his word and won genuine respect from Dennis, Marcus, and Hannah, but Velvet's lucrative nightclub model is dead and Rio 2024 is now permanently recorded.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis completely breaks free of Tarek's framing; meanwhile Gavin's refund proves honesty carries a real financial penalty.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Disarmed completely (`active -> suppressed`) by Roman's uncalculated on-record admission of March 2024 Rio.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Roman never touched the ring even under maximum business and reputation pressure; Hannah stops the tape with the ring flat between them.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis never requested a refund (winning Roman the Saturday wager), while Gavin collected his $4,000 cleanly—clock nears final resolution.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis speaks wholly on his own terms without coaching, fulfilling the glass-wall protocol cleanly.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Tarek's upsell revenue collapsed completely; offscreen retaliation clock using the 2024 Rio archive is now armed and ticking.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman admitted March 2024 Rio paid promoters cleanly on tape without dodging", "Gavin took the $4,000 refund with respect", "Dennis spoke authentically about the coffee shop"],
                    "falsely_believes": ["The worst of the weekend's confrontation is now over and only the article remains"],
                    "hides": ["The boundary between her reporter's notebook and her personal pull toward Roman just grew razor-thin"],
                    "must_not_know": ["Tarek is currently packing the 2024 Rio hard drive to leak raw video directly to her New York editor"],
                    "nested_tom": ["Hannah believes Roman knows she still has to publish the Rio admission even though she respects him for it."],
                },
                "npc_dennis": {
                    "knows": ["Gavin apologized for the 7 AM group chat jab", "Roman owned his 2024 mistake openly"],
                    "falsely_believes": ["Roman and Hannah will probably wrap up quietly this afternoon"],
                    "hides": ["Genuine quiet relief—he feels ready to fly home to San Jose as himself"],
                    "must_not_know": ["About Tarek's impending leak to New York"],
                    "nested_tom": ["Dennis believes Hannah will write about him fairly."],
                },
                "npc_gavin": {
                    "knows": ["He has his full $4,000 cashier's check in hand", "Roman admitted Rio cleanly"],
                    "falsely_believes": ["Velvet is basically finished as a business"],
                    "hides": ["Slight admiration that Roman didn't fight the refund"],
                    "must_not_know": ["About Valeria or the casino floor conflict"],
                    "nested_tom": ["Gavin believes Dennis actually got what he paid for even if Gavin didn't."],
                },
                "npc_tarek": {
                    "knows": ["Annex security just knocked on Suite 1408 with a formal trespass notice over Dante's unauthorized lounge branding"],
                    "falsely_believes": ["Valeria teamed up with Roman specifically to humiliate him in front of Dante"],
                    "hides": ["Just unlocked the encrypted 2024 Rio folder on his laptop"],
                    "must_not_know": ["Roman already confessed Rio on Hannah's tape"],
                    "nested_tom": ["Tarek believes Roman hid Rio from the Pacific Monthly writer and that the raw video dump will blindside New York."],
                },
            },
            "cause_and_effect": "Beat 12 Rio grenade -> Because Roman owns March 2024 Rio plainly on Hannah's live recorder without touching the ring, `trg_hannah_tell_tracker` disarms and Dennis delivers unscripted human truth -> Gavin takes his $4,000 refund cleanly without bitterness, Marcus backs a future honest model, and Hannah clicks off the tape knowing Roman paid full price for his honesty.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gavin",
                    "obvious_cliche_reaction": "Dramatically tear up the $4,000 check and declare Roman a changed man.",
                    "original_chosen_reaction": "Keep the $4,000 refund unsentimentally ('I didn't fly out from Denver to unpack my feelings'), apologize briefly to Dennis, and acknowledge Roman's honesty on the way out.",
                    "new_light_reframe": "Refuses cheap movie catharsis: honesty costs Roman real money, making his choice genuinely weighty.",
                    "voice_fingerprint_check": "Pragmatic, slightly blunt Denver realism ('stereo amps', 'drag it out of you').",
                },
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Give a soaring speech about how Roman saved his life.",
                    "original_chosen_reaction": "Start with 'I didn't stay because Roman's a hero' and tell a plain, grounded story about talking stereo receivers without grading himself.",
                    "new_light_reframe": "Captures genuine human dignity and flow without ever sounding like a self-help brochure.",
                    "voice_fingerprint_check": "Plainspoken San Jose engineer humility ('burglar standing in my own shoes', 'broken stereo receivers').",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Delete the Rio recording out of gratitude or kiss Roman across the table.",
                    "original_chosen_reaction": "Confirm every word stays on the record, then click STOP cleanly and note how much his honesty just cost him.",
                    "new_light_reframe": "Maintains total professional integrity while deepening unspoken intimacy for the evening.",
                    "voice_fingerprint_check": "Unsentimental reporter precision ('cleanest confession in Clark County', 'gutted your own business').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Strangely light after putting March 2024 Rio in plain daylight for the first time in two years.",
                    "whole_life_pressure": "Down $4,000 cash with Gavin's receipt signed; penthouse lease still due in six days.",
                    "sensory_perceptions": {
                        "sight": "Silver ring sitting untouched beside the stopped recorder; Gavin's blue check disappearing out the doorway.",
                        "hearing": "Sharp mechanical click of Hannah's stop button.",
                        "touch_and_kinesthetics": "Warm desert sun across his forearms on the glass table.",
                        "smell": "Cooling espresso and dry air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Closing the door on his first apartment after paying off a bad loan—poorer on paper, finally able to sleep."],
                    "emotions": {
                        "surface_emotion": "quiet_unarmored_calm",
                        "hidden_underlying_emotion": "real_relief_mixed_with_sober_awareness_of_the_cost",
                    },
                    "needs": ["Wrap cleanly with Dennis and Marcus and deal with Valeria's security fallout"],
                    "intentions": "Awaiting player move for Sunday afternoon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker disarmed; personal warmth now colliding directly with her Monday-morning professional duties.",
                    "whole_life_pressure": "Flight back to San Francisco isn't until Monday afternoon, leaving an entire open Sunday night in Las Vegas.",
                    "sensory_perceptions": {
                        "sight": "Roman's untouched silver ring glinting on the glass; Dennis smiling quietly beside Marcus.",
                        "hearing": "Front latch clicking shut behind Gavin.",
                        "touch_and_kinesthetics": "Thumb resting over the cool stop button of her recorder.",
                        "smell": "Espresso and sunlight-warmed linen.",
                        "taste": "Faint coffee.",
                    },
                    "triggered_memories": ["Sitting in a quiet diner after her first big profile realizing the person she came to expose had surprised her completely."],
                    "emotions": {
                        "surface_emotion": "clear_eyed_stillness",
                        "hidden_underlying_emotion": "undeniable_pull_toward_the_real_man_across_the_glass",
                    },
                    "needs": ["Process the tape and decide whether she is leaving Vegas early or staying through tonight"],
                    "intentions": "Pack her notes after the students wrap and wait for a quiet moment with Roman.",
                    "internal_monologue": "He didn't dodge a single syllable of Rio, didn't touch the ring, and didn't beg Gavin to tear up the check. That's not a routine. And now I have a much bigger problem than my headline.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded self-assurance settling in.",
                    "whole_life_pressure": "Needs to grab an Uber to Harry Reid International by 4:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Gavin giving him a real nod before walking out.",
                        "hearing": "Marcus chatting smoothly with Roman about a stripped-down syllabus.",
                        "touch_and_kinesthetics": "Lightness in his chest and shoulders.",
                        "smell": "Warm coffee.",
                        "taste": "Clean.",
                    },
                    "triggered_memories": ["Fixing his dad's old Marantz receiver in high school and hearing the first clean chord come out of the speakers."],
                    "emotions": {
                        "surface_emotion": "relaxed_dignity",
                        "hidden_underlying_emotion": "quiet_gratitude_for_choosing_his_own_voice",
                    },
                    "needs": ["Say goodbye cleanly and catch his flight home"],
                    "intentions": "Shake hands with Marcus, Roman, and Hannah before heading to checkout.",
                    "internal_monologue": "Gavin actually apologized. Not because I recited some dominance trick—because I just stood there and told the truth. Worth every penny.",
                },
                {
                    "character_id": "npc_gavin",
                    "entity_type": "human",
                    "unconscious_effects": "Skepticism satisfied by hard cash and straight accountability.",
                    "whole_life_pressure": "Wants to deposit the cashier's check on his banking app before boarding his 2 PM flight to Denver.",
                    "sensory_perceptions": {
                        "sight": "Bright hallway carpet outside the penthouse.",
                        "hearing": "Elevator bell chiming down the corridor.",
                        "touch_and_kinesthetics": "Garment bag strap solid over his shoulder; $4,000 check safe in his breast pocket.",
                        "smell": "Fresh hallway carpet cleaner.",
                        "taste": "Peppermint gum.",
                    },
                    "triggered_memories": ["Closing a clean vendor dispute at work where both sides walked away without lawyers."],
                    "emotions": {
                        "surface_emotion": "pragmatic_relief",
                        "hidden_underlying_emotion": "grudging_respect_for_roman_and_dennis",
                    },
                    "needs": ["Deposit the check and fly back to Denver"],
                    "intentions": "Check out and head to the airport.",
                    "internal_monologue": "Got my four grand back without a fight, and Roman actually owned Rio to a magazine writer's face. Still not my scene, but fair is fair.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Humiliation from security escorting him out of Suite 1408 fusing into cold, focused vengeance.",
                    "whole_life_pressure": "Dante Morales just walked away swearing never to front him a room again.",
                    "sensory_perceptions": {
                        "sight": "Annex security guards holding the service elevator open while Dante curses into his phone.",
                        "hearing": "Cardboard box of thirty unused Apex Social binders scraping across his sedan trunk.",
                        "touch_and_kinesthetics": "Cold metal of his encrypted pocket drive gripped inside his jacket.",
                        "smell": "Hot parking-garage exhaust.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Roman laughing off Tarek's warning in Rio two years ago when Tarek saved the promoter wire receipts."],
                    "emotions": {
                        "surface_emotion": "icy_fury",
                        "hidden_underlying_emotion": "panicked_need_not_to_go_down_alone",
                    },
                    "needs": ["Find Pacific Monthly's masthead email for the senior managing editor and upload the 2024 Rio folder"],
                    "intentions": "Threaten loud enough for casino staff to hear, then drive back to his hotel and assemble the anonymous Dropbox dump for New York.",
                    "internal_monologue": "Security marched me out like a card counter while Roman plays saint upstairs. Wait until Pacific Monthly's editor in New York watches the uncut Rio booth footage tonight.",
                    "offscreen_activity": "Gets escorted off Mirage Annex property by Valeria's security team alongside Dante Morales, shouting a threat about sending the 2024 Rio drive straight to Pacific Monthly's New York editor.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Brisk satisfaction at banning Dante Morales mixed with immediate alarm over Tarek's elevator threat about Pacific Monthly's New York editor.",
                    "whole_life_pressure": "Must warn Roman immediately before Tarek's threat drags her casino's name into a New York fact-check.",
                    "sensory_perceptions": {
                        "sight": "Security incident slip signed by her Annex floor supervisor.",
                        "hearing": "Supervisor relaying Tarek's exact shout about '2024 Rio' and 'Pacific Monthly.'",
                        "touch_and_kinesthetics": "Sunglasses tucked into her blazer lapel.",
                        "smell": "Cool casino lobby air.",
                        "taste": "Sharp mint.",
                    },
                    "triggered_memories": ["Watching a casino compliance audit tear through three departments after an anonymous leak hit a national magazine."],
                    "emotions": {
                        "surface_emotion": "brisk_control",
                        "hidden_underlying_emotion": "urgent_calculation_over_protecting_her_own_career",
                    },
                    "needs": ["Collect Dante's Suite 1408 paperwork from Roman and warn him about Tarek's Rio threat"],
                    "intentions": "Drive over to Roman's penthouse after lunch once the students clear out.",
                    "internal_monologue": "Tarek actually shouted about sending 2024 Rio files to New York right in front of my elevator guard. If that folder mentions my lounge once, I have to move before Monday morning.",
                    "offscreen_activity": "Logs Dante Morales's formal trespass ban with casino compliance and schedules a 1:15 PM stop at Roman's penthouse.",
                },
            ],
        },
        "screenplay_beat": {"script": s13},
        "player_handoff": {
            "active_dilemma": "Hannah stopped her recorder after your full Rio confession and Gavin's clean $4,000 exit. By early afternoon the students have departed, leaving you to settle the final ledger with Valeria—who just arrived at the penthouse door with a security slip.",
            "prompt": "It's Sunday 1:15 PM. Settle the business ledger with Valeria in front of Hannah and hear what casino security just uncovered.",
        },
    }
    beats.append((p13, b13))

    # =========================================================================
    # BEAT 14: Denouement / Expanding Scope — The Final Ledger (1:15 PM)
    # =========================================================================
    p14 = (
        "Time-skip three hours and seven minutes to Sunday 1:15 PM after Dennis and Marcus have left for the airport and empty coffee cups clutter the glass table. "
        "When Valeria steps into the penthouse carrying a casino security slip while Hannah finishes zipping her canvas tote by the window, "
        "I sign Gavin's final refund log, hand Valeria Tarek's pirated alumni blast alongside Dante's Suite 1408 receipt, and lay the end of the old business flat on the glass: "
        "\"There's everything your legal team needs to keep Dante Morales off your floor permanently without dragging Velvet into court, Valeria. "
        "And I'm not booking November or December nightclub bootcamps. I'm shutting down the four-thousand-dollar floor circus for good. Tell me what security picked up when they walked Tarek out.\""
    )
    s14 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - DAY",
        "",
        "Afternoon glare slants across empty espresso cups and torn syllabus sheets. HANNAH zips her canvas tote near the glass terrace wall, Roman's silver ring resting in her palm. VALERIA stands crisp in a black blazer and dark sunglasses, holding a carbon-copy casino security slip.",
        "",
        "Roman slides Tarek's printed email header and Dante's Suite 1408 receipt neatly across the glass table toward Valeria.",
        "",
        "ROMAN",
        f"There's everything your legal team needs to keep Dante Morales off your floor permanently without dragging Velvet into court, Valeria. And I'm not booking November or December nightclub bootcamps. I'm shutting down the four-thousand-dollar floor circus for good. Tell me what security picked up when they walked Tarek out. {sc('N', 'rule_or_effect', 'trg_velvet_audit_clock', 75, {'activation_status': 'active -> expired', 'intensity_level': 'sunday_wager_and_refund_clock_resolved_old_velvet_retired'}, 'The 24-hour Sunday refund and podium tripwire resolves completely as Roman retires the old Velvet nightclub format', trigger_id='trg_velvet_audit_clock', targets=['npc_tarek', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Valeria slides her sunglasses down an inch, glancing from the torn syllabus sheets over to Hannah by the window, then back to Roman.",
        "",
        "VALERIA",
        f"Shutting it down. Just like that. Do you have any idea what two winter cohorts were worth in VIP bottle minimums, Roman? Virtue doesn't cover a fourteen-thousand-dollar monthly penthouse lease, and it sure doesn't cover my fourth-quarter host numbers. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'location': 'bootcamp_penthouse', 'emotional': 'clinical_vigilance -> clipped_resentful_realism', 'social_relational': 'loses_lucrative_nov_dec_booking_pipeline'}, 'Valeria reacts sharply to Roman cancelling two profitable winter cohorts')}",
        "",
        "She folds Dante's receipt cleanly into her blazer pocket and taps the carbon security slip onto the glass.",
        "",
        "VALERIA",
        "My Annex supervisor marched Dante and Tarek to the taxi curb at nine-fifty. Dante kept his mouth shut. Your ex-partner didn't. Right in front of the elevator guard, Tarek shouted that he's uploading everything from a March twenty twenty-four Rio drive straight to Pacific Monthly's senior editor in New York by tonight.",
        "",
        "Hannah stops zipping her tote, turning smoothly from the glass wall.",
        "",
        "HANNAH",
        f"Claire Bennett. If Tarek sends raw Rio video to Claire's inbox, she won't wait until Tuesday's editorial meeting. She'll pull the fact-check desk in by seven a.m. tomorrow. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'knowledge_gained': 'tarek_threatened_to_send_2024_rio_drive_to_claire_bennett'}, 'Hannah recognizes the immediate New York editorial threat from Tarek Rio archive')}",
        "",
        "Valeria fixes Hannah with a flat, measured stare over the top of her frames.",
        "",
        "VALERIA",
        "Good. Then you understand why I'm standing here instead of pouring champagne downstairs, Ms. Cole. I did my half of your little diner pact. Dante's banned, your source Dennis flew home smiling, and I kept security out of your interview. Keep my lounge's name out of New York's mouth, or Monday noon still stands.",
        "",
        "Valeria turns back to Roman, lingering half a second at the foyer threshold, her tone softening by a single unsentimental degree.",
        "",
        "VALERIA",
        f"For what it's worth, Roman, you looked less tired in that diner than you've looked in two years. Still think you're crazy for torching the golden goose. Don't call me if the rent bounces. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'social_relational': 'clean_professional_parting_with_hard_boundary'}, 'Valeria exits cleanly leaving her Strip ultimatum active')}",
        "",
        "The heavy penthouse door clicks shut behind Valeria. Sunlight hums quietly over thirty empty floors. Hannah walks slowly back to the glass table and sets her canvas tote down beside the silver ring.",
        "",
        "HANNAH",
        f"My flight to San Francisco isn't until tomorrow afternoon, Roman. My editor's inbox is quiet until tonight, your business is officially in pieces, and I haven't eaten real food since breakfast. You want to order Chinatown noodles and stop pretending we're still in a conference room? {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'deeply_moved_yet_clear_eyed -> warm_unguarded_invitation', 'social_relational': 'chooses_to_spend_sunday_evening_off_the_clock_with_roman'}, 'Hannah steps off the clock and invites an unscripted evening alone with Roman')}",
    ])
    b14 = {
        "turn_metadata": {
            "beat_id": 14,
            "scene_title": "The Final Ledger",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-25T13:15:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 1:15 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 7 minutes",
            "calendar_check": "Time-skip +3h07m monotonically from 10:08:00Z to 13:15:00Z; continuous inside bootcamp penthouse after students depart.",
            "why_cut_here": "Cuts cleanly after resolving the weekend business clock (`trg_velvet_audit_clock` expired), planting Tarek's New York Rio leak threat, and pivoting into Hannah's unguarded off-the-clock evening invitation.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a clean legal exit from Dante and the old Velvet model; Valeria wants to protect her casino and vent the real cost of losing two cohorts; Hannah wants an honest evening off the clock before New York wakes up.",
                    "what_if_they_fail": "Tarek's Rio archive could blindside Claire Bennett in New York and drag Valeria's casino into a compliance firestorm.",
                    "why_now": "Tarek already shouted his threat to an elevator guard and is assembling the Rio leak tonight.",
                },
                "value_charge_flip": "weekend workshop war: resolved -> escalates to New York editorial threat; guarded interview distance: + -> softening into chosen privacy",
                "active_opposition_and_clock": "Tarek's threatened Rio 2024 upload to Claire Bennett in New York tonight + $14,000 monthly penthouse lease + Valeria's Monday-noon Strip boundary.",
                "someone_behaves_badly": "Valeria cuts briskly through Roman's moral victory ('Virtue doesn't cover a fourteen-thousand-dollar monthly penthouse lease') and reminds him not to call if his rent bounces.",
            },
            "core_problem": "IS: The old nightclub bootcamp is dead, Tarek is preparing a nuclear leak to New York, and Hannah is choosing to stay past the interview. SHOULD: Roman wants to meet this evening honestly without performing or manipulating the journalist who holds his future in her notebook.",
            "pressure_and_dilemma": "Share a real, unscripted Sunday evening with Hannah knowing it complicates her editorial ethics and that Tarek's Rio drive is about to hit New York, OR send her cleanly to her hotel to protect the article.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis has flown home whole, while Tarek's ideological grudge mutates into an external press war.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Remains suppressed; Hannah voluntarily steps off the clock for Chinatown takeout and unscripted company.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Valeria's departure clears third-party venue interference, restoring full privacy between Roman and Hannah.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "expired_explicitly",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Explicitly resolved and expired: Dennis stayed without refund, Gavin received his $4,000 cleanly, Tarek's 9:30 AM room collapsed, and Roman retired the old nightclub format.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Valeria confirms she upheld her end and reminds Hannah that her casino stays off the page.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Tarek's retaliation clause is now live: having lost his upsell suite, he vowed to upload the 2024 Rio drive directly to Claire Bennett.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Roman officially retired the Nov-Dec nightclub bootcamps", "Tarek threatened to email the 2024 Rio drive to Pacific Monthly's editor", "Hannah is staying behind in the penthouse"],
                    "falsely_believes": ["She can keep her casino completely insulated as long as Hannah respects the diner pact"],
                    "hides": ["Quietly instructed her security desk to flag any lobby camera movement involving Tarek or the reporter tonight 'for compliance records'"],
                    "must_not_know": ["That one of her junior security clerks is already on Dante Morales's payroll for cash tips"],
                    "nested_tom": ["Valeria believes Roman thinks she walked out purely angry about her commission."],
                },
                "npc_hannah": {
                    "knows": ["Roman dismantled Velvet's lucrative nightclub model", "Tarek threatened to leak 2024 Rio files to Claire Bennett", "Her recorder is off and she wants to spend Sunday night off the clock with Roman"],
                    "falsely_believes": ["Because Roman already confessed Rio on her tape, Claire Bennett won't have any personal leverage against Hannah herself"],
                    "hides": ["Full awareness that staying tonight crosses a line she will have to disclose to Claire tomorrow morning"],
                    "must_not_know": ["That a bribed casino lobby clerk will later capture a security still of her entering Roman's penthouse elevator"],
                    "nested_tom": ["Hannah believes Roman can tell she isn't staying for another quote."],
                },
                "npc_tarek": {
                    "knows": ["He has Claire Bennett's direct Pacific Monthly email", "He has the uncut March 2024 Rio booth clips and promoter payout ledger"],
                    "falsely_believes": ["Roman hid Rio from Hannah completely"],
                    "hides": ["Dante Morales just offered him a $500 casino-clerk contact who can check whether the reporter visits Roman's building tonight"],
                    "must_not_know": ["Roman already confessed Rio on Hannah's tape at 10 AM"],
                    "nested_tom": ["Tarek believes catching the reporter in Roman's penthouse will kill her credibility and blow up Roman's defense simultaneously."],
                },
                "npc_dennis": {
                    "knows": ["The workshop ended honestly and he is heading to the airport"],
                    "falsely_believes": ["Everything is wrapped up cleanly for Roman"],
                    "hides": ["Already drafted a sincere thank-you text to send Roman after takeoff"],
                    "must_not_know": ["Anything about Tarek's Rio leak or Roman and Hannah's evening"],
                    "nested_tom": ["Dennis believes Roman is finally free of Tarek."],
                },
            },
            "cause_and_effect": "Beat 13 workshop climax -> Because Roman retires the nightclub bootcamp and hands Valeria Dante's receipts, `trg_velvet_audit_clock` resolves cleanly -> Valeria delivers the warning about Tarek's 2024 Rio threat to Claire Bennett and leaves, opening the quiet space where Hannah chooses to stay off the clock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Congratulate Roman warmly on his moral transformation.",
                    "original_chosen_reaction": "Sting him cleanly about his $14,000 penthouse lease and her lost Q4 numbers, drop the Rio warning like a pro, and add one brief unsentimental observation that he looks less tired.",
                    "new_light_reframe": "Keeps Valeria sharp, grounded, and economically real without turning her cold or cartoonish.",
                    "voice_fingerprint_check": "Crisp hospitality-finance cadence ('VIP bottle minimums', 'fourth-quarter host numbers', 'torching the golden goose').",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Throw herself dramatically into Roman's arms the second the door shuts.",
                    "original_chosen_reaction": "Ground the shift in dry, real-world intimacy—Chinatown noodles, an open Sunday night, and dropping the conference-room posture.",
                    "new_light_reframe": "Makes the emotional thaw feel completely adult, unhurried, and earned.",
                    "voice_fingerprint_check": "Dry, concrete, unpretentious warmth ('real food since breakfast', 'Chinatown noodles', 'conference room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Relief of setting down Velvet's heavy costume meets sudden, quiet vulnerability as Hannah chooses to stay after the tape is off.",
                    "whole_life_pressure": "Fourteen-thousand-dollar penthouse lease comes due in six days; Tarek is weaponizing Rio in New York.",
                    "sensory_perceptions": {
                        "sight": "Afternoon desert light softening over empty coffee cups; Hannah setting her tote beside the silver ring.",
                        "hearing": "Solid latch of the penthouse door closing behind Valeria; quiet hum of the high-rise vents.",
                        "touch_and_kinesthetics": "Fatigue catching up lightly behind his shoulders.",
                        "smell": "Cooling coffee and faint trace of Valeria's perfume fading.",
                        "taste": "Dryness from talking all morning.",
                    },
                    "triggered_memories": ["Ordering late-night takeout in an empty apartment in Chicago before he ever moved to Nevada, back when nobody knew his name."],
                    "emotions": {
                        "surface_emotion": "quiet_openness",
                        "hidden_underlying_emotion": "real_desire_to_share_one_unperformed_evening_without_winning_anything",
                    },
                    "needs": ["Decompress honestly with Hannah before Tarek's New York counterstrike lands"],
                    "intentions": "Awaiting player move for Sunday evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Privacy returning after Valeria's exit drops the last layer of reporter armor.",
                    "whole_life_pressure": "Knows Claire Bennett will expect a Monday morning update, and knows staying tonight means filing a full disclosure note.",
                    "sensory_perceptions": {
                        "sight": "Torn syllabus sheets scattered across the sunlit glass; Roman standing without any stage posture.",
                        "hearing": "Distant drone of an airplane climbing out of Harry Reid International.",
                        "touch_and_kinesthetics": "Cool silver ring resting flat inside her closed palm.",
                        "smell": "Warm glass and lingering espresso.",
                        "taste": "Hunger after skipping lunch.",
                    },
                    "triggered_memories": ["Staying past closing at a rainy San Francisco bookshop knowing she was missing her train on purpose."],
                    "emotions": {
                        "surface_emotion": "wry_unhurried_warmth",
                        "hidden_underlying_emotion": "quiet_certainty_that_she_wants_tonight_regardless_of_the_editorial_mess",
                    },
                    "needs": ["Real food, quiet air, and an evening where nobody is keeping score"],
                    "intentions": "Spend the afternoon and evening off the clock with Roman.",
                    "internal_monologue": "I should go back to my hotel, transcribe the 10 AM tape, and prep Claire for Tarek's Rio dump. Instead I'm asking a broke ex-seduction coach to split Chinatown noodles. At least I'm honest about why.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Professional frustration softened by one brief, unsentimental flicker of respect as she walks to the elevator.",
                    "whole_life_pressure": "VIP brunch table waiting downstairs in twenty minutes.",
                    "sensory_perceptions": {
                        "sight": "Elevator reflection of her crisp black blazer.",
                        "hearing": "Soft elevator chime.",
                        "touch_and_kinesthetics": "Folded receipt secure in her pocket.",
                        "smell": "Cool marble corridor.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Watching Roman laugh genuinely once in Rio before the money got too big."],
                    "emotions": {
                        "surface_emotion": "brisk_detachment",
                        "hidden_underlying_emotion": "slight_unease_about_what_tarek_sends_to_new_york",
                    },
                    "needs": ["Deliver Dante's paperwork to casino legal and keep her floor spotless"],
                    "intentions": "Hand the packet to compliance and stay clear of Roman's press storm.",
                    "internal_monologue": "He really burned the whole golden goose. Good luck to him—and God help him if Tarek's Rio drive has my lounge's logo in the background.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, methodical vengeance fueled by humiliation and Dante's cash tip.",
                    "whole_life_pressure": "Owed $1,800 to Dante for the wasted morning suite.",
                    "sensory_perceptions": {
                        "sight": "Progress bar climbing as March 2024 Rio video clips zip into a Dropbox archive.",
                        "hearing": "Dante texting back the contact for a night-shift security desk clerk.",
                        "touch_and_kinesthetics": "Warm laptop keyboard beneath his wrists.",
                        "smell": "Cold takeout container.",
                        "taste": "Energy drink.",
                    },
                    "triggered_memories": ["Roman telling him on day one that leverage is only real when nobody sees it coming."],
                    "emotions": {
                        "surface_emotion": "cold_calculation",
                        "hidden_underlying_emotion": "desperation_dressed_as_retribution",
                    },
                    "needs": ["Upload the Rio 2024 archive cleanly and see if Dante's lobby contact spots Hannah returning to Roman's building tonight"],
                    "intentions": "Send the Dropbox archive to Claire Bennett tonight alongside an 8:00 AM Monday interview offer.",
                    "internal_monologue": "Fourteen gigabytes of Rio invoices and uncut booth audio. And if Dante's lobby guy catches Pacific Monthly's star writer stepping into Roman's elevator after dark, Claire Bennett pulls her byline before sunrise.",
                    "offscreen_activity": "Compresses the March 2024 Rio seminar clips and promoter payout sheets for an anonymous Dropbox link to Claire Bennett and pays Dante's casino-lobby contact to watch Roman's elevator entrance tonight.",
                },
            ],
        },
        "screenplay_beat": {"script": s14},
        "player_handoff": {
            "active_dilemma": "Valeria is gone, the old Velvet business is retired, and Tarek's Rio threat looms for tonight—yet Hannah just zipped her notebook shut and asked to stay off the clock over Chinatown noodles.",
            "prompt": "Time-skip into Sunday evening at the quiet penthouse. With no recorder, no students, and nothing left to win, how do you meet Hannah when night settles over the Strip?",
        },
    }
    beats.append((p14, b14))

    # =========================================================================
    # BEAT 15: Recognition — Nothing on the Table (Late-Night Penthouse, 9:40 PM)
    # 50% NON-GRAPHIC LITERARY SENSUAL SUBTEXT -> CRISP HBO FADE TO BLACK
    # =========================================================================
    p15 = (
        "Time-skip eight hours and twenty-five minutes to Sunday 9:40 PM in the quiet, dimly lit penthouse thirty floors above the Strip. "
        "Empty Chinatown noodle boxes sit cold on the marble island; Hannah is barefoot by the tall terrace glass rolling my silver ring across her knuckles with the last inch of red wine. "
        "I walk over beside the glass without touching the ring or crowding her space, offering zero frame and zero pull-away games: "
        "\"Your recorder's been off for eight hours, Hannah, and my old business is half-dismantled on that table. If you're still standing in my living room at nine-forty on a Sunday night, "
        "it isn't for one more quote about Dennis. Set the ring on the sill if you want me to call you a cab downstairs. Keep it off the board if you want to stay until morning with nothing left to win.\""
    )
    s15 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - NIGHT",
        "",
        "Strip neon washes amber and violet across the tall glass thirty floors up. Cold Chinatown noodle cartons sit on the dark marble island. HANNAH stands barefoot near the window, swirling the last inch of Pinot Noir while turning Roman's hammered silver ring slowly across her knuckles.",
        "",
        "Roman stops two feet away beside the glass, hands loose at his sides, leaving the ring untouched.",
        "",
        "ROMAN",
        "Your recorder's been off for eight hours, Hannah, and my old business is half-dismantled on that table. If you're still standing in my living room at nine-forty on a Sunday night, it isn't for one more quote about Dennis. Set the ring on the sill if you want me to call you a cab downstairs. Keep it off the board if you want to stay until morning with nothing left to win.",
        "",
        "Hannah sets her wine glass down on the travertine ledge. She looks out at the desert highway lights for two quiet beats, then turns fully toward him, mouth curving in dry, unhurried honesty.",
        "",
        "HANNAH",
        f"You know what staying tonight actually costs me, Roman? Tomorrow at nine a.m. I have to call Claire Bennett in New York, file a conflict-of-interest disclosure, and probably watch my favorite draft of the year get handed to another writer on the culture desk. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'warm_unguarded_invitation -> candid_threshold_weighing'}, 'Hannah voices the exact professional cost of staying without drama or hesitation')}",
        "",
        "She takes one slow step closer until the warmth of her sleeve brushes his forearm, lifting the heavy silver band between thumb and forefinger.",
        "",
        "HANNAH",
        "Half the men in this town spend four thousand dollars trying to manufacture twenty seconds of tension in a loud room. And here we are thirty floors up with cold lo mein, a dead business, and zero lines left, and I still haven't reached for my coat.",
        "",
        "Instead of placing the ring on the window sill, Hannah reaches past his wrist and sets the silver band cleanly on the glass coaster beside the lamp, completely off the board.",
        "",
        "HANNAH",
        f"No toggle switch tonight. No ring rule, no reporter notebook, no counting points. {sc('W', 'object', 'obj_silver_ring', 50, {'spatial_location': 'glass_coaster_beside_terrace_lamp', 'ownership_possession': 'set_aside_off_active_board'}, 'Hannah removes the silver ring from play by mutual unscripted choice')} {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 50, {'activation_status': 'active -> suppressed', 'intensity_level': 'consciously_set_aside_for_unscripted_intimacy'}, 'Both adults consciously suspend the tell-inversion game to meet without leverage', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "She closes the last few inches between them, resting her open palm flat against the cotton collar at his collarbone. Her voice drops low, steady, and completely unperformed.",
        "",
        "HANNAH",
        f"Then stop talking like you're still negotiating a room, Roman, and come here. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'emotional': 'candid_threshold_weighing -> unguarded_mutually_chosen_intimacy', 'social_relational': 'chooses_unscripted_night_with_roman'}, 'Hannah steps across the intimate threshold with full adult agency and zero performance')}",
        "",
        "Her fingers curl lightly into his shirt collar as she tilts her chin up to meet him. One touch of her left hand clicks the brass terrace lamp dark, leaving only the soft gold glow of the distant Strip across their silhouettes as the last inch between them disappears.",
        "",
        "FADE TO BLACK.",
    ])
    b15 = {
        "turn_metadata": {
            "beat_id": 15,
            "scene_title": "Nothing on the Table",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-25T21:40:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 9:40 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 25 minutes",
            "calendar_check": "Strategic time-skip +8h25m monotonically from Sunday 13:15:00Z to Sunday 21:40:00Z; continuous inside quiet late-night Vegas penthouse.",
            "why_cut_here": "Executes the 50% non-graphic literary sensual subtext -> crisp HBO fade-to-black beat: cuts cleanly at the exact moment the silver ring is set off the board and the brass lamp clicks dark.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Hannah's uncoerced, unscripted choice without any frame; Hannah wants to drop both her journalist armor and his truth-toggle game for one honest night.",
                    "what_if_they_fail": "If either plays a game or pulls a tactic, the night collapses back into Vegas transaction; staying also carries a real Monday editorial disclosure cost for Hannah.",
                    "why_now": "Eight hours off the clock, wine nearly gone, and the last quiet night before Monday's New York reckoning.",
                },
                "value_charge_flip": "guarded mutual leverage: held -> consciously surrendered into unscripted intimacy (with real Monday editorial cost acknowledged aloud)",
                "active_opposition_and_clock": "Monday 9 AM Pacific Monthly conflict-of-interest disclosure + unseen offscreen Tarek/Dante lobby surveillance firing tonight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Authentic intimacy feels infinitely heavier—and riskier—than manufactured Vegas allure because it carries real professional and emotional stakes. SHOULD: Both adults want one night where nobody is scoring, recording, or selling.",
            "pressure_and_dilemma": "Crossing the threshold tonight is completely honest and deeply earned, yet it makes Hannah professionally vulnerable to the exact conflict-of-interest trap Tarek is already trying to spring offscreen.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Quiet in the room; offscreen Tarek is actively weaponizing Roman's abandonment of Velvet.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Fully disarmed—zero stage framing, zero pull-away games, total transparency.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Hannah deliberately sets the silver ring onto the coaster off the active board (`active -> suppressed`), suspending the rule by mutual adult consent.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's anonymity and Valeria's casino boundary remain intact while Hannah steps off the clock.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Unseen by either person in the penthouse, Tarek's offscreen retaliation clock is ticking toward an 11:18 PM upload to New York.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Staying tonight means filing an editorial conflict-of-interest disclosure with Claire Bennett tomorrow", "Roman used zero techniques and gave her a clean door"],
                    "falsely_believes": ["She still controls the timing of her own disclosure to Claire Bennett tomorrow morning"],
                    "hides": ["How deeply relieved she is to be seen without having to outsmart the room"],
                    "must_not_know": ["A bribed lobby clerk already captured a timestamped 8:15 PM elevator still when she returned from picking up wine and noodles"],
                    "nested_tom": ["Hannah believes Roman knows she is risking her byline by choosing to stay."],
                },
                "npc_tarek": {
                    "knows": ["Dante's $500 casino-lobby contact just texted him a crisp 8:15 PM elevator security still showing Hannah entering Roman's penthouse lift carrying wine and takeout"],
                    "falsely_believes": ["This elevator photo proves Hannah and Roman colluded to kill Apex Social"],
                    "hides": ["Already drafting the anonymous midnight email to Claire Bennett combining the Rio 2024 Dropbox link with the 8:15 PM elevator still"],
                    "must_not_know": ["Roman already confessed Rio on Hannah's tape at 10 AM"],
                    "nested_tom": ["Tarek believes Claire Bennett will immediately kill Hannah's story and treat Tarek as the only honest whistleblower."],
                },
                "npc_valeria": {
                    "knows": ["Dante Morales is banned from her lounge"],
                    "falsely_believes": ["Her security staff is completely clean and loyal"],
                    "hides": ["Quietly glad she won't have to watch Roman run another hollow nightclub floor"],
                    "must_not_know": ["One of the building's night-shift security clerks sold an elevator still of Hannah to Dante Morales"],
                    "nested_tom": ["Valeria believes Hannah already left the penthouse before dinner."],
                },
            },
            "cause_and_effect": "Beat 14 off-the-clock invitation -> Because Roman refuses every seduction tactic and puts the choice completely in Hannah's hands, she sets the silver ring off the active board and crosses into unscripted intimacy -> Offscreen, Tarek receives the 8:15 PM lobby elevator still from Dante's bribed clerk, turning this exact night into a lethal weapon for Beat 16.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver breathless romance clichés or forget completely about her career.",
                    "original_chosen_reaction": "Name the exact Monday-morning conflict-of-interest disclosure cost aloud with dry clarity, contrast loud four-thousand-dollar theater against cold lo mein, set the ring physically off the board, and choose closeness cleanly.",
                    "new_light_reframe": "Elevates the intimate threshold into mature, unsentimental HBO drama where desire and real-world consequence live in the same breath.",
                    "voice_fingerprint_check": "Intelligent, grounded, understatedly sensual ('conflict-of-interest disclosure', 'cold lo mein', 'stop talking like you're still negotiating a room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total quiet where his usual room-reading radar used to hum—unfamiliar and deeply grounding.",
                    "whole_life_pressure": "Monday morning rent and press fallout waiting nine hours away.",
                    "sensory_perceptions": {
                        "sight": "Amber and violet Strip glow washing across the tall glass; silver ring resting flat on the glass coaster.",
                        "hearing": "Soft click of the brass lamp switch; quiet hum of the city far below.",
                        "touch_and_kinesthetics": "Warmth of Hannah's open palm flat against his cotton collar.",
                        "smell": "Pinot Noir, cool night glass, faint cedar soap.",
                        "taste": "Red wine.",
                    },
                    "triggered_memories": ["Realizing for the first time since his twenties that silence in a room with someone else doesn't need to be filled."],
                    "emotions": {
                        "surface_emotion": "still_unperformed_presence",
                        "hidden_underlying_emotion": "quiet_awe_at_being_chosen_without_the_armor",
                    },
                    "needs": ["Meet her honestly with zero performance"],
                    "intentions": "Awaiting player move after the fade to black.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Every intellectual defense lowered intentionally, not out of naivety but clear-eyed choice.",
                    "whole_life_pressure": "Knows she will have to call Claire Bennett at 9 AM Monday and surrender the byline if necessary.",
                    "sensory_perceptions": {
                        "sight": "Strip horizon softening into gold bokeh as the terrace lamp clicks dark.",
                        "hearing": "Quiet evening air; low cadence of Roman's voice.",
                        "touch_and_kinesthetics": "Cool travertine beneath her heels; warm cotton of Roman's collar under her fingers.",
                        "smell": "Red wine and clean cotton.",
                        "taste": "Dry Pinot Noir.",
                    },
                    "triggered_memories": ["Walking out of a loud New York press party years ago just to sit on a quiet stoop with somebody real."],
                    "emotions": {
                        "surface_emotion": "composed_warmth",
                        "hidden_underlying_emotion": "fierce_unhurried_desire_and_relief",
                    },
                    "needs": ["Drop the scoreboard completely for one honest night"],
                    "intentions": "Close the distance with Roman and let tomorrow wait until morning.",
                    "internal_monologue": "Claire is going to lecture me for twenty minutes tomorrow morning, and I don't care. Four thousand dollars buys a loud lie in this town; standing here in the quiet with nothing left on the table feels like the only real thing in Nevada.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, bitter exhilaration as the two pieces—the Rio archive and the 8:15 PM elevator photo—snap together.",
                    "whole_life_pressure": "Waiting on the Dropbox upload to finish at 96%.",
                    "sensory_perceptions": {
                        "sight": "Grainy timestamped security still of Hannah Cole stepping into Roman's penthouse elevator at 20:15:11.",
                        "hearing": "Hotel mini-fridge humming in the corner.",
                        "touch_and_kinesthetics": "Thumb hovering over the Send button on a burner email account.",
                        "smell": "Cold room air.",
                        "taste": "Stale coffee.",
                    },
                    "triggered_memories": ["Roman telling him at the kitchenette that he loved mirrors inside mirrors."],
                    "emotions": {
                        "surface_emotion": "icy_triumph",
                        "hidden_underlying_emotion": "hollow_burn_of_scoring_revenge_in_an_empty_motel",
                    },
                    "needs": ["Send the Rio archive and elevator photo straight to Claire Bennett before midnight New York time"],
                    "intentions": "Transmit the full package at 11:18 PM Vegas time and offer Claire an 8:00 AM Monday on-the-record call.",
                    "internal_monologue": "Eight-fifteen p.m. carrying wine into Roman's penthouse elevator. Enjoy your honest little victory, partner. Let's see how Pacific Monthly likes a compromised reporter sitting on fourteen gigs of Rio fraud.",
                    "offscreen_activity": "Receives the 8:15 PM lobby elevator still from Dante Morales's paid clerk and queues the anonymous Rio 2024 Dropbox link plus photo to email Claire Bennett.",
                },
            ],
        },
        "screenplay_beat": {"script": s15},
        "player_handoff": {
            "active_dilemma": "The terrace lamp clicked dark and the silver ring is off the board. Two hours later, in the quiet aftermath of the fade-to-black, Hannah is awake by the bedroom window as her phone begins to vibrate.",
            "prompt": "Step into the crisp HBO aftermath at 11:55 PM. How do you meet Hannah in the quiet bedroom light before she checks her buzzing phone?",
        },
    }
    beats.append((p15, b15))

    # =========================================================================
    # BEAT 16: Cliffhanger — The New York Timestamp (Penthouse Bedroom, 11:55 PM)
    # 50% CRISP HBO FADE-TO-BLACK AFTERMATH -> CHUNK 3 CLIFFHANGER
    # =========================================================================
    p16 = (
        "Fade in two hours and fifteen minutes later, Sunday 11:55 PM, in the quiet amber glow of the penthouse bedroom. "
        "I walk back from the kitchen with two glasses of cold water, hand one to Hannah where she sits tucked on the window bench in my charcoal cotton shirt, "
        "and sit on the edge of the mattress opposite her without glancing at her buzzing phone on the nightstand: "
        "\"Water's cold. Tell me straight before you look at that screen: are you already dreading the nine a.m. disclosure call to New York, "
        "or does a quiet room in Vegas feel worth the price of the ticket for once?\""
    )
    s16 = "\n".join([
        "FADE IN:",
        "",
        "INT. PENTHOUSE BEDROOM - NIGHT",
        "",
        "Strip neon casts pale amber slats across rumpled white linen. HANNAH sits tucked on the low window bench wearing Roman's oversized charcoal cotton shirt, knees drawn up against the cool desert glass. Her phone vibrates three rapid times on the nightstand.",
        "",
        "Roman hands her a glass of cold water without looking at the lit screen and sits on the mattress edge opposite her.",
        "",
        "ROMAN",
        f"Water's cold. Tell me straight before you look at that screen: are you already dreading the nine a.m. disclosure call to New York, or does a quiet room in Vegas feel worth the price of the ticket for once? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'penthouse_bedroom'}, 'Roman meets Hannah cleanly in the quiet post-intimacy aftermath')}",
        "",
        "Hannah takes a slow sip, resting the cool glass against her knee, a soft, unguarded smile warming her voice.",
        "",
        "HANNAH",
        f"Ask me again after Claire yells at me for twenty minutes, Halek. Right now? Worth every dime. Weirdest part is I don't even feel like taking notes. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'location': 'penthouse_bedroom', 'emotional': 'unguarded_mutually_chosen_intimacy -> peaceful_unperformed_closeness'}, 'Hannah shares quiet unperformed stillness in the aftermath')}",
        "",
        "Her phone buzzes twice more across the walnut nightstand. Hannah exhales lightly, reaches over, and lifts the glowing screen.",
        "",
        "Her posture stiffens an inch. The pale blue light flattens across her face as her thumb scrolls down a forwarded email from CLAIRE BENNETT.",
        "",
        "HANNAH",
        f"Roman. Don't move. That's Claire. Subject line says 'URGENT - Rio 2024 Payout Ledger and Source Conflict.' Timestamped eleven-eighteen tonight from an anonymous Dropbox account. {sc('N', 'rule_or_effect', 'trg_ledger_inversion_gambit', 100, {'activation_status': 'active -> firing', 'intensity_level': 'rio_2024_dropbox_and_elevator_still_delivered_to_ny_editor'}, 'Tarek scorched-earth leak hits Claire Bennett in New York with Rio 2024 files and elevator surveillance', trigger_id='trg_ledger_inversion_gambit', targets=['npc_tarek', 'npc_gavin', 'npc_dennis'])}",
        "",
        "She scrolls one thumb-width further and goes dead still, setting her water glass cleanly down onto the window sill.",
        "",
        "HANNAH",
        f"He didn't just send the Rio videos and promoter wire sheets, Roman. Tarek offered Claire an on-the-record interview at eight a.m. tomorrow. And attached at the bottom of Claire's email is a high-res security camera still of me stepping into your penthouse elevator at eight-fifteen tonight carrying takeout and wine. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'emotional': 'peaceful_unperformed_closeness -> razor_alert_betrayal_shock', 'knowledge_gained': 'claire_bennett_received_rio_2024_archive_and_815pm_elevator_still'}, 'Hannah discovers both the Rio archive dump and the leaked casino elevator surveillance still')}",
        "",
        "Hannah turns fully toward Roman in the amber bedroom light, her journalist focus snapping back into cold, crystalline clarity.",
        "",
        "HANNAH",
        f"Claire's note says call her at seven a.m. before she pulls my byline and hands the whole Velvet investigation to the metro desk. Now listen to me carefully, Roman. That elevator frame came straight off a casino-side security feed. Tarek got escorted off property at nine-fifty this morning. So either Valeria didn't walk away clean, or Tarek bought somebody on her floor. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 75, {'activation_status': 'suppressed -> active', 'intensity_level': 'ny_editorial_crisis_and_surveillance_breach_live'}, 'New York conflict crisis snaps Hannah professional guard back online immediately', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])} {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_8am_monday_press_offensive_armed'}, 'Tarek 8 AM Monday interview threat escalates the brand war to national print', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "She sets the glowing phone face up on the white linen between them, the grainy elevator still staring up into the dim room.",
        "",
        "HANNAH",
        f"Seven hours until Claire calls, eight hours until Tarek goes on the record. No silver ring on the table this time, Roman. Tell me who leaked that camera still, and tell me what's actually on those fourteen gigabytes from Rio before my career goes up in smoke with yours. {sc('W', 'object', 'obj_elevator_still_email', 75, {'spatial_location': 'penthouse_bedroom_linen', 'functional_or_digital_state': 'claire_bennett_7am_ultimatum_plus_rio_archive_live'}, 'Claire Bennett midnight email exposes the Rio dump and 8:15 PM elevator still')}",
    ])
    b16 = {
        "turn_metadata": {
            "beat_id": 16,
            "scene_title": "The New York Timestamp",
            "location_id": "loc_penthouse_bedroom",
            "in_world_timestamp": "2026-10-25T23:55:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026 | 11:55 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances +2h15m monotonically from 21:40:00Z to 23:55:00Z; cuts from FADE TO BLACK directly into penthouse bedroom aftermath.",
            "why_cut_here": "Executes the 50% crisp HBO fade-to-black aftermath and slams into a high-voltage Chunk 2 finale cliffhanger: Tarek's 11:18 PM Rio dump plus a leaked 8:15 PM casino elevator surveillance still just hit Claire Bennett's inbox in New York with a 7:00 AM ultimatum.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants the full truth about what is on the 14GB Rio archive and who leaked the casino security still before Claire Bennett kills her byline at 7 AM; Roman wants to protect Hannah's credibility and expose the leak before Tarek's 8 AM interview.",
                    "what_if_they_fail": "Hannah loses her byline and reputation at Pacific Monthly, Valeria's casino security breach goes nuclear, and Tarek hijacks the national narrative at 8 AM Monday.",
                    "why_now": "Seven hours until Claire Bennett's 7:00 AM New York ultimatum and eight hours until Tarek's 8:00 AM interview.",
                },
                "value_charge_flip": "rare unscripted peace: + -> shattered by past Rio ledger and surveillance leak",
                "active_opposition_and_clock": "7:00 AM Claire Bennett byline ultimatum (7h 05m away) + 8:00 AM Tarek on-the-record interview + bribed casino-side security leak.",
                "someone_behaves_badly": "Tarek weaponizes an illicit 8:15 PM lobby surveillance photo alongside the 2024 Rio files to destroy both Roman and Hannah's professional integrity simultaneously.",
            },
            "core_problem": "IS: One genuine, unscripted night in Vegas was just turned into weaponized blackmail aimed at Hannah's career by an inside security leak. SHOULD: Roman must decide how to face Valeria over the leaked camera still and what buried truths remain inside the 2024 Rio drive before 7:00 AM.",
            "pressure_and_dilemma": "Confront Valeria at midnight (risking blowing up the casino peace if she's innocent or exposing a rogue clerk on Dante's payroll) while telling Hannah every remaining ugly detail on the 14GB Rio archive before 7 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Escalates to national print: Tarek's 8:00 AM Monday interview aims to frame Roman as a fraud who seduced his own reporter.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Snaps back online (`suppressed -> active`) under intense career peril: Hannah needs total, zero-spin truth about the 14GB Rio files right now.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Ring remains off the board in the living room; Hannah explicitly states there is no game toggle now—only survival and truth.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Directly threatened! If Claire pulls Hannah's byline and hands the Velvet piece to the metro desk, Dennis's first-name-only shield and Valeria's casino anonymity could collapse completely.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Peak detonation: Tarek's hard-invariant scorched-earth retaliation just hit Claire Bennett in New York.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Claire Bennett received an anonymous 11:18 PM Dropbox dump of 2024 Rio videos and payout sheets", "Tarek offered Claire an 8:00 AM Monday interview", "An 8:15 PM security still of her entering Roman's penthouse elevator was attached", "Claire gave her a 7:00 AM ultimatum before pulling her byline"],
                    "falsely_believes": ["Valeria herself may have leaked the elevator still to sabotage the piece"],
                    "hides": ["Cold knot of fear that one honest night might actually cost her the career she spent eight years building"],
                    "must_not_know": ["That Dante Morales bribed a night-shift security clerk behind Valeria's back"],
                    "nested_tom": ["Hannah believes Claire thinks Roman manipulated her into bed to bury the Rio story."],
                },
                "npc_tarek": {
                    "knows": ["His anonymous 11:18 PM email and 8:15 PM elevator still landed cleanly in Claire Bennett's inbox"],
                    "falsely_believes": ["Roman and Hannah are panicking blindly right now and have no way to trace the lobby clerk"],
                    "hides": ["The $500 Zelle payment to the lobby clerk went through Dante Morales's burner phone"],
                    "must_not_know": ["Roman already confessed the core Rio promoter story on Hannah's 10 AM tape"],
                    "nested_tom": ["Tarek believes Claire Bennett will grant him hero-whistleblower immunity at 8:00 AM."],
                },
                "npc_valeria": {
                    "knows": ["Nothing yet about the midnight email to Claire Bennett"],
                    "falsely_believes": ["Her security team kept the floor clean all Sunday"],
                    "hides": ["Still worried about Tuesday's host compliance review"],
                    "must_not_know": ["One of her own night-shift clerks sold an 8:15 PM elevator still to Dante Morales, putting her casino directly in Pacific Monthly's crosshairs"],
                    "nested_tom": ["Valeria believes Roman and Hannah are done for the weekend."],
                },
                "npc_dennis": {
                    "knows": ["Landed safely back in San Jose"],
                    "falsely_believes": ["His story is safely protected under Hannah's first-name-only agreement"],
                    "hides": ["Feels genuinely hopeful for the first time in a year"],
                    "must_not_know": ["Hannah's byline—and his source protection—could be handed over to an aggressive New York metro reporter at 7:00 AM"],
                    "nested_tom": ["Dennis believes Hannah is editing a fair piece."],
                },
            },
            "cause_and_effect": "Beat 15 unscripted night -> Because Hannah chose to stay after 8:15 PM while Tarek's retaliation clock fired offscreen, Claire Bennett receives both the 14GB Rio 2024 dump and a leaked casino elevator still at 11:18 PM -> Peace shatters into a lethal seven-hour race before 7:00 AM that threatens Hannah's career, Dennis's anonymity, and Valeria's casino floor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Accuse Roman hysterically of setting up the camera himself or burst into tears.",
                    "original_chosen_reaction": "Transition cleanly from warm, wry post-intimacy stillness into razor-sharp investigative command—deducing immediately that the camera still came from casino security and demanding total truth about Rio before 7 AM.",
                    "new_light_reframe": "Honors Hannah's formidable intelligence and sets up an electrifying collaborative crisis for Chunk 3.",
                    "voice_fingerprint_check": "Crisp, clear-headed journalist urgency ('pulled my byline', 'metro desk', 'casino-side security feed', 'fourteen gigabytes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Protective fury flashing beneath cool strategic focus as Tarek drags Hannah's career into his war.",
                    "whole_life_pressure": "Seven hours until 7:00 AM New York time; Valeria is likely still awake on the late casino shift.",
                    "sensory_perceptions": {
                        "sight": "Grainy elevator security still glowing up from the rumpled white linen; Hannah's steady, unforgiving gaze in the amber slats.",
                        "hearing": "Distant desert wind pressing against the balcony slider; quiet hum of the penthouse.",
                        "touch_and_kinesthetics": "Cool mattress edge under his palms; faint chill rising in the bedroom.",
                        "smell": "Clean cotton linen and cool night air.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Remembering every single file inside that March 2024 Rio folder—and realizing one receipt in there could still implicate Valeria's own former floor manager."],
                    "emotions": {
                        "surface_emotion": "razor_focused_stillness",
                        "hidden_underlying_emotion": "fierce_determination_not_to_let_tarek_burn_hannah_or_dennis",
                    },
                    "needs": ["Give Hannah total truth about the 14GB Rio archive", "Trace the casino security camera leak through Valeria before 7:00 AM"],
                    "intentions": "Awaiting player move to launch Chunk 3.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker snapping back into survival overdrive—needs zero spin from Roman right now.",
                    "whole_life_pressure": "Seven hours to save an eight-year journalism career and keep Dennis's anonymity out of the metro desk's hands.",
                    "sensory_perceptions": {
                        "sight": "Blue phone glare cutting across the white sheets; Roman's face steady in the amber light.",
                        "hearing": "Quiet ticking of the nightstand clock.",
                        "touch_and_kinesthetics": "Oversized cotton cuff bunched around her wrist; cool window sill beside her hip.",
                        "smell": "Fresh cotton and faint wine from earlier.",
                        "taste": "Cold water turned metallic with adrenaline.",
                    },
                    "triggered_memories": ["Watching a colleague in Manhattan get quietly sidelined for two years over an undisclosed source relationship."],
                    "emotions": {
                        "surface_emotion": "icy_operational_focus",
                        "hidden_underlying_emotion": "acute_fear_that_this_one_honest_night_will_destroy_her_byline",
                    },
                    "needs": ["Know every ugly detail inside the 2024 Rio folder before speaking to Claire at 7 AM", "Find out immediately who pulled that casino elevator still"],
                    "intentions": "Hold Roman to total candor right now and decide whether they call Valeria tonight.",
                    "internal_monologue": "Eight-fifteen p.m. That camera angle is straight out of a casino-grade security console. If Claire pulls my byline and hands Dennis's tape to the metro desk, everybody gets burned. Tell me the whole truth about Rio right now, Roman, because we have seven hours.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Wired sleeplessness waiting for Claire Bennett's reply.",
                    "whole_life_pressure": "Flight credit expiring; needs this interview to salvage leverage.",
                    "sensory_perceptions": {
                        "sight": "Sent-mail folder showing the 11:18 PM message delivered cleanly.",
                        "hearing": "Ceiling fan clicking slowly above his motel bed.",
                        "touch_and_kinesthetics": "Restless knee bouncing under the sheets.",
                        "smell": "Motel carpet.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Roman shutting the penthouse kitchenette door after the canary bounce alert."],
                    "emotions": {
                        "surface_emotion": "wired_satisfaction",
                        "hidden_underlying_emotion": "gnawing_emptiness_sitting_alone_with_thirty_unsold_binders",
                    },
                    "needs": ["Lock the 8:00 AM Monday call with Pacific Monthly"],
                    "intentions": "Keep his burner phone volume on maximum through the night.",
                    "internal_monologue": "Claire Bennett opened the Dropbox link twelve minutes ago. Let Roman try talking his way out of an elevator photo and fourteen gigs of Rio.",
                    "offscreen_activity": "Sees a Dropbox download notification from a Manhattan IP address and sets his burner alarm for 7:30 AM ahead of his proposed 8:00 AM interview.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Exhausted after a fourteen-hour Sunday shift, completely unaware a clerk on her floor just sold security footage.",
                    "whole_life_pressure": "Compliance review with casino executives in thirty-six hours.",
                    "sensory_perceptions": {
                        "sight": "Empty VIP floor lights dimming to cleaning level.",
                        "hearing": "Vacuum drone far down the carpet.",
                        "touch_and_kinesthetics": "Sore arches stepping out of her heels behind her office desk.",
                        "smell": "Floor polish and stale champagne.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Signing off on her night-shift clerk roster without double-checking temporary Annex badge logs."],
                    "emotions": {
                        "surface_emotion": "tired_relief",
                        "hidden_underlying_emotion": "lingering_unease_over_tarek_elevator_threat",
                    },
                    "needs": ["Finish closing paperwork and go home to sleep"],
                    "intentions": "Lock up the VIP office around 12:30 AM unless her phone rings first.",
                    "internal_monologue": "Long weekend. Dante's banned, Roman retired the circus, and hopefully New York never hears my lounge's name.",
                    "offscreen_activity": "Wraps up Sunday closing tabs inside her VIP back office, completely unaware a night-shift Annex clerk sold the 8:15 PM elevator still to Dante Morales.",
                },
            ],
        },
        "screenplay_beat": {"script": s16},
        "player_handoff": {
            "active_dilemma": "Tarek just emailed Claire Bennett fourteen gigabytes of March 2024 Rio files plus a leaked 8:15 PM casino elevator security still of Hannah—triggering a 7:00 AM byline ultimatum that also threatens Dennis's source shield and Valeria's casino floor.",
            "prompt": "With seven hours before Claire calls and eight before Tarek's 8:00 AM interview, what do you disclose to Hannah about the 2024 Rio archive, and how do you confront Valeria over the leaked camera still tonight?",
        },
    }
    beats.append((p16, b16))

    return beats


def main() -> None:
    # Load reproducibly from Chunk 1 checkpoint (beat_count == 8).
    # If re-running after Chunk 2 was already saved, rebuild Chunk 1 cleanly first so runs stay idempotent.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 8:
            import build_chunk_01

            build_chunk_01.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_01

        build_chunk_01.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 8, f"Expected Chunk 1 checkpoint beat_count == 8, got {engine.beat_count}"

    beats = build_chunk_02_beats()
    assert len(beats) == 8, f"Expected 8 beats in Chunk 2, got {len(beats)}"

    chunk2_visible_words = 0
    chunk2_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=9):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        print(
            f"Beat {offset:02d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} metrics={v.metrics}"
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

        rec = engine.apply_beat(player_input, beat_json)
        chunk2_visible_words += rec["visible_words"]
        chunk2_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            **v.metrics,
        })

    assert engine.beat_count == 16, f"Expected 16 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 16, f"Expected 16 beat_log entries, got {len(engine.beat_log)}"

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=3,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_03_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active", "suppressed")
    ]
    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "chunk_02_beats": len(beats),
        "chunk_02_visible_words": chunk2_visible_words,
        "chunk_02_words_with_notes": chunk2_words_with_notes,
        "total_visible_words_all_16": total_visible_words,
        "total_words_with_notes_all_16": total_words_with_notes,
        "approx_visible_tokens_all_16": sp_info["approx_visible_tokens"],
        "active_or_suppressed_triggers_count": len(active_triggers),
        "all_triggers": {tid: tr.status for tid, tr in engine.triggers.items()},
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "qa_items": qa_info["total_qa_items"],
        "per_beat_metrics": per_beat_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_02.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": str(sp_info["out_path"]),
            "benchmark_qa": str(qa_info["out_path"]),
            "chunk_03_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 02 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
