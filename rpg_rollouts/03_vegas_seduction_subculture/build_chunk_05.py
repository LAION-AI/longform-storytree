#!/usr/bin/env python3
"""Build & Validate Chunk 5 (Beats 41-52) of 'The Velvet Routine' (03_vegas_seduction_subculture).

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 4 checkpoint (beat_count == 40)
- Auto-rebuilds via build_chunk_04.py if beat_count != 40 for 100% reproducibility
- Validates every beat (Beats 41-52) via validate_beat() asserting 0 errors, 0 warnings, and 350-500 clean words
- Applies 12 sequential Act III beats across Friday San Francisco -> Saturday Phoenix/Scottsdale legal & workshop collision -> Sunday evening high-stakes showdown on the brink of the Season 1 Finale
- Plants 2 new complex conditional legal/social triggers (trg_scottsdale_subpoena_shield, trg_phoenix_daylight_compact)
- Appends a crisp ~120-word factual chronicle entry to engine.arc_summaries
- Saves updated world_state.json & beats.jsonl (52 cumulative beats)
- Exports FULL_SCREENPLAY.fountain (all 52 beats), benchmark_qa.jsonl, and chunk_06_handoff.md
"""

from __future__ import annotations

import json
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
from rpg_pipeline.state_engine import RPGStateEngine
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


def build_chunk_05_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_input, beat_json) turns for Chunk 5 (Beats 41-52)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 41: Opening Situation — Coffee, Galleys, and the Old Bet
    # =========================================================================
    p41 = (
        "I set my coffee mug down beside the open galley PDF without touching Hannah's laptop keyboard, "
        "pull my phone back across the sunlit wood, and tap through to a noon economy ticket from SFO to Phoenix using two hundred forty dollars out of my remaining three thousand one hundred eighty. "
        "Then I meet Hannah's steady look across the table and lay out the only clean play on the board: "
        "\"I am flying into Phoenix at noon on my own ticket, Hannah. Not to beg Delgado's venue owner and not to lean on your press badge. "
        "I am filing a sworn Arizona anti-SLAPP declaration using strictly public Clark County filings, Judge Castellano's stamped order and Tarek's notarized recall certificate, so Pacific Monthly's insurers never have to touch your raw notes. "
        "Keep every line of my March sixteenth Rio quote in section three, keep your ethics wall airtight, and tell me before nine o'clock: do you want me out on the stairwell when Manhattan dials in?\""
    )
    s41 = "\n".join([
        "INT. HANNAH'S NOE VALLEY KITCHEN - MORNING",
        "",
        "Bright coastal light cuts across the wooden table, gleaming on Hannah's open laptop and Roman's phone confirmation for a noon SFO-to-Phoenix economy seat. HANNAH leans back in her charcoal cardigan, mug resting beside the red-flagged Manhattan legal banner.",
        "",
        "ROMAN",
        f"I am flying into Phoenix at noon on my own ticket, Hannah. Not to beg Delgado's venue owner and not to lean on your press badge. I am filing a sworn Arizona anti-SLAPP declaration using strictly public Clark County filings, Judge Castellano's stamped order and Tarek's notarized recall certificate, so Pacific Monthly's insurers never have to touch your raw notes. Keep every line of my March sixteenth Rio quote in section three, keep your ethics wall airtight, and tell me before nine o'clock: do you want me out on the stairwell when Manhattan dials in? {sc('W', 'person_or_agent', 'pc_roman', 50, {'emotional': 'quiet_unperformed_presence -> sharp_daylight_resolve', 'knowledge_gained': 'booked_noon_sfo_to_phoenix_economy_flight_for_240_leaving_2940_in_checking'}, 'Roman commits to fighting Scottsdale strictly on public Clark County records without breaching Hannah ethics wall')}",
        "",
        "Hannah sets her ceramic mug beside the saucer, a dry, sharp grin cutting across her morning fatigue.",
        "",
        "HANNAH",
        f"Yes, Halek, you take your coffee onto the back landing at eight-fifty-five sharp unless Arthur Glick explicitly puts you on a recorded counsel bridge as a named co-defendant. Claire catches wind of you whispering strategy over my shoulder, my six-month probation turns into a pink slip before lunch. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'sharp_grounded_amusement -> razor_focused_professional_boundary'}, 'Hannah enforces strict physical separation ahead of Pacific Monthly libel counsel call')}",
        "",
        "She taps the bare wooden table beside his empty left ring finger, eyes bright with unsentimental irony.",
        "",
        "HANNAH",
        f"Funny how seven days works, isn't it? Last Friday night you leaned over a blackjack terrace rail betting Tarek prime rib at Carbone that you could fly without instruments. Now the hammered silver ring is sitting in a Vegas trash tray, you have twenty-nine hundred dollars left after airfare, and you're flying economy into Scottsdale to defend a magazine piece that prints your worst quote verbatim in section three. {sc('N', 'rule_or_effect', 'trg_status_mirror', 25, {'activation_status': 'active -> firing', 'intensity_level': 'beat_one_blackjack_terrace_wager_echoes_against_scottsdale_daylight_fight'}, 'Hannah recalls the original blackjack terrace wager as Roman stakes his last savings on daylight truth', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Her phone chimes once with a Manhattan calendar update from Arthur Glick, Pacific Monthly's senior libel litigator. Hannah reads the three-line agenda and looks back up, expression turning serious.",
        "",
        "HANNAH",
        f"Do not walk onto that Phoenix plane underestimating what Dante just hired. Bradford Keene is not Owen Kowalski out of a Henderson strip mall. Keene litigates Arizona defamation injunctions for resort developers. He knows he cannot win a trial against verified bank records. He is trying to scare our liability carrier into trimming section four before Monday's six a.m. print lock, or force discovery on my raw audio so Dennis's real name hits a public docket. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 25, {'activation_status': 'active -> firing', 'intensity_level': 'scottsdale_litigation_threatens_raw_audio_discovery_of_dennis'}, 'Hannah warns that Bradford Keene may weaponize Arizona discovery to expose Dennis and Valeria', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "She closes the galley tab cleanly and slides Roman's printed Clark County docket sheet an inch back across the wood.",
        "",
        "HANNAH",
        f"One more hard truth before Glick calls, Roman. Tarek owes Clark County two thousand five hundred dollars in sanctions by five o'clock today, and he is broke. Your whole Arizona anti-SLAPP shield rests on Tarek's sworn recall staying upright. Better hope Dante's lawyer isn't already knocking on Tarek's motel door with a checkbook. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 25, {'activation_status': 'active -> firing', 'intensity_level': 'manhattan_libel_counsel_call_looms_with_tarek_sanction_vulnerability_exposed'}, 'Hannah flags Tarek Friday sanction deadline as the single fracture point in Pacific Monthly defense', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
    ])
    b41 = {
        "turn_metadata": {
            "beat_id": 41,
            "scene_title": "Coffee, Galleys, and the Old Bet",
            "location_id": "loc_noe_valley_kitchen",
            "in_world_timestamp": "2026-10-30T07:35:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 7:35 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances +20m monotonically from Friday 2026-10-30T07:15:00Z to 2026-10-30T07:35:00Z inside Hannah's Noe Valley kitchen.",
            "why_cut_here": "Cuts on Hannah pinpointing the lethal structural vulnerability in Roman's plan: Tarek owes $2,500 in Clark County sanctions by 5:00 PM today, making Tarek's sworn recall a prime bribery target for Dante's Scottsdale attorney.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to defend both section four and his honest Phoenix workshop strictly on public Clark County records without endangering Hannah's probation; Hannah wants an airtight ethics wall during Glick's 9:00 AM call and zero illusions about Bradford Keene's tactics.",
                    "what_if_they_fail": "Arthur Glick cuts section four to appease insurers, or Keene pierces Hannah's raw audio to unmask Dennis and Valeria.",
                    "why_now": "Manhattan libel counsel convenes in 85 minutes, Roman's Phoenix flight boards at noon, and Tarek's $2,500 court sanction expires at 5:00 PM today.",
                },
                "value_charge_flip": "morning solidarity: steady -> sharply exposed to Arizona subpoena risk and Tarek's 5:00 PM cash desperation",
                "active_opposition_and_clock": "85 minutes to Arthur Glick's libel call; 4h 25m to SFO departure; 9h 25m to Tarek's $2,500 Clark County sanction cutoff.",
                "someone_behaves_badly": "Hannah briskly banishes Roman to the cold back landing for the 9:00 AM Manhattan call rather than soften her probation boundary by a single inch.",
            },
            "core_problem": "IS: Fighting cleanly on public court filings leaves Roman's entire Arizona legal shield dependent on a broke, bitter former partner who owes $2,500 by 5:00 PM. SHOULD: Integrity should stand on its own without being held hostage by Tarek's survival reflexes.",
            "pressure_and_dilemma": "Spend $240 of his last $3,180 flying straight into Scottsdale's legal crossfire while keeping strict editorial distance from Hannah, OR stay in San Francisco and watch insurers gut section four while Delgado buries his honest Phoenix workshop.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Hannah explicitly invokes Beat 1's blackjack terrace wager and abandoned silver ring as Roman risks his last savings on unscripted daylight accountability.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Bradford Keene's Arizona litigation threatens to drag Hannah's raw audio into civil discovery, putting Dennis's real name and Valeria's casino directly in the crosshairs.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah enforces physical separation before the 9:00 AM call so Claire cannot accuse her of back-channel coordination with Roman.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman booked a noon economy flight to Phoenix leaving $2,940 in checking", "Arthur Glick joins Claire's 9:00 AM libel call", "Tarek owes $2,500 in Clark County sanctions by 5:00 PM today"],
                    "falsely_believes": ["Keene's morning filing is still just a standard pre-publication demand letter without an expedited subpoena attached"],
                    "hides": ["Quiet awe at watching Roman put his last cash on the line for a story that prints his worst Rio quote verbatim"],
                    "must_not_know": ["That Bradford Keene is finalizing an expedited Maricopa Rule 45 preservation subpoena targeting her raw recordings right now"],
                    "nested_tom": ["Hannah believes Roman knows Tarek will sell out again if Dante puts $2,500 cash on his motel hood."],
                },
                "npc_dante": {
                    "knows": ["Bradford Keene is preparing an 8:30 AM Maricopa pre-action discovery demand targeting Pacific Monthly's raw tape", "Tarek owes $2,500 by 5:00 PM today"],
                    "falsely_believes": ["Roman is still stuck in California licking his wounds over section three"],
                    "hides": ["Urgent dispatch of a Las Vegas cash courier to Tarek's Tropicana motel before noon"],
                    "must_not_know": ["That Roman already booked a noon flight straight into Phoenix"],
                    "nested_tom": ["Dante believes Arthur Glick will tell Claire to kill section four rather than fight an Arizona subpoena."],
                },
                "npc_tarek": {
                    "knows": ["He has $410 left in his checking account and owes Judge Castellano $2,500 by 5:00 PM today"],
                    "falsely_believes": ["Nobody in Las Vegas or Scottsdale will answer his calls anymore"],
                    "hides": ["Sick dread at spending the weekend in Clark County contempt custody"],
                    "must_not_know": ["That Bradford Keene's courier is already driving toward Tropicana Avenue with $2,500 cash"],
                    "nested_tom": ["Tarek believes Roman thinks Tarek is completely finished and harmless."],
                },
            },
            "cause_and_effect": "Beat 40 Scottsdale defamation and Phoenix freeze -> Because Roman books a noon Phoenix flight on public court records while respecting Hannah's probation wall, Hannah banishes him to the landing for the 9:00 AM call and flags Tarek's 5:00 PM $2,500 sanction as the lethal weak link -> The stage locks for Arthur Glick's Manhattan subpoena bombshell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Beg Roman not to go to Phoenix alone or offer to break her probation firewall to strategize together on the call.",
                    "original_chosen_reaction": "Send him briskly out to the back landing for the 9:00 AM call, tease him sharply with Beat 1's blackjack terrace wager, and surgically pinpoint Tarek's $2,500 Friday sanction as the exact place Keene will strike.",
                    "new_light_reframe": "Shows genuine adult partnership thrives on clear boundaries and ruthless strategic honesty rather than codependent rescue.",
                    "voice_fingerprint_check": "Sharp investigative edge ('pink slip before lunch', 'blackjack terrace rail', 'liability carrier', 'knocking on Tarek's motel door with a checkbook').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Beat 1's blackjack terrace bet echoed over morning coffee lands without sting, only crisp focus on protecting real people instead of a Strip reputation.",
                    "whole_life_pressure": "Bank balance just dropped to $2,940 after booking the $240 SFO-to-Phoenix fare; Marcus is waiting on an update about Saturday's twelve-person room.",
                    "sensory_perceptions": {
                        "sight": "Morning sun gleaming on the printed Clark County docket stamp beside two ceramic mugs.",
                        "hearing": "Soft chime of Hannah's Manhattan calendar alert and distant streetcar bell on 24th Street.",
                        "touch_and_kinesthetics": "Warm ceramic handle in his right hand; light weight of his bare left ring finger resting on the table.",
                        "smell": "Dark pour-over coffee and crisp cedar.",
                        "taste": "Clean roasted coffee.",
                    },
                    "triggered_memories": ["Leaning over the neon brass rail last Friday night while Tarek laughed about prime rib at Carbone."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_clarity",
                        "hidden_underlying_emotion": "sharp_alarm_at_hannah_warning_about_tarek_5pm_sanction_deadline",
                    },
                    "needs": ["Keep Hannah's ethics firewall spotless during the 9:00 AM call and learn what Arthur Glick demands before noon takeoff"],
                    "intentions": "Awaiting player move for the 8:55 AM Manhattan libel counsel bridge.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Journalistic discipline forces her to draw a physical wall before Manhattan calls even though she hates sending him out onto a chilly landing.",
                    "whole_life_pressure": "Arthur Glick's pre-call memo requires her raw interview log timestamped and verified before 9:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Roman's calm posture across the sunlit wood; the empty spot on his left hand where heavy silver used to sit.",
                        "hearing": "Email chime pinging on her laptop speakers.",
                        "touch_and_kinesthetics": "Warm wool sleeves of her cardigan; smooth laptop edge under her fingertips.",
                        "smell": "Fresh coffee and cool fog lifting off eucalyptus trees.",
                        "taste": "Bitter espresso finish.",
                    },
                    "triggered_memories": ["Sitting on a walnut barstool seven nights ago spotting a rehearsed watch-glance forty seconds into a conversation."],
                    "emotions": {
                        "surface_emotion": "dry_unsentimental_focus",
                        "hidden_underlying_emotion": "fierce_admiration_mixed_with_cold_dread_over_keene_discovery_tactics",
                    },
                    "needs": ["Protect Dennis's escrow, keep her probation spotless, and brace for Arthur Glick's insurer verdict"],
                    "intentions": "Clear the kitchen before 8:55 AM and review her verified timeline ahead of Manhattan's call.",
                    "internal_monologue": "Sending him onto the back porch feels cold, and it's the only reason Claire can't nuke this story. If Keene puts twenty-five hundred cash in front of Tarek before five, our whole Arizona firewall catches fire.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bradford_keene",
                    "entity_type": "human",
                    "unconscious_effects": "Treats magazine libel defense purely as an insurance-premium squeeze rather than a truth contest.",
                    "whole_life_pressure": "Golf tee time at Scottsdale National at 1:30 PM; expects Pacific Monthly's outside counsel to blink by noon.",
                    "sensory_perceptions": {
                        "sight": "Red Maricopa Superior Court e-filing confirmation flashing across twin monitors.",
                        "hearing": "Soft hum of office air conditioning.",
                        "touch_and_kinesthetics": "Heavy Montblanc pen between fingers.",
                        "smell": "Fresh laser toner and citrus air freshener.",
                        "taste": "Iced green tea.",
                    },
                    "triggered_memories": ["Forcing a regional lifestyle monthly to spike a resort-fraud paragraph three days before press lock last spring."],
                    "emotions": {
                        "surface_emotion": "polished_corporate_calm",
                        "hidden_underlying_emotion": "sharp_annoyance_that_dante_hid_the_nevada_gaming_file_until_yesterday",
                    },
                    "needs": ["Serve the expedited Rule 45 preservation demand on Arthur Glick before 9:00 AM and flip Tarek's recall before 5:00 PM"],
                    "intentions": "Transmit the Maricopa preservation notice to Manhattan legal at 8:30 AM sharp.",
                    "internal_monologue": "Insurers hate unbudgeted Arizona discovery forty-eight hours before print lock. Hit their raw audio first, pay Haddad's fine second, and section four disappears quietly by Sunday night.",
                    "offscreen_activity": "Serves an expedited Maricopa County Rule 45 preservation and discovery notice directly to Arthur Glick in Manhattan demanding Hannah Cole's raw recordings.",
                },
            ],
        },
        "screenplay_beat": {"script": s41},
        "player_handoff": {
            "active_dilemma": "Hannah enforces strict physical distance ahead of the 9:00 AM Manhattan libel-counsel call and warns that Tarek's 5:00 PM $2,500 court sanction is the exact weak link Bradford Keene will exploit.",
            "prompt": "At 8:55 AM, when Arthur Glick and Claire Bennett invite you onto the formal recorded counsel bridge solely as a named co-defendant after an explosive 8:30 AM filing from Scottsdale, how do you lock down Dennis's protection without breaking Hannah's probation wall?",
        },
    }
    beats.append((p41, b41))

    # =========================================================================
    # BEAT 42: Inciting Incident — The Maricopa Subpoena
    # (Plants Trigger #1: trg_scottsdale_subpoena_shield)
    # =========================================================================
    p42 = (
        "Time-skip one hour and twenty minutes to Friday 8:55 AM. I wait outside on the cool wooden back landing until Hannah opens the glass door with her phone recording a formal, clocked counsel disclaimer, "
        "inviting me strictly onto Pacific Monthly's recorded legal line as a named co-defendant in Bradford Keene's Scottsdale claim. "
        "I keep two feet of clear table between us, sit straight facing the laptop microphone, and address Claire Bennett and libel counsel Arthur Glick without flinching: "
        "\"On the record for legal counsel only, Mr. Glick. I have not read Hannah's raw notes, I am not coordinating editorial copy, and I am boarding a noon flight to Phoenix to file a sworn Arizona anti-SLAPP declaration attaching Judge Castellano's certified docket and Tarek Haddad's notarized recall. "
        "Before you let insurers trim section four, tell me plainly what Keene just dropped on your desk at eight-thirty, and what primary paper keeps Dennis's tape locked inside your vault.\""
    )
    s42 = "\n".join([
        "INT. HANNAH'S NOE VALLEY KITCHEN - MORNING",
        "",
        "A legal conference screen fills the laptop beside a red timestamp clock. CLAIRE BENNETT (V.O.) sits crisp in a glass Manhattan conference room beside senior First Amendment counsel ARTHUR GLICK (52), sharp tie loosened half an inch. HANNAH sits squarely to the left of the lens, legal pad closed. Roman sits two feet across from her facing the microphone.",
        "",
        "ROMAN",
        f"On the record for legal counsel only, Mr. Glick. I have not read Hannah's raw notes, I am not coordinating editorial copy, and I am boarding a noon flight to Phoenix to file a sworn Arizona anti-SLAPP declaration attaching Judge Castellano's certified docket and Tarek Haddad's notarized recall. Before you let insurers trim section four, tell me plainly what Keene just dropped on your desk at eight-thirty, and what primary paper keeps Dennis's tape locked inside your vault. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'sharp_daylight_resolve -> formal_sworn_precision'}, 'Roman enters the recorded counsel bridge strictly as an independent co-defendant preserving Hannah firewall')}",
        "",
        "Arthur Glick flips a thick printed notice toward the Manhattan webcam, voice clipped and completely unsentimental.",
        "",
        "ARTHUR GLICK (V.O.)",
        f"At eight-thirty-two, Bradford Keene served an expedited Maricopa County Rule Forty-Five preservation and pre-action discovery demand. He is alleging actual malice on section four and demanding production of Ms. Cole's raw Sunday and Monday audio recordings, specifically naming two third parties he wants identified on the public docket: an unnamed Silicon Valley tech attendee and an unnamed Las Vegas casino host. {sc('W', 'object', 'obj_maricopa_subpoena', 100, {'spatial_location': 'manhattan_legal_desk_and_scottsdale_docket', 'functional_or_digital_state': 'expedited_rule_45_subpoena_targeting_hannah_raw_audio_dennis_and_valeria'}, 'Bradford Keene serves expedited Maricopa Rule 45 subpoena targeting Dennis and Valeria via Hannah raw recordings')}",
        "",
        "Hannah lifts her pen sharply, breaking in with quiet heat.",
        "",
        "HANNAH",
        "Arizona's reporter shield statute bars fishing expeditions into unpublished source tape, Arthur. We do not hand Keene a single second of Dennis's voice!",
        "",
        "Glick cuts cleanly over her without raising his pitch, tapping a yellow highlighter onto his legal pad.",
        "",
        "ARTHUR GLICK (V.O.)",
        f"Do not lecture me on Arizona statutes, Ms. Cole. Shield protection holds ONLY while you keep airtight editorial separation from co-defendant Roman Halek. One text or shared room off the docket, and Keene argues privilege waiver. Worse, our liability carrier gave Claire until Sunday at eight p.m. Eastern: independent sworn Arizona filings authenticating Dante's bribery and list transfer by Sunday evening, or we cut section four before Monday's six a.m. print lock. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 100, {'name': 'The Maricopa Discovery Vise', 'targets': ['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'], 'condition': 'Bradford Keene Rule 45 subpoena threatens to pierce Hannah raw audio and unmask Dennis and Valeria or force insurers to cut Section Four before Monday 6 AM print lock unless Roman files independent sworn anti-SLAPP proof in Maricopa County by Sunday 8 PM Eastern while keeping airtight editorial separation from Hannah and preventing Tarek from recanting.', 'exceptions': ['Arizona Reporter Shield Law holds only if Hannah maintains zero off-docket coordination with Roman', 'Collapses immediately if Dante withdraws his claim to avoid reciprocal Nevada Gaming Enforcement discovery'], 'hard_invariants': ['Claire Bennett will cut Section Four before risking an uninsured libel judgment without verified primary proof', 'Dennis refuses to let his identity be traded as legal leverage'], 'intensity_driver': 'sunday_8pm_eastern_insurer_cutoff_armed_under_rule_45_subpoena', 'cooldown_or_timer_hours': 48.0, 'activation_status': 'active'}, 'Bradford Keene expedited Maricopa subpoena locks Pacific Monthly, Hannah, Roman, and Dennis inside a 48-hour discovery vise', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
        "",
        "Glick leans into the camera, pinning Roman with cold courtroom skepticism.",
        "",
        "ARTHUR GLICK (V.O.)",
        f"And drop the heroic tone, Mr. Halek. You have under three thousand dollars left and a brutal Rio quote printing in section three. Do you actually have the stomach to sign under Arizona perjury penalty when Keene drags your worst tape into Maricopa court, or will you fold once Tarek Haddad recants? {sc('M', 'person_or_agent', 'npc_arthur_glick', 50, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'clinical_skepticism -> abrasive_litigator_challenge'}, 'Arthur Glick brutally tests whether broke Roman can withstand Arizona perjury and libel discovery')}",
        "",
        "Claire Bennett speaks once, steel flat beneath her glasses, looking squarely at both screens.",
        "",
        "CLAIRE (V.O.)",
        f"Sunday eight p.m. Eastern, Roman. Certified Arizona anti-SLAPP filing, Tarek's recall intact, and zero off-docket contact with my reporter's raw files. Ms. Cole, book a separate flight to Phoenix tomorrow with our local First Amendment counsel in case Keene notices a Sunday emergency hearing. Call concluded. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'sunday_8pm_eastern_insurer_deadline_and_strict_phoenix_separation_mandated'}, 'Claire Bennett binds Monday print lock and Hannah probation to Sunday 8 PM Eastern verified proof', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
    ])
    b42 = {
        "turn_metadata": {
            "beat_id": 42,
            "scene_title": "The Maricopa Subpoena",
            "location_id": "loc_noe_valley_kitchen",
            "in_world_timestamp": "2026-10-30T08:55:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 8:55 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 20 minutes",
            "calendar_check": "Advances +1h20m monotonically from Friday 2026-10-30T07:35:00Z to 2026-10-30T08:55:00Z inside Hannah's Noe Valley kitchen.",
            "why_cut_here": "Cuts as Claire Bennett seals a brutal Sunday 8:00 PM Eastern insurer deadline and plants The Maricopa Discovery Vise, forcing strict separation between Roman and Hannah right as both head into Scottsdale.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Glick wants ironclad independent Arizona sworn proof by Sunday 8:00 PM Eastern without any waiver of shield privilege; Roman and Hannah want to keep Section Four alive and Dennis's audio sealed forever.",
                    "what_if_they_fail": "Pacific Monthly's liability carrier pulls coverage, Section Four dies before Monday's 6:00 AM print lock, or Keene pierces shield privilege to unmask Dennis and Valeria.",
                    "why_now": "Keene's Rule 45 preservation subpoena landed at 8:32 AM, activating a strict 48-hour insurer countdown.",
                },
                "value_charge_flip": "manageable defamation bluff: tense -> escalated into formal Rule 45 subpoena threatening Dennis's anonymity and Hannah's career",
                "active_opposition_and_clock": "Sunday 8:00 PM Eastern insurer cutoff; Monday 6:00 AM December print lock; noon SFO-to-Phoenix departure.",
                "someone_behaves_badly": "Arthur Glick sharply silences Hannah on Arizona shield law and sneers at Roman's $2,940 bank balance, questioning whether a broke ex-coach has the nerve to face Maricopa discovery.",
            },
            "core_problem": "IS: Dante's Rule 45 subpoena weaponizes Roman and Hannah's personal closeness as a legal waiver trap while squeezing magazine insurers on a 48-hour clock. SHOULD: Truth verified by public court records should survive without forcing Dennis or Valeria onto an Arizona docket.",
            "pressure_and_dilemma": "File a sworn Arizona anti-SLAPP declaration under brutal personal exposure while keeping Tarek's recall from collapsing, OR let insurers gut Section Four and leave Dante and Delgado victorious.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Glick explicitly flags that Tarek recanting his recall affidavit under pressure would shatter Roman's daylight defense.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Keene's Rule 45 subpoena explicitly targets the unnamed Silicon Valley tech attendee and Strip gaming host inside Hannah's raw audio.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Arizona shield law now fuses with Claire's ethics probation: any off-docket editorial overlap destroys both Hannah's career and Dennis's protection.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Newly planted 48-hour Maricopa Discovery Vise collides directly with trg_consent_alias_protocol and trg_disclosure_firewall_pact.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Keene served an 8:32 AM Rule 45 subpoena targeting her raw audio for Dennis and Valeria", "Insurer cutoff is Sunday 8:00 PM Eastern", "She flies separately to Phoenix Saturday with local First Amendment counsel"],
                    "falsely_believes": ["Valeria is still insulated from Maricopa discovery because Mirage compliance closed her audit Wednesday"],
                    "hides": ["Furious anger at Arthur Glick's dismissive tone toward Roman's financial sacrifice"],
                    "must_not_know": ["That Bradford Keene is also faxing a third-party records preservation notice directly to Mirage legal this afternoon"],
                    "nested_tom": ["Hannah believes Claire thinks Arthur Glick's harshness will keep both of them strictly inside the legal firewall."],
                },
                "npc_claire": {
                    "knows": ["Liability carrier demands primary Arizona anti-SLAPP verification by Sunday 8:00 PM Eastern", "Roman committed on recorded line to flying to Phoenix independently"],
                    "falsely_believes": ["Roman only slept in a San Francisco hotel last night before stepping into Hannah's kitchen for the legal bridge"],
                    "hides": ["Grudging respect that Roman refused to ask her to trim section three's Rio quote"],
                    "must_not_know": ["That Roman stayed the night in Noe Valley Thursday evening"],
                    "nested_tom": ["Claire believes Glick thinks Roman might crack once Keene introduces the Rio audio in Phoenix."],
                },
                "npc_arthur_glick": {
                    "knows": ["Keene's Rule 45 subpoena targets actual malice and shield-law waiver", "Roman has under $3,000 left and a damaging Rio quote"],
                    "falsely_believes": ["Roman is likely a smooth promoter who will settle privately once sued for $250,000"],
                    "hides": ["Genuine worry that insurers will pull the plug Sunday evening unless Nevada Gaming Enforcement paper surfaces"],
                    "must_not_know": ["That Valeria already cleared her audit and holds a live Nevada Gaming Enforcement reference number on Dante"],
                    "nested_tom": ["Glick believes Keene expects Pacific Monthly's carrier to force a quiet Sunday settlement."],
                },
            },
            "cause_and_effect": "Beat 41 pre-call separation -> Because Keene serves an expedited 8:32 AM Rule 45 subpoena targeting Hannah's raw audio and naming Dennis and Valeria as discovery targets, Arthur Glick and Claire impose a strict Sunday 8:00 PM Eastern insurer cutoff -> Roman must secure Tarek's recall, warn Dennis, and hold Phoenix before Sunday evening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_glick",
                    "obvious_cliche_reaction": "Give a rousing First Amendment speech vowing to fight Dante to the Supreme Court regardless of cost.",
                    "original_chosen_reaction": "Speak strictly in cold insurer cutoffs, waiver-of-privilege traps, and harsh skepticism toward Roman's $2,940 bank balance.",
                    "new_light_reframe": "Grounds Act III in authentic media-law economics where insurance carriers—not heroic speeches—decide whether an investigative paragraph survives print lock.",
                    "voice_fingerprint_check": "Crisp New York First Amendment litigator rhythm ('errors-and-omissions insurer', 'waiver of journalistic privilege', 'drop the heroic tone').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Panic and pull section four immediately or scold Hannah personally.",
                    "original_chosen_reaction": "Set an ice-cold Sunday 8:00 PM Eastern deadline and dispatch Hannah separately to Phoenix with local Arizona First Amendment counsel.",
                    "new_light_reframe": "Maintains Claire's hard institutional invariant while naturally moving Hannah onto the Phoenix/Scottsdale collision board.",
                    "voice_fingerprint_check": "Clipped executive economy ('Sunday eight p.m. Eastern', 'Call concluded').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Glick's sneer at his $2,940 balance sparks a brief flash of old Vegas pride, immediately cooled by remembering Dennis's name is sitting inside Keene's discovery demand.",
                    "whole_life_pressure": "Needs to pack his single duffel and reach SFO Terminal 1 before 11:00 AM security lines.",
                    "sensory_perceptions": {
                        "sight": "Glick's yellow highlighter tapping legal text across the laptop webcam; Hannah's closed notebook two feet away.",
                        "hearing": "Crisp audio compression of the Manhattan conference room speaker.",
                        "touch_and_kinesthetics": "Cool wooden chair rail against his spine.",
                        "smell": "Cooling coffee in two porcelain mugs.",
                        "taste": "Dry espresso aftertaste.",
                    },
                    "triggered_memories": ["Standing at the Clark County lectern Tuesday morning proving that clean verified paper beats bluster every time."],
                    "emotions": {
                        "surface_emotion": "composed_legal_discipline",
                        "hidden_underlying_emotion": "fierce_urgency_to_reach_tarek_before_dante_courier_buys_a_recantation",
                    },
                    "needs": ["Board the noon Phoenix flight, intercept Tarek before the 5:00 PM sanction cutoff, and warn Dennis cleanly"],
                    "intentions": "Awaiting player move at the SFO boarding gate.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Professional pride bristles at Glick cutting her off, yet she recognizes instantly that his waiver warning is legally lethal.",
                    "whole_life_pressure": "Needs to book a Saturday Phoenix flight through Pacific Monthly travel desk and notify local Arizona counsel before noon.",
                    "sensory_perceptions": {
                        "sight": "Red recording indicator vanishing as Manhattan drops off the screen.",
                        "hearing": "Faint buzz of the kitchen refrigerator in the sudden silence.",
                        "touch_and_kinesthetics": "Plastic barrel of her capped felt-tip pen against her palm.",
                        "smell": "Cold coffee and eucalyptus breeze from the cracked back door.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Promising Dennis inside the Peppermint Diner Saturday night that he would never be anyone's punchline or collateral damage."],
                    "emotions": {
                        "surface_emotion": "contained_professional_fire",
                        "hidden_underlying_emotion": "fierce_resolve_to_meet_keene_in_scottsdale_without_giving_up_a_syllable_of_dennis_tape",
                    },
                    "needs": ["Keep total editorial separation until Phoenix and prepare her shield-law affidavit for local counsel"],
                    "intentions": "Book Saturday's separate Phoenix flight and lock her raw audio drive in Pacific Monthly's courier pouch.",
                    "internal_monologue": "Glick is abrasive, and he's right about one thing: Keene isn't trying to win a trial, he's trying to force a waiver. Stay spotless, fly tomorrow, and watch Roman work in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional fury at a Scottsdale club promoter trying to bully her December cover issue.",
                    "whole_life_pressure": "Printer pre-press lock fee escalates $18,000 if Monday 6:00 AM deadline slips.",
                    "sensory_perceptions": {
                        "sight": "Manhattan skyline grey through thirty-fourth-floor conference glass.",
                        "hearing": "Arthur Glick muttering about Arizona local counsel rates.",
                        "touch_and_kinesthetics": "Cool chrome laptop hinge.",
                        "smell": "Stale conference room coffee.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Killing a well-reported casino story ten years ago because an insurer blinked on a Sunday night—swearing she would never fold blindly again."],
                    "emotions": {
                        "surface_emotion": "icy_editorial_command",
                        "hidden_underlying_emotion": "guarded_hope_that_roman_actually_delivers_primary_scottsdale_proof",
                    },
                    "needs": ["Hold section four cleanly without breaching insurance coverage"],
                    "intentions": "Authorize Phoenix travel for Hannah and retain Scottsdale First Amendment counsel immediately.",
                    "internal_monologue": "He didn't flinch at section three and he didn't ask for favors. If Halek actually walks into Scottsdale with twenty-nine hundred dollars and holds Tarek's recall together, I'll buy Glick's lunch myself.",
                    "offscreen_activity": "Approves Hannah's Saturday flight to Phoenix and emails Pacific Monthly's local Arizona First Amendment counsel the Rule 45 preservation demand.",
                },
            ],
        },
        "screenplay_beat": {"script": s42},
        "player_handoff": {
            "active_dilemma": "Bradford Keene just served an expedited Maricopa Rule 45 subpoena targeting Dennis and Valeria inside Hannah's raw recordings, giving you until Sunday 8:00 PM Eastern to anchor an independent anti-SLAPP defense while keeping Tarek's sworn recall upright.",
            "prompt": "Time-skip to 11:20 AM at your SFO boarding gate for Phoenix when an unexpected Vegas number lights up your screen: Tarek Haddad calling from his Tropicana motel parking lot with Dante's cash courier twenty feet away. How do you handle him without bribes or manipulation?",
        },
    }
    beats.append((p42, b42))

    # =========================================================================
    # BEAT 43: Progressive Complication — Two Thousand Five Hundred Before Five
    # (Time-skip #1: +2h 25m -> SFO Boarding Gate; trg_status_mirror x Tarek recall)
    # =========================================================================
    p43 = (
        "Time-skip two hours and twenty-five minutes to Friday 11:20 AM beside the tall glass windows of SFO Gate B14 as my noon economy flight to Phoenix begins pre-boarding. "
        "My phone vibrates with Tarek's 702 number. I step away from the crowded seating row beside a luggage pillar, answer on speaker held close to my ear, and speak without a trace of bluff or old Velvet swagger: "
        "\"Save the poker voice, Tarek. Hannah called it three hours ago: you owe Judge Castellano two thousand five hundred dollars by five o'clock today, and Bradford Keene's courier just pulled into your motel lot with cash plus a shiny one-page recantation claiming I pressured your Wednesday recall. "
        "I am not going to match Dante's money because I have twenty-nine hundred bucks left to my name, and I am not going to preach at you either. "
        "Just do the basic Clark County math before you touch his pen: signing a contradiction on top of a notarized court certificate hands Judge Castellano an open-and-shut felony perjury indictment, and Dante Morales is going to stiff you on every extra dime the second Monday morning hits.\""
    )
    s43 = "\n".join([
        "INT. SFO AIRPORT GATE B14 - DAY",
        "",
        "Thin coastal sun lights boarding queues and rolling suitcases. Roman stands near a concrete column, worn duffel at his boots, phone pressed close as desert wind and highway traffic crackle over TAREK (V.O.) from Las Vegas.",
        "",
        "ROMAN",
        f"Save the poker voice, Tarek. Hannah called it three hours ago: you owe Judge Castellano two thousand five hundred dollars by five o'clock today, and Bradford Keene's courier just pulled into your motel lot with cash plus a shiny one-page recantation claiming I pressured your Wednesday recall. I am not going to match Dante's money because I have twenty-nine hundred bucks left to my name, and I am not going to preach at you either. Just do the basic Clark County math before you touch his pen: signing a contradiction on top of a notarized court certificate hands Judge Castellano an open-and-shut felony perjury indictment, and Dante Morales is going to stiff you on every extra dime the second Monday morning hits. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'sfo_boarding_gate_b14'}, 'Roman confronts Tarek from SFO gate using stark Clark County legal math instead of counter-bribes')}",
        "",
        "A dry, bitter laugh rattles through the Las Vegas line beside the click of a butane lighter.",
        "",
        "TAREK (V.O.)",
        f"Look at you, still reading my mail from two states away. Yeah, a kid in a white Lexus parked by the ice machine ten minutes ago with twenty-five hundred cash for the clerk's window plus a four-grand Scottsdale consulting offer from Dante's lawyer. All I gotta sign is one clean paragraph saying you cornered me outside courtroom fourteen and forced my signature. {sc('M', 'person_or_agent', 'npc_tarek', 50, {'location': 'tropicana_motel_parking_lot', 'emotional': 'hollowed_exhausted_defeat -> cornered_calculating_bitterness', 'knowledge_gained': 'dante_courier_offered_2500_sanction_cash_plus_4000_to_recant_wednesday_recall'}, 'Tarek confirms Dante courier is outside his motel offering cash to repudiate his sworn recall')}",
        "",
        "Gate agents announce Group Two boarding over the terminal PA. Tarek exhales smoke hard across the receiver, old Strip venom flaring back through his exhaustion.",
        "",
        "TAREK (V.O.)",
        f"Nine days ago on that blackjack terrace you bet me prime rib at Carbone you could fly without instruments, Roman. Look how your big moral crusade paid out: you're flying coach on your last three grand, I've got four hundred ten bucks in checking, and if I miss five o'clock at the courthouse clerk today, Judge Castellano issues a bench warrant before happy hour! {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_throws_beat_one_wager_at_roman_facing_5pm_bench_warrant_vs_dante_cash'}, 'trg_status_mirror collides head-on with Tarek sworn recall as Tarek mocks Roman broke idealism against real cash survival', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "A car horn chirps faintly in the background on Tarek's end, impatient from the motel asphalt.",
        "",
        "TAREK (V.O.)",
        f"You think I like Dante Morales? He threw me under the Mirage terrace table Monday morning while smiling at Valeria. I know he'll try to burn me Monday afternoon. Difference between you and me, Halek, is I actually have to pay a clerk in four hours or sleep in county lockup. You aren't sending me twenty-five hundred bucks, so stop acting like you own my signature. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_refuses_to_promise_loyalty_threatening_anti_slapp_foundation_before_5pm'}, 'Tarek refusal to pledge against Dante courier puts Maricopa anti-SLAPP shield in immediate jeopardy', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
        "",
        "The gate scanner beeps steadily as the final Phoenix line forms behind Roman. Tarek lowers his voice into a flat, unreadable rasp.",
        "",
        "TAREK (V.O.)",
        "Have a nice flight to Scottsdale, maestro. Better start praying your pure heart counts as admissible evidence, because right now twenty-five hundred cash is walking across hot asphalt toward my door.",
        "",
        "The line clicks dead just as the gate agent calls final boarding for Phoenix.",
    ])
    b43 = {
        "turn_metadata": {
            "beat_id": 43,
            "scene_title": "Two Thousand Five Hundred Before Five",
            "location_id": "loc_sfo_boarding_gate",
            "in_world_timestamp": "2026-10-30T11:20:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 11:20 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances +2h25m monotonically from Friday 2026-10-30T08:55:00Z to 2026-10-30T11:20:00Z; spatial shift to SFO Gate B14 verified.",
            "why_cut_here": "Cuts as Tarek hangs up with Dante's $2,500 cash courier walking across the motel parking lot and final Phoenix boarding called, leaving Tarek's choice terrifyingly unresolved.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Tarek to refuse Dante's coercion addendum using stark felony math; Tarek wants to see if Roman will bail him out of his 5:00 PM $2,500 court sanction before he faces Dante's courier.",
                    "what_if_they_fail": "Tarek takes Dante's cash and signs Keene's coercion declaration, detonating Roman's Arizona anti-SLAPP shield.",
                    "why_now": "Dante's courier is literally parked by the motel ice machine with 5 hours 40 minutes left before Clark County's 5:00 PM contempt cutoff.",
                },
                "value_charge_flip": "hoped-for sworn ally: fragile -> actively walking toward Dante's $2,500 cash courier",
                "active_opposition_and_clock": "5:00 PM Clark County $2,500 sanction deadline; Sunday 8:00 PM Eastern insurer cutoff; noon Phoenix flight boarding now.",
                "someone_behaves_badly": "Tarek mocks Roman's broke idealism with Beat 1's Carbone prime rib wager and hangs up coldly while walking toward Dante's cash courier.",
            },
            "core_problem": "IS: Tarek's hard transactional survival instinct collides with Roman's refusal to buy witnesses or spend his last $2,940 on a partner who betrayed him. SHOULD: Honest justice should not hinge on whether a broke rival chooses cash over felony risk.",
            "pressure_and_dilemma": "Wire $2,500 out of his last $2,940 to pay Tarek's sanction (leaving Roman literally unable to pay for Phoenix lodging or student refunds—and looking like witness payment itself!), OR board the plane letting Tarek make his own desperate choice.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's hard invariant ('transactional game is the only honest currency') collides head-on with his sworn recall certificate and Beat 1's blackjack terrace wager.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "If Tarek recants, Keene's subpoena pressure against Dennis's tape escalates sharply.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Roman boards alone with zero communication to Hannah, keeping her firewall completely intact.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Dante's courier strikes straight at the evidentiary pillar of the Maricopa Discovery Vise.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Dante's courier has $2,500 cash plus a $4,000 consulting promise tied to signing a coercion addendum", "Roman only has $2,940 left and refuses to bribe him", "Dante burned him Monday and will try to stiff him Monday afternoon"],
                    "falsely_believes": ["Roman thinks Tarek will blindly cave to Dante without protecting himself"],
                    "hides": ["An emerging ruthless street-smart scheme to take Dante's $2,500 to satisfy Judge Castellano while planting a witness-tampering poison pill inside Keene's own document"],
                    "must_not_know": ["About Arthur Glick's exact Sunday 8:00 PM Eastern insurer cutoff"],
                    "nested_tom": ["Tarek believes Dante thinks twenty-five hundred cash buys total obedience from a broke Vegas coach."],
                },
                "npc_dante": {
                    "knows": ["His courier arrived at Tarek's Tropicana motel at 11:10 AM with $2,500 cash and Bradford Keene's addendum"],
                    "falsely_believes": ["Tarek is too cornered to read Keene's jurat closely or keep a receipt"],
                    "hides": ["Mounting dread over Nevada Gaming Enforcement pulling Apex Hospitality Scottsdale's bank wire history"],
                    "must_not_know": ["That Tarek just spoke to Roman at SFO Gate B14"],
                    "nested_tom": ["Dante believes Tarek thinks signing for Dante is his only way out of Clark County lockup."],
                },
            },
            "cause_and_effect": "Beat 42 Maricopa subpoena -> Because Dante sends $2,500 cash to Tarek's motel before the 5:00 PM sanction cutoff and Roman refuses to bribe him out of his last $2,940, Tarek hangs up walking toward the courier -> Roman lands in Phoenix completely uncertain whether his sworn Clark County shield will still exist by sunset.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Have a sudden moral awakening and swear eternal loyalty to Roman over the phone.",
                    "original_chosen_reaction": "Mock Roman's broke idealism with Beat 1's blackjack terrace wager, admit openly he hates Dante yet needs $2,500 before 5:00 PM to stay out of county lockup, and hang up coldly.",
                    "new_light_reframe": "Preserves Tarek's hard transactional invariant and plants genuine suspense before his brilliant, purely self-interested double-cross in Beat 49.",
                    "voice_fingerprint_check": "Gritty Vegas survivor cadence ('prime rib at Carbone', 'bench warrant before happy hour', 'walking across hot asphalt').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old instinct screams to grab control of Tarek's decision; steady discipline accepts that forcing an adult's hand is the exact poison he swore off.",
                    "whole_life_pressure": "Final boarding call echoing at Gate B14; cheap motel booked near Camelback Road in Phoenix.",
                    "sensory_perceptions": {
                        "sight": "Red boarding-closed indicator blinking above the jetbridge door; jet fuel shimmer over the runway.",
                        "hearing": "Dead line hum followed by the crisp chime of the boarding pass scanner.",
                        "touch_and_kinesthetics": "Heavy canvas strap of his duffel digging into one shoulder.",
                        "smell": "Terminal floor cleaner and burnt airport coffee.",
                        "taste": "Dry cabin-air anticipation.",
                    },
                    "triggered_memories": ["Tarek leaning on the brass terrace rail nine nights ago insisting Vegas only respects repeatable leverage."],
                    "emotions": {
                        "surface_emotion": "hard_quiet_self_command",
                        "hidden_underlying_emotion": "cold_tight_uncertainty_over_whether_tarek_just_sold_out_the_recall_affidavit",
                    },
                    "needs": ["Land in Phoenix, warn Dennis transparently about Keene's subpoena, and verify Marcus's venue freeze"],
                    "intentions": "Awaiting player move after landing in Phoenix.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Pride burns white-hot at taking cash from a man who humiliated him on the Mirage terrace, driving him to look for a hidden angle to burn Dante back.",
                    "whole_life_pressure": "Motel checkout clerk already taped a noon delinquency slip to room 118.",
                    "sensory_perceptions": {
                        "sight": "White Lexus idling by the humming ice machine; courier holding a brown cash envelope and clipboard.",
                        "hearing": "Tropicana traffic roaring past the cinderblock wall.",
                        "touch_and_kinesthetics": "Hot cigarette paper between dry fingers.",
                        "smell": "Asphalt heat and stale menthol smoke.",
                        "taste": "Bitter tobacco.",
                    },
                    "triggered_memories": ["Watching Dante coolly tell Valeria on the Mirage terrace that Tarek was just an unpaid freelance promoter."],
                    "emotions": {
                        "surface_emotion": "street_hard_defiance",
                        "hidden_underlying_emotion": "cold_vindictive_calculation_to_use_dante_cash_against_dante",
                    },
                    "needs": ["Pay Judge Castellano's $2,500 fine before 5:00 PM without handing Dante a clean victory"],
                    "intentions": "Inspect Keene's addendum closely and figure out how to keep a paper receipt of Dante's cash payoff.",
                    "internal_monologue": "Roman's right about one thing: Dante thinks twenty-five hundred buys a doormat. Fine. Let his courier pay my court clerk, and let's see what happens when I make sure the notary sheet proves who paid.",
                    "offscreen_activity": "Walks across the hot Tropicana motel lot to meet Dante's cash courier while keeping his phone camera ready to photograph the cash handoff and courier receipt.",
                },
            ],
        },
        "screenplay_beat": {"script": s43},
        "player_handoff": {
            "active_dilemma": "Tarek just hung up with Dante's $2,500 cash courier walking across his motel lot ahead of Clark County's 5:00 PM sanction cutoff, leaving your Maricopa anti-SLAPP pillar hanging by a thread.",
            "prompt": "Time-skip to Friday 4:40 PM in the dusk courtyard of your $79 Phoenix motel. You have to tell Dennis straight about Keene's Rule 45 subpoena before he heads into Saturday with Maya, right as Valeria's Vegas number flashes with a furious callback of her own. What do you say?",
        },
    }
    beats.append((p43, b43))

    # =========================================================================
    # BEAT 44: Pinch Point — San Jose Line and the Strip Host's Price
    # (Time-skip #2: +5h 20m -> Phoenix Motel Courtyard; Beat 1-2 Callback)
    # =========================================================================
    p44 = (
        "Time-skip five hours and twenty minutes to Friday 4:40 PM on the concrete balcony outside my seventy-nine-dollar Phoenix motel room as dry desert twilight settles over Camelback Road. "
        "I dial Dennis in San Jose first so he never hears his name from a process server, and right as he finishes talking, Valeria's Vegas line flashes urgent on call waiting. "
        "I keep my voice completely plain with Dennis first: \"Dennis, zero sugarcoating. Dante Morales's Scottsdale lawyer served an expedited Arizona subpoena trying to force Pacific Monthly to hand over Hannah's raw audio and unmask 'an unnamed Silicon Valley engineer.' "
        "Claire's lawyers are fighting it under shield law and I am filing my own sworn declaration tomorrow, so you do not have to lift a finger, I just promised you would never be kept in the dark again.\" "
        "Then I merge Valeria cleanly only after Dennis drops off, answering her clipped hello straight: \"Tell me Keene didn't just fax your Mirage compliance desk, Valeria.\""
    )
    s44 = "\n".join([
        "EXT. PHOENIX MOTEL COURTYARD - DUSK",
        "",
        "Orange desert dusk stretches across stucco railings and a dry swimming pool. Roman sits on a chipped metal bench with his laptop closed beside a gas-station water bottle. DENNIS (V.O.) answers amid the faint hum of a soldering station in San Jose.",
        "",
        "ROMAN",
        f"Dennis, zero sugarcoating. Dante Morales's Scottsdale lawyer served an expedited Arizona subpoena trying to force Pacific Monthly to hand over Hannah's raw audio and unmask 'an unnamed Silicon Valley engineer.' Claire's lawyers are fighting it under shield law and I am filing my own sworn declaration tomorrow, so you do not have to lift a finger, I just promised you would never be kept in the dark again. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'phoenix_motel_courtyard', 'knowledge_gained': 'checked_into_79_dollar_phoenix_motel_leaving_2810_in_checking'}, 'Roman arrives in Phoenix and immediately informs Dennis of Keene Rule 45 subpoena with zero secrecy')}",
        "",
        "A beat of quiet passes on the San Jose line, then Dennis lets out a low, dry chuckle.",
        "",
        "DENNIS (V.O.)",
        f"Seven nights ago at that mahogany bar I couldn't finish a fake story about a jealous girlfriend without holding my breath like I was defusing luggage. Now a Scottsdale resort lawyer thinks a scary letter is going to send me hiding under my cubicle? Keep section four alive, Roman. Maya and I are going to the hi-fi swap meet tomorrow morning either way. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'fierce_clear_eyed_agency -> amused_unshakeable_steadiness', 'knowledge_gained': 'keene_rule_45_subpoena_targets_unnamed_silicon_valley_engineer'}, 'Dennis recalls his Beat 1 lounge opener and refuses to be intimidated by Arizona discovery')}",
        "",
        "Keys clack briskly on Dennis's San Jose desk.",
        "",
        "DENNIS (V.O.)",
        f"And listen, before you hang up. Your Phoenix colleague Marcus emailed your workshop venue owner Ray Mendoza, right? Tell Ray to forward you the FULL raw SMTP headers of that overnight Miami smear packet, not a PDF screenshot. Delgado's Brickell crew is lazy. If they routed that smear through the same backup IP block we flagged to Amazon Wednesday, you've got direct tortious-interference proof linking Delgado and Dante cold. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 25, {'activation_status': 'active -> firing', 'intensity_level': 'dennis_stands_firm_under_subpoena_and_arms_roman_with_smtp_forensic_lead'}, 'Dennis asserts full adult agency under subpoena pressure and equips Roman with a technical counter-lead', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Dennis clicks off cleanly. Roman taps call waiting; VALERIA (V.O.) cuts in immediately, voice ice-sharp over faint Las Vegas casino floor chatter.",
        "",
        "ROMAN",
        "Tell me Keene didn't just fax your Mirage compliance desk, Valeria.",
        "",
        "VALERIA (V.O.)",
        f"Twenty minutes ago, Halek! An Arizona third-party records preservation demand citing 'unnamed Strip gaming host' landed straight on Nadia Osei's desk! I told you Wednesday our ledgers were permanently closed, and now your Scottsdale clown is trying to drag my license back into civil court! {sc('M', 'person_or_agent', 'npc_valeria', 75, {'emotional': 'furious_cornered_sharpness -> icily_protective_rage', 'knowledge_gained': 'bradford_keene_faxed_arizona_preservation_demand_to_mirage_compliance'}, 'Valeria erupts after Bradford Keene faxes a third-party preservation threat to Mirage compliance')}",
        "",
        "Heavy heels click quickly down a marble back hallway on her line until a solid office door shuts out the slot noise.",
        "",
        "VALERIA (V.O.)",
        f"Hear me clearly, Roman, because I am not doing you a favor. Nadia Osei is furious that Dante tried using an Arizona civil stunt to intimidate a Nevada gaming witness. If my casino's name touches a Maricopa filing, I swear I will sink your anti-SLAPP timeline myself. Instead, you force Dante face to face with reciprocal discovery by Sunday afternoon, and I will have Nadia's office release the public Nevada Gaming Enforcement docket number on Apex Hospitality Scottsdale. Do not waste it. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 50, {'activation_status': 'active -> firing', 'intensity_level': 'valeria_offers_public_nevada_gaming_docket_number_strictly_to_crush_dante_threat'}, 'Valeria aligns conditionally out of pure self-defense offering public Gaming Enforcement corroboration if casino stays unnamed', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
    ])
    b44 = {
        "turn_metadata": {
            "beat_id": 44,
            "scene_title": "San Jose Line and the Strip Host's Price",
            "location_id": "loc_phoenix_motel_courtyard",
            "in_world_timestamp": "2026-10-30T16:40:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 4:40 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances +5h20m monotonically from Friday 2026-10-30T11:20:00Z to 2026-10-30T16:40:00Z; spatial shift to Phoenix motel courtyard verified.",
            "why_cut_here": "Cuts as Valeria turns Bradford Keene's overreach back on Dante, promising public Nevada Gaming Enforcement docket confirmation ONLY if Roman protects her casino's anonymity and forces reciprocal discovery by Sunday.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Dennis informed cleanly and Valeria kept from sabotaging the defense; Valeria wants Dante crushed by Nevada Gaming Enforcement without her casino touching an Arizona docket.",
                    "what_if_they_fail": "Valeria's casino enters public civil filings (voiding trg_consent_alias_protocol) and Roman loses the only public regulatory corroboration that can satisfy Arthur Glick.",
                    "why_now": "Keene's preservation fax hit Mirage compliance twenty minutes ago, and Roman faces Ray Mendoza's frozen Scottsdale studio tomorrow morning.",
                },
                "value_charge_flip": "isolated defense in Phoenix: cornered -> armed with Dennis's SMTP forensic lead and Valeria's fierce conditional gaming-docket weapon",
                "active_opposition_and_clock": "Twenty minutes until Clark County's 5:00 PM sanction deadline (Tarek's move still unknown!); Saturday 10:15 AM Scottsdale venue confrontation; Sunday 8:00 PM Eastern insurer cutoff.",
                "someone_behaves_badly": "Valeria furiously threatens to sink Roman's anti-SLAPP timeline herself if her casino's name leaks, stripping away any illusion of warm alliance.",
            },
            "core_problem": "IS: Keene's aggressive discovery blast drags both Dennis and Valeria back into the line of fire, threatening to rupture the First-Name Glass Wall from the outside. SHOULD: Turning Keene's overreach into reciprocal discovery and forensic SMTP proof lets every adult stand on their own dignity without hiding.",
            "pressure_and_dilemma": "Honor Valeria's ruthless anonymity condition while proving Dante's bribery in Maricopa County, and confront Ray Mendoza tomorrow morning with zero Spin and only $2,810 left.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis contrasts his Beat 1 fake-girlfriend lounge opener against his present calm adult backbone, proving unscripted honesty produced lasting strength.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Both Dennis and Valeria face Keene's discovery dragnet simultaneously; Dennis stands firm and Valeria demands strict casino invisibility in exchange for public gaming-board ammunition.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Public Gaming Enforcement docket confirmation would satisfy Claire's insurers without ever touching Hannah's private escrow.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Keene's Mirage preservation fax backfires by alerting Nadia Osei to witness intimidation against a Nevada gaming inquiry.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Keene's Rule 45 subpoena is fishing for his name inside Hannah's raw audio", "Roman is in Phoenix fighting both the subpoena and Delgado's venue smear"],
                    "falsely_believes": ["Tarek's Wednesday recall certificate is securely locked on the Clark County docket without interference"],
                    "hides": ["Quiet pride at guiding Roman toward the raw SMTP header check like an equal colleague"],
                    "must_not_know": ["That Dante's cash courier is at Tarek's motel right now trying to buy a recantation"],
                    "nested_tom": ["Dennis believes Roman thinks Dennis might panic at the word subpoena."],
                },
                "npc_valeria": {
                    "knows": ["Bradford Keene faxed a third-party preservation notice to Mirage compliance at 4:20 PM", "Nadia Osei views it as retaliatory interference with an active gaming investigation"],
                    "falsely_believes": ["Roman is still trying to rescue a piece of Velvet's old Strip reputation"],
                    "hides": ["Cold satisfaction that Dante finally crossed a Nevada regulatory line he cannot buy his way past"],
                    "must_not_know": ["That Hannah is flying separately to Phoenix tomorrow with Pacific Monthly's local counsel"],
                    "nested_tom": ["Valeria believes Dante thinks a Scottsdale civil letter intimidates Nevada gaming compliance."],
                },
                "npc_nadia_osei": {
                    "knows": ["Apex Hospitality Scottsdale's attorney just faxed an Arizona preservation threat citing ANX-ELV-04 witness records"],
                    "falsely_believes": ["Dante Morales is unaware his $500 Zelle trail is already flagged for Gaming Enforcement subpoena"],
                    "hides": ["Crisp regulatory determination to clear a public docket reference number before Sunday afternoon"],
                    "must_not_know": ["About Hannah Cole's Pacific Monthly print deadline"],
                    "nested_tom": ["Nadia believes Valeria is keeping quiet strictly to protect Mirage's license."],
                },
            },
            "cause_and_effect": "Beat 43 SFO gate warning -> Because Roman lands in Phoenix and informs Dennis straight while taking Valeria's furious callback, Dennis supplies the SMTP forensic trap for Delgado and Valeria puts Nadia Osei's public Gaming Enforcement docket on the table -> Roman enters Saturday's Scottsdale venue showdown armed with real daylight tools.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Panic over the subpoena and beg Roman to settle with Dante to keep his name secret.",
                    "original_chosen_reaction": "Laugh dryly at his Beat 1 fake-girlfriend lounge opener, refuse to cower, and immediately diagnose the raw SMTP header flaw in Delgado's Miami smear.",
                    "new_light_reframe": "Pays off Dennis's entire 44-beat growth arc from terrified student to composed engineer and strategist.",
                    "voice_fingerprint_check": "Crisp San Jose engineer voice ('defusing luggage', 'hi-fi swap meet', 'raw SMTP headers', 'backup IP block').",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Warmly forgive Roman and volunteer to testify in Phoenix as his loyal friend.",
                    "original_chosen_reaction": "Explode with sharp territorial fury over Keene's fax and offer Nadia Osei's public docket number strictly out of unsentimental self-preservation.",
                    "new_light_reframe": "Honors Valeria's hard invariant ('never sacrifice her gaming host license for Roman's conscience') while escalating Dante's exposure naturally.",
                    "voice_fingerprint_check": "Sharp casino-host executive snap ('our ledgers were permanently closed', 'sink your anti-SLAPP timeline myself', 'Do not waste it').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Dennis laugh easily about his Beat 1 opener lands deeper than any VIP applause ever did—real proof that honest work actually sticks.",
                    "whole_life_pressure": "Down to $2,810 in checking after airfare and two nights at the $79 Camelback motel; hasn't eaten since morning coffee in San Francisco.",
                    "sensory_perceptions": {
                        "sight": "Dry purple desert sky above palm silhouettes; neon vacancy sign flickering pink across Camelback Road.",
                        "hearing": "Distant highway hum and the soft click of his phone screen locking.",
                        "touch_and_kinesthetics": "Warm desert breeze drying the back of his cotton shirt.",
                        "smell": "Dusty creosote, warm asphalt, and distant mesquite grill smoke.",
                        "taste": "Flat bottled water.",
                    },
                    "triggered_memories": ["Dennis climbing the blackjack terrace steps nine nights ago holding an untouched club soda, humiliated by a canned script."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_clarity",
                        "hidden_underlying_emotion": "quiet_pride_in_dennis_paired_with_sharp_tension_ahead_of_ray_mendoza_tomorrow",
                    },
                    "needs": ["Confront Ray Mendoza and his twelve Phoenix attendees in complete daylight tomorrow morning and pull Delgado's raw email headers"],
                    "intentions": "Awaiting player move for Saturday morning at Ray Mendoza's Scottsdale roastery studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Standing up to a real legal threat without flinching feels completely ordinary now that he stopped pretending to be someone else.",
                    "whole_life_pressure": "Packing two restored vintage Marantz speakers into his hatchback before Saturday's 9:00 AM swap meet with Maya.",
                    "sensory_perceptions": {
                        "sight": "Warm brass glow of a freshly soldered amplifier tube on his San Jose desk.",
                        "hearing": "Low vinyl crackle from a test record spinning softly.",
                        "touch_and_kinesthetics": "Cool aluminum toggle switches.",
                        "smell": "Rosin solder flux and lemon oil wood polish.",
                        "taste": "Cold sparkling cider.",
                    },
                    "triggered_memories": ["Staring at Hannah across the mahogany bar feeling like a counterfeit salesman."],
                    "emotions": {
                        "surface_emotion": "calm_amused_confidence",
                        "hidden_underlying_emotion": "genuine_gratitude_for_a_mentor_who_finally_told_him_the_unvarnished_truth",
                    },
                    "needs": ["Enjoy Saturday morning with Maya and stay alert in case Roman needs a header trace"],
                    "intentions": "Pack the speakers and text Maya to confirm 9:00 AM coffee.",
                    "internal_monologue": "Let that Scottsdale lawyer fish all he wants. I didn't break any law, and Roman didn't hide from me this time. Hope Ray actually kept those email headers.",
                    "offscreen_activity": "Finishes packing his vintage speakers for Saturday's swap meet with Maya and keeps his forensic header script ready on his laptop.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "White-hot pride at having survived Monday and Tuesday cleanly refuses to tolerate a Scottsdale club promoter poking her compliance file.",
                    "whole_life_pressure": "High-limit baccarat VIP arriving from Macau at 8:00 PM requiring personal floor greeting.",
                    "sensory_perceptions": {
                        "sight": "Faxed Arizona preservation cover sheet sitting face-down on Nadia Osei's mahogany desk.",
                        "hearing": "Muted chime of the Mirage executive elevator.",
                        "touch_and_kinesthetics": "Sharp leather folder edge against her palm.",
                        "smell": "French perfume and cool recycled casino air.",
                        "taste": "Crisp chilled water.",
                    },
                    "triggered_memories": ["Dante swaggering onto her terrace Monday noon acting untouchable."],
                    "emotions": {
                        "surface_emotion": "razor_controlled_fury",
                        "hidden_underlying_emotion": "cold_professional_satisfaction_watching_dante_step_on_a_nevada_regulatory_mine",
                    },
                    "needs": ["Keep Mirage strictly off Arizona dockets while ensuring Nadia's public Gaming Enforcement docket number burns Dante cleanly"],
                    "intentions": "Confirm with Nadia Osei when the public Gaming Enforcement case reference posts.",
                    "internal_monologue": "Morales really faxed a preservation threat to a licensed Nevada compliance office? Amateur hour. Nadia is going to hang that Scottsdale shell out to dry by Sunday.",
                    "offscreen_activity": "Confers briefly with Nadia Osei to ensure the Nevada Gaming Enforcement public docket number for Apex Hospitality Scottsdale clears for release by Sunday afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": s44},
        "player_handoff": {
            "active_dilemma": "Dennis armed you with a forensic SMTP header lead against Delgado, and Valeria offered Nadia Osei's public Gaming Enforcement docket number if you protect her casino—meanwhile Clark County's 5:00 PM sanction clock just struck with zero word from Tarek.",
            "prompt": "Time-skip to Saturday 10:15 AM at Ray Mendoza's Scottsdale roastery studio where your twelve-person workshop deposit sits frozen under Victor Delgado's overnight Rio smear packet. How do you face Ray, Marcus, and your twelve registered attendees without a single persuasive routine?",
        },
    }
    beats.append((p44, b44))

    # =========================================================================
    # BEAT 45: Midpoint — Twelve Chairs in Daylight
    # (Time-skip #3: +17h 35m -> Saturday Scottsdale Roastery Studio)
    # (Plants Trigger #2: trg_phoenix_daylight_compact)
    # =========================================================================
    p45 = (
        "Time-skip seventeen hours and thirty-five minutes to Saturday 10:15 AM inside Ray Mendoza's sunlit concrete-and-cedar roastery studio in Scottsdale, where Marcus Holloway has set up twelve folding chairs beside a wide espresso bar. "
        "Ray Mendoza holds Victor Delgado's printed overnight Miami smear packet beside my frozen twelve-hundred-dollar deposit receipt while all twelve registered Phoenix men wait on an open speaker-check bridge before tomorrow's session. "
        "I do not spin, flatter Ray, or blame Delgado first. I lay a clean printout of my exact unredacted March sixteenth, 2024 Rio quote from December's section three right beside my signed Tuesday alumni breach notice on Ray's cedar counter, tap the speaker unmuted, and address Ray and all twelve men plainly: "
        "\"The Miami email calling me a former Vegas pickup coach is half smear and half real history, Ray, and every man on this line deserves the ugly half straight from my mouth. "
        "In March twenty twenty-four I got drunk in Rio and recorded a sixteen-second voice note mocking lonely engineers who paid me four grand. That exact quote prints verbatim in Pacific Monthly next month. "
        "I blew up Velvet Tuesday night to stop a Miami broker from spamming a hundred and eighty-four former clients, and I am down to twenty-eight hundred dollars. "
        "Anyone on this line who wants a full three-hundred-dollar refund right now, say your name and I wire it before noon. No pitch, no persuasion. Ray, if nobody stays, keep your room and just forward me the raw SMTP header of that Miami email.\""
    )
    s45 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Bright Arizona sun pours through steel-framed windows across twelve folding chairs and sacks of roasted coffee beans. RAY MENDOZA (49), compact and flint-eyed in a canvas work apron, stands behind the cedar counter beside MARCUS HOLLOWAY (36). Delgado's printed dossier lies beside a speakerphone showing twelve active Phoenix check-in lines.",
        "",
        "ROMAN",
        f"The Miami email calling me a former Vegas pickup coach is half smear and half real history, Ray, and every man on this line deserves the ugly half straight from my mouth. In March twenty twenty-four I got drunk in Rio and recorded a sixteen-second voice note mocking lonely engineers who paid me four grand. That exact quote prints verbatim in Pacific Monthly next month. I blew up Velvet Tuesday night to stop a Miami broker from spamming a hundred and eighty-four former clients, and I am down to twenty-eight hundred dollars. Anyone on this line who wants a full three-hundred-dollar refund right now, say your name and I wire it before noon. No pitch, no persuasion. Ray, if nobody stays, keep your room and just forward me the raw SMTP header of that Miami email. {sc('N', 'rule_or_effect', 'trg_phoenix_daylight_compact', 100, {'name': 'The Twelve-Chair Daylight Ledger', 'targets': ['npc_marcus', 'npc_ray_mendoza', 'npc_delgado'], 'condition': 'Roman stakes his entire Phoenix rebuild and last $2,810 on total transparency: placing his verbatim March 16 Rio quote and public alumni breach notice before Ray Mendoza and all twelve attendees with instant refunds and zero persuasive framing. If at least eight men stay freely, Ray unfreezes the studio and hands over Delgado raw email headers; if Roman spins or hides history, Marcus walks permanently.', 'exceptions': ['Voids immediately if Roman accepts back-door venue money or pressures any refunding attendee', 'Does not shield Roman from genuine attendee disgust over the March 16 Rio tape'], 'hard_invariants': ['Ray Mendoza judges partners strictly by verifiable candor rather than sales polish', 'Marcus refuses to co-host a workshop built on scrubbed history'], 'intensity_driver': 'twelve_phoenix_attendees_and_venue_owner_weigh_raw_rio_quote_live', 'cooldown_or_timer_hours': 24.0, 'activation_status': 'active'}, 'Roman triggers The Twelve-Chair Daylight Ledger risking his last cash on unvarnished accountability', trigger_id='trg_phoenix_daylight_compact', targets=['npc_marcus', 'npc_ray_mendoza', 'npc_delgado'])}",
        "",
        "Three tense seconds stretch across the speakerphone before an attendee voice cuts in sharp and clipped.",
        "",
        "ATTENDEE #1 (V.O.)",
        "Honestly? Hearing you mocked guys like us in Rio kills it for me, Roman. Send my three hundred back.",
        "",
        "Two more voices follow briskly, polite and firm, calling out their names for refunds. Marcus exhales slowly, watching Roman pull out his banking app and send nine hundred dollars in three clean instant transfers without blinking.",
        "",
        "MARCUS",
        f"That's three out, Roman. Nine hundred gone off your balance right there. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 75, {'resources': 'three_refunds_paid_900_nine_honest_phoenix_attendees_confirmed_roman_cash_1910'}, 'Roman pays $900 in immediate no-spin refunds leaving nine committed Phoenix attendees and $1,910 in checking')}",
        "",
        "Then a quiet, grounded voice speaks up from line four: PAUL (32), an aerospace technician out of Mesa.",
        "",
        "PAUL (V.O.)",
        "Wait a second. Every other social coach online hides behind rented Lamborghinis and fake testimonials. You just refunded nine hundred bucks out of your last twenty-eight hundred because you wouldn't lie about a two-year-old tape. I'm staying for Sunday afternoon, Roman. So are the rest of us still on this bridge.",
        "",
        "Eight quiet confirmations ripple across the speakerphone. Ray Mendoza slides Delgado's glossy Miami dossier straight into the trash bin under his cedar counter, expression softening into dry, weathered respect.",
        "",
        "RAY MENDOZA",
        f"Most smooth talkers who rent my studio would have blamed a rival and begged for grace. You took a nine-hundred-dollar punch in daylight without changing your voice. Your twelve-hundred-dollar deposit is unfrozen, Halek. Nine chairs open at noon tomorrow. {sc('M', 'person_or_agent', 'npc_ray_mendoza', 75, {'location': 'scottsdale_roastery_studio', 'emotional': 'skeptical_guarded_hostility -> dry_earned_respect', 'social_relational': 'unfreezes_1200_deposit_and_forwards_delgado_raw_smtp_headers'}, 'Ray Mendoza unfreezes Roman workshop deposit after witnessing unspun accountability')}",
        "",
        "Ray taps his tablet twice, beaming a raw text file straight to Roman's inbox.",
        "",
        "RAY MENDOZA",
        "And there are the full raw mail headers from your Miami friend's burner drop. Whoever sent that smear packet forgot to strip the Brickell relay tag off line fourteen. Go earn your coffee tomorrow.",
    ])
    b45 = {
        "turn_metadata": {
            "beat_id": 45,
            "scene_title": "Twelve Chairs in Daylight",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2026-10-31T10:15:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 10:15 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 35 minutes",
            "calendar_check": "Advances +17h35m monotonically overnight from Friday 2026-10-30T16:40:00Z to Saturday 2026-10-31T10:15:00Z inside Ray Mendoza's Scottsdale roastery studio.",
            "why_cut_here": "Cuts on the costly daylight victory: Roman takes a real $900 financial hit (down to $1,910), yet nine men stay freely, Ray unfreezes the studio, and Roman secures Delgado's raw Brickell SMTP relay header.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his honest Phoenix rebuild judged strictly on unvarnished truth; Ray Mendoza and the twelve attendees want to know whether Roman is another slick Vegas hustler hiding ugly history.",
                    "what_if_they_fail": "All twelve attendees bolt, Ray keeps the room shut, and Delgado kills Roman's honest livelihood before day one.",
                    "why_now": "Saturday morning check-in precedes Sunday's scheduled workshop by twenty-six hours, and Delgado's overnight smear already froze the venue.",
                },
                "value_charge_flip": "frozen workshop & $2,810 savings: blocked -> $900 poorer ($1,910 left), yet venue unfrozen, nine authentic students locked, and Brickell SMTP proof captured",
                "active_opposition_and_clock": "Sunday 12:00 PM workshop; Saturday afternoon Maricopa anti-SLAPP drop; Sunday 8:00 PM Eastern insurer cutoff; Tarek's Friday 5:00 PM status still ominously silent.",
                "someone_behaves_badly": "Three registered attendees refuse to forgive the ugly March 16 Rio audio and pull $900 immediately off Roman's dwindling checking balance—proving accountability hurts for real.",
            },
            "core_problem": "IS: Delgado assumed exposing Roman's worst 2024 tape would destroy his clean Phoenix rebuild instantly. SHOULD: Real trust and craft survive sunlight precisely because you refuse to conceal what you used to be.",
            "pressure_and_dilemma": "Absorb an immediate $900 refund bleed out of his last $2,810 without trying to close or persuade the departing men, staking everything on whoever chooses to stay freely.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman completely inverts Tarek's old Strip playbook—taking a $900 hit cleanly rather than reframing or upselling—earning real craft credibility.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's forensic SMTP tip pays off directly through Ray Mendoza's forwarded Brickell relay header.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Roman openly quotes his own upcoming Section Three liability without blaming Pacific Monthly or leaning on Hannah.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Ray's raw SMTP header supplies independent tortious-interference evidence linking Delgado's Brickell relay to the Scottsdale attack.",
                },
                {
                    "trigger_id": "trg_phoenix_daylight_compact",
                    "status": "firing",
                    "targets": ["npc_marcus", "npc_ray_mendoza", "npc_delgado"],
                    "interaction_or_collision": "Newly planted Twelve-Chair Daylight Ledger clears its first test at steep $900 cash cost while unlocking the room for Sunday.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Roman admitted his March 16 Rio quote verbatim and refunded $900 on the spot without sales spin", "Nine attendees chose freely to stay for Sunday noon"],
                    "falsely_believes": ["The Miami smear sender is just a bitter petty competitor rather than part of a live Arizona defamation suit"],
                    "hides": ["Quiet admiration for a man who eats a nine-hundred-dollar loss without changing his posture"],
                    "must_not_know": ["About Hannah Cole's Pacific Monthly subpoena or Tarek's perjury docket"],
                    "nested_tom": ["Ray believes Marcus thinks Roman might try talking the three refunding guys back into their seats."],
                },
                "npc_marcus": {
                    "knows": ["Roman is down to $1,910 after refunding three men cleanly", "Sunday's nine-person workshop is green-lit at Ray's studio"],
                    "falsely_believes": ["Roman's worst weekend hurdle is now behind him"],
                    "hides": ["Massive relief that he didn't stake his local Phoenix reputation on a fake reform act"],
                    "must_not_know": ["About Bradford Keene's Maricopa subpoena or Victor Delgado currently arriving in Scottsdale"],
                    "nested_tom": ["Marcus believes Ray expected Roman to walk out furious when three men asked for refunds."],
                },
                "npc_delgado": {
                    "knows": ["Just flew into Scottsdale to meet Bradford Keene and Dante Morales before their afternoon court drop"],
                    "falsely_believes": ["His overnight Miami smear packet permanently killed Ray Mendoza's studio booking"],
                    "hides": ["Vindictive eagerness to watch Keene hand Roman Tarek's freshly signed Saturday coercion declaration"],
                    "must_not_know": ["That Ray Mendoza just forwarded his unstripped Brickell SMTP relay header straight to Roman"],
                    "nested_tom": ["Delgado believes Roman has zero legal or financial stamina left to fight Monday's defamation complaint."],
                },
            },
            "cause_and_effect": "Beat 44 Dennis SMTP tip -> Because Roman lays his verbatim Rio quote on Ray's counter and refunds $900 with zero persuasion, nine attendees stay freely, Ray unfreezes the room, and Roman captures Delgado's unstripped Brickell relay header -> Roman walks toward the Maricopa courthouse annex armed with SMTP proof yet financially stretched to $1,910.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Have all twelve men clap enthusiastically and cheer Roman's redemption speech.",
                    "original_chosen_reaction": "Let three men walk away disgusted by the Rio quote—costing Roman a brutal $900—and let Ray's respect come solely from watching Roman take the real punch without shifting into sales mode.",
                    "new_light_reframe": "Enforces 'yes, but at a steep cost' dramaturgy and proves genuine craft beats transactional smoothness precisely when it hurts.",
                    "voice_fingerprint_check": "Dry working-owner economy ('Most smooth talkers who rent my studio', 'took a nine-hundred-dollar punch', 'Go earn your coffee tomorrow').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching $900 vanish from his balance stings sharply, yet feeling nine adults choose the room with eyes wide open quiets every old Vegas reflex.",
                    "whole_life_pressure": "Bank balance now sits at $1,910; Maricopa anti-SLAPP declaration must be notarized and filed with Arthur Glick's local Arizona counsel before 2:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Bright sun warming cedar counter grain; Delgado's glossy dossier crumpled inside the trash bin.",
                        "hearing": "Grind of espresso beans behind the bar and eight calm confirmations clicking off the speakerphone.",
                        "touch_and_kinesthetics": "Warm phone screen against his thumb after confirming three instant bank wires.",
                        "smell": "Fresh dark-roast coffee beans and warm cedar.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing in Suite 1408 handing Gavin a four-thousand-dollar cashier's check without flinching."],
                    "emotions": {
                        "surface_emotion": "bruised_grounded_resolve",
                        "hidden_underlying_emotion": "deep_quiet_relief_that_the_honest_work_survived_daylight_even_at_real_cost",
                    },
                    "needs": ["File his sworn Maricopa anti-SLAPP declaration with local counsel this afternoon and trace Delgado's Brickell SMTP header"],
                    "intentions": "Awaiting player move outside the Maricopa court annex.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of dealing with flaky Scottsdale event promoters make him instinctively allergic to polish and immediately respectful of quiet accountability.",
                    "whole_life_pressure": "Afternoon espresso wholesale delivery due in forty minutes.",
                    "sensory_perceptions": {
                        "sight": "Roman wiring nine hundred dollars in thirty seconds without arguing with a single caller.",
                        "hearing": "Quiet sigh of relief from Marcus beside the folding chairs.",
                        "touch_and_kinesthetics": "Heavy canvas apron strings knotted at his ribs.",
                        "smell": "Freshly ground Guatemalan roast.",
                        "taste": "Rich espresso crema.",
                    },
                    "triggered_memories": ["A fitness guru last year who screamed at his staff for twenty minutes when two clients asked for refunds."],
                    "emotions": {
                        "surface_emotion": "weathered_dry_approval",
                        "hidden_underlying_emotion": "quiet_respect_for_a_man_willing_to_eat_his_own_mistakes_in_public",
                    },
                    "needs": ["Keep his studio schedule clean and prep for Sunday's nine-person workshop"],
                    "intentions": "Forward the raw SMTP header and get back to roasting.",
                    "internal_monologue": "Three guys walked and he didn't even blink or try a closing line. That Miami smear packet belongs in the garbage right where I threw it.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Relief washes over his shoulders realizing he won't have to apologize to nine local contacts for vouching for Roman.",
                    "whole_life_pressure": "Picking up his daughter from soccer practice in Tempe at 1:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Nine folding chairs suddenly looking real and solid in the morning sun.",
                        "hearing": "Paul's steady voice coming through the speakerphone.",
                        "touch_and_kinesthetics": "Clipboard edge resting against his hip.",
                        "smell": "Coffee dust and sun-warmed concrete.",
                        "taste": "Dry morning tea.",
                    },
                    "triggered_memories": ["Reading Roman's Tuesday 10:30 PM data-breach email and deciding right then to help him rebuild cleanly in Phoenix."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_relief",
                        "hidden_underlying_emotion": "quiet_concern_over_how_thin_roman_cash_margin_just_became",
                    },
                    "needs": ["Confirm Sunday's nine-person roster and keep logistics tight for Roman"],
                    "intentions": "Send updated Sunday noon room confirmations to the nine remaining attendees.",
                    "internal_monologue": "Nineteen hundred bucks left and he still didn't flinch. Tomorrow's room is going to be the real thing.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s45},
        "player_handoff": {
            "active_dilemma": "You absorbed a brutal $900 refund bleed down to $1,910, yet nine attendees stayed freely, Ray unfroze Sunday's studio, and you now hold Delgado's unstripped Brickell SMTP header. Next stop: filing your sworn Maricopa anti-SLAPP declaration.",
            "prompt": "Time-skip four hours to Saturday 2:20 PM as you walk out of the Maricopa Superior Court Annex drop-box in Old Town Scottsdale—and Victor Delgado steps straight out of the stucco arcade beside Bradford Keene waving a freshly notarized Saturday morning sheet bearing Tarek Haddad's name. How do you meet the ambush?",
        },
    }
    beats.append((p45, b45))

    # =========================================================================
    # BEAT 46: Reversal — The Courthouse Parking Lot Ambush
    # (Time-skip +4h 05m -> Maricopa Courthouse Plaza; Multi-Rule Collision!)
    # =========================================================================
    p46 = (
        "Time-skip four hours and five minutes to Saturday 2:20 PM on the sun-baked flagstone walkway outside Old Town Scottsdale's Maricopa annex right after dropping my notarized anti-SLAPP declaration and Judge Castellano's certified docket with local Arizona counsel. "
        "Victor Delgado steps out from the shaded stucco arcade in crisp white linen beside Scottsdale attorney Bradford Keene, who holds a freshly notarized one-page sheet up in the sunlight. "
        "I stop six feet short without checking my pockets or giving Delgado an inch of ground, speaking evenly: "
        "\"Long flight from Miami just to stand on hot concrete, Delgado. Before Mr. Keene waves whatever piece of paper you bought off a desperate man in Las Vegas yesterday afternoon, you ought to check line fourteen of the raw SMTP headers Ray Mendoza just handed me in Scottsdale. "
        "Your Brickell proxy forgot to strip its relay tag off that overnight venue smear, which means tortious interference just jumped straight onto my Maricopa docket. Now show me what Tarek signed.\""
    )
    s46 = "\n".join([
        "EXT. MARICOPA COURTHOUSE PLAZA - AFTERNOON",
        "",
        "Harsh afternoon glare bounces off pale sandstone steps and palm trunks. VICTOR DELGADO stands crisp in white resort linen, dark sunglasses gleaming beside BRADFORD KEENE (44), silver watch catching the light as he holds out a single notarized sheet. Roman stands square on the walkway with his stamped blue filing copy in one hand.",
        "",
        "ROMAN",
        f"Long flight from Miami just to stand on hot concrete, Delgado. Before Mr. Keene waves whatever piece of paper you bought off a desperate man in Las Vegas yesterday afternoon, you ought to check line fourteen of the raw SMTP headers Ray Mendoza just handed me in Scottsdale. Your Brickell proxy forgot to strip its relay tag off that overnight venue smear, which means tortious interference just jumped straight onto my Maricopa docket. Now show me what Tarek signed. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'maricopa_courthouse_plaza', 'knowledge_gained': 'filed_notarized_arizona_anti_slapp_declaration_with_local_counsel'}, 'Roman files sworn Maricopa anti-SLAPP declaration and confronts Delgado with Ray Mendoza Brickell SMTP header')}",
        "",
        "Delgado's smile freezes half a second behind his dark lenses, then widens into a sharp, mean sneer.",
        "",
        "DELGADO",
        f"Cute guess about an anonymous email, Halek, though I hear three of your precious twelve coffee-shop students just took nine hundred bucks back off your last twenty-eight hundred. Hard to finance an Arizona tortious-interference claim on nineteen hundred dollars, isn't it? Show him the real news, Brad. {sc('M', 'person_or_agent', 'npc_delgado', 50, {'location': 'maricopa_courthouse_plaza', 'emotional': 'furious_vindictive_vendetta -> rattled_gliding_cruelty', 'knowledge_gained': 'roman_holds_raw_smtp_header_linking_brickell_proxy_to_scottsdale_venue_smear'}, 'Delgado masks sharp alarm over the SMTP leak by mocking Roman depleted $1,910 cash reserve')}",
        "",
        "Keene smoothly flips the notarized sheet toward Roman, letting the fresh Nevada notary seal catch the desert sun.",
        "",
        "BRADFORD KEENE",
        f"Supplemental Declaration of Tarek Haddad, executed this morning in Clark County after Mr. Haddad satisfied his twenty-five-hundred-dollar court fine yesterday at four-forty-eight p.m. In it, your former partner testifies under oath that his Wednesday recall affidavit was procured under extreme duress and financial coercion by you outside courtroom fourteen. {sc('W', 'object', 'obj_tarek_coercion_sheet', 100, {'spatial_location': 'keene_briefcase_and_manhattan_legal_queue', 'functional_or_digital_state': 'notarized_saturday_declaration_claiming_roman_coerced_wednesday_recall'}, 'Bradford Keene unveils notarized Tarek Haddad coercion declaration undermining Roman Clark County shield')}",
        "",
        "Keene taps his silver watch once, polished voice dropping into crisp, lethal business cadence.",
        "",
        "BRADFORD KEENE",
        f"My office emails this declaration directly to Arthur Glick at Pacific Monthly at four-fifteen today. Without Haddad's recall standing clean, your anti-SLAPP shield evaporates, Manhattan's liability carrier drops section four tomorrow evening, and my Rule Forty-Five subpoena proceeds straight into Ms. Cole's raw interview audio to depose your Silicon Valley engineer on Monday. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 75, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_coercion_sheet_shatters_anti_slapp_pillar_ahead_of_sunday_insurer_cutoff'}, 'Keene deploys Tarek coercion declaration to break Pacific Monthly insurance shield and force raw audio discovery', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
        "",
        "Delgado leans half a step closer, lowering his sunglasses just enough to let cold satisfaction show.",
        "",
        "DELGADO",
        f"Withdraw your anti-SLAPP filing before Sunday six p.m. and let section four die quietly, Halek, or Monday morning Brad serves a two-hundred-fifty-thousand-dollar defamation complaint on a guy sleeping in a seventy-nine-dollar Camelback motel. Enjoy your nine folding chairs tomorrow. {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_apparent_betrayal_collides_with_roman_broke_daylight_stand'}, 'Tarek apparent paid recantation deals a devastating blow to Roman daylight strategy', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Keene slips Tarek's notarized declaration neatly into his leather portfolio, leaving Roman holding only his blue stamped receipt in the blinding Scottsdale glare as both men stride calmly toward a black sedan.",
    ])
    b46 = {
        "turn_metadata": {
            "beat_id": 46,
            "scene_title": "The Courthouse Parking Lot Ambush",
            "location_id": "loc_maricopa_courthouse_plaza",
            "in_world_timestamp": "2026-10-31T14:20:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 2:20 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 5 minutes",
            "calendar_check": "Advances +4h05m monotonically from Saturday 2026-10-31T10:15:00Z to 2026-10-31T14:20:00Z outside the Maricopa Superior Court Annex.",
            "why_cut_here": "Cuts on the crushing Act III reversal: Keene unveils Tarek's freshly notarized Saturday coercion declaration heading to Arthur Glick at 4:15 PM, threatening to shatter Section Four and unmask Dennis Monday.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Keene and Delgado want Roman to fold his anti-SLAPP filing by Sunday 6:00 PM; Roman wants to pin Delgado's Brickell SMTP smear and keep Pacific Monthly's libel defense upright.",
                    "what_if_they_fail": "Arthur Glick pulls Section Four Sunday night, Dennis faces a Monday Rule 45 deposition, and Roman gets buried under a $250,000 Arizona defamation suit.",
                    "why_now": "Keene emails Tarek's notarized coercion sheet to Manhattan in less than two hours (4:15 PM), directly inside the 48-hour insurer countdown.",
                },
                "value_charge_flip": "morning Phoenix momentum: rising -> crushed brutally by Tarek's notarized Saturday recantation",
                "active_opposition_and_clock": "4:15 PM email to Arthur Glick; Sunday 6:00 PM Arizona / 8:00 PM Eastern insurer cutoff; $250,000 Monday defamation filing.",
                "someone_behaves_badly": "Victor Delgado cruelly mocks Roman's $900 refund bleed and $79 Camelback motel while Bradford Keene weaponizes a bought recantation to threaten Dennis's Monday deposition.",
            },
            "core_problem": "IS: Dante's $2,500 Friday cash payoff appears to have purchased Tarek's sworn recantation, knocking out the central legal support of Roman's anti-SLAPP filing. SHOULD: A paid witness recantation should carry its own proof of corruption if Roman can uncover how Tarek executed it.",
            "pressure_and_dilemma": "Fold quietly before Sunday 6:00 PM to dodge a $250,000 lawsuit while watching Section Four die, OR stand firm on $1,910 and uncover how Keene obtained Tarek's signature before Arthur Glick pulls the plug.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's apparent cash-for-recantation flip looks like the ultimate vindication of Strip cynicism—unless Tarek hid a self-preserving twist inside Keene's own document.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Keene explicitly threatens Monday Rule 45 deposition of Dennis if the anti-SLAPP shield collapses.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Keene's 4:15 PM email directly targets Arthur Glick and Claire Bennett's insurer threshold.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "The Maricopa Discovery Vise tightens to breaking point as Tarek's notarized Saturday declaration undercuts Roman's filing.",
                },
                {
                    "trigger_id": "trg_phoenix_daylight_compact",
                    "status": "active_latent",
                    "targets": ["npc_marcus", "npc_ray_mendoza", "npc_delgado"],
                    "interaction_or_collision": "Delgado mocks Roman's $900 refund bleed, unaware Ray's forwarded Brickell SMTP header just linked Delgado directly to Scottsdale tortious interference.",
                },
            ],
            "who_knows_what": {
                "npc_delgado": {
                    "knows": ["Roman refunded three Phoenix attendees leaving $1,910 and holds a raw Brickell SMTP header from Ray Mendoza", "Keene is emailing Tarek's Saturday declaration to Manhattan at 4:15 PM"],
                    "falsely_believes": ["Tarek's Saturday declaration cleanly neutralizes Clark County without exposing Dante's $2,500 cash payment"],
                    "hides": ["Sharp internal alarm that his Brickell proxy left line fourteen unstripped in Ray's inbox"],
                    "must_not_know": ["That Tarek planted a witness-tampering poison pill inside paragraph three of his own declaration"],
                    "nested_tom": ["Delgado believes Roman thinks the SMTP header alone can stop a $250,000 defamation claim."],
                },
                "npc_bradford_keene": {
                    "knows": ["Tarek paid his $2,500 fine at 4:48 PM Friday and notarized a Saturday morning declaration delivered by Dante's runner"],
                    "falsely_believes": ["Dante's courier handed Tarek the exact clean draft Keene emailed Friday morning without edits"],
                    "hides": ["Mild haste because he skimmed only page one's caption before walking out to ambush Roman"],
                    "must_not_know": ["That Tarek slipped a factual poison pill into paragraph three on page two naming Dante's $2,500 sanction payoff before notarizing"],
                    "nested_tom": ["Keene believes Arthur Glick will fold within ninety minutes of reading Tarek's caption."],
                },
            },
            "cause_and_effect": "Beat 45 Scottsdale studio unfreezing -> Because Roman drops his anti-SLAPP declaration and confronts Delgado with the Brickell SMTP leak, Keene springs Tarek's freshly notarized Saturday coercion declaration heading to Arthur Glick at 4:15 PM -> Roman hits Act III's darkest crisis heading back to his motel room.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bradford_keene",
                    "obvious_cliche_reaction": "Threaten Roman physically or boast cartoonishly about bribing Tarek.",
                    "original_chosen_reaction": "Speak in spotless civil-litigation polish, citing exact 4:48 PM fine satisfaction and insurance-carrier leverage—betraying only subtle arrogance by relying on Dante's courier to bring back a 'clean' notarized sheet.",
                    "new_light_reframe": "Makes Keene a credible, chilling opponent while planting the exact organic flaw (he hasn't scrutinized Tarek's edited paragraph three yet!) that detonates in Beats 49 and 51.",
                    "voice_fingerprint_check": "Silk-suit Arizona litigator polish ('procured under extreme duress', 'liability carrier drops section four', 'two-hundred-fifty-thousand-dollar defamation complaint').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Tarek's notarized name in Keene's fist hits like a gut punch, yet a sharp analytical edge notices Keene never handed over page two to read.",
                    "whole_life_pressure": "$1,910 in checking; Sunday workshop at noon; Hannah arriving in Phoenix separately with local counsel this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Black sedan rolling silently down the Scottsdale palm drive; harsh sun gleaming off the blue stamped filing copy in his fingers.",
                        "hearing": "Dry rustle of palm fronds and distant afternoon traffic.",
                        "touch_and_kinesthetics": "Hot dry breeze through his dark suit jacket.",
                        "smell": "Sun-baked sandstone and exhaust.",
                        "taste": "Dry desert dust.",
                    },
                    "triggered_memories": ["Tarek's flat rasp at SFO Gate B14 saying twenty-five hundred cash was walking across hot asphalt toward his motel door."],
                    "emotions": {
                        "surface_emotion": "stone_still_analytical_focus",
                        "hidden_underlying_emotion": "cold_burning_alarm_that_dennis_and_section_four_just_lost_their_clark_county_anchor",
                    },
                    "needs": ["Regroup at the Camelback motel, see how Manhattan reacts to Keene's 4:15 PM email, and figure out whether Tarek truly sold out"],
                    "intentions": "Awaiting player move back at the Phoenix motel room.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Stung sharply by Roman naming line fourteen of the Brickell SMTP header, covering real legal anxiety with extra cruelty over Roman's $79 motel.",
                    "whole_life_pressure": "Brickell partners demanding an explanation Monday morning for the dead $9,000 CSV buy and Stripe reserve.",
                    "sensory_perceptions": {
                        "sight": "Roman standing completely still on the concrete without flinching at the $250,000 threat.",
                        "hearing": "Quiet click of the black sedan door unlocking.",
                        "touch_and_kinesthetics": "Cool leather steering wheel waiting inside the shaded car.",
                        "smell": "Expensive cedar cologne and hot pavement.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Watching six Stripe chargeback alerts blow up his Brickell dashboard Wednesday morning."],
                    "emotions": {
                        "surface_emotion": "predatory_mocking_triumph",
                        "hidden_underlying_emotion": "sharp_nervous_heat_over_how_fast_roman_traced_the_brickell_proxy",
                    },
                    "needs": ["Make sure Keene breaks Pacific Monthly by Sunday evening so nobody ever opens discovery into Biscayne Apex's proxy logs"],
                    "intentions": "Get back to Dante's Scottsdale condo and verify Keene sent the 4:15 PM Manhattan blast.",
                    "internal_monologue": "How the hell did that coffee-shop owner hand him raw headers already? Doesn't matter. Once Glick sees Haddad's recantation at four-fifteen, this broke bastard won't have a lawyer left by Sunday night.",
                },
                {
                    "character_id": "npc_bradford_keene",
                    "entity_type": "human",
                    "unconscious_effects": "Overconfidence in rapid weekend litigation leads him to trust Dante's courier delivered the exact template without auditing page two line by line.",
                    "whole_life_pressure": "Wife expects him at a 6:00 PM Paradise Valley charity dinner.",
                    "sensory_perceptions": {
                        "sight": "Fresh Nevada notary stamp visible on the top corner of the folded sheet inside his portfolio.",
                        "hearing": "Delgado's crisp leather loafers on sandstone.",
                        "touch_and_kinesthetics": "Heavy chilled sedan door handle.",
                        "smell": "Leather interior and air-conditioned cedar.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Closing three resort libel disputes in twenty-four hours simply by filing a sharp weekend affidavit."],
                    "emotions": {
                        "surface_emotion": "polished_corporate_detachment",
                        "hidden_underlying_emotion": "mild_irritation_at_delgado_sloppy_miami_email_headers",
                    },
                    "needs": ["Transmit Tarek's notarized declaration to Arthur Glick at 4:15 PM and force Sunday withdrawal"],
                    "intentions": "Have his paralegal scan and transmit Tarek's declaration to Manhattan.",
                    "internal_monologue": "Delgado is sloppy, and Morales hides half his facts, yet Haddad's recantation kills their anti-SLAPP shield cold. Glick will be begging for a quiet section-four cut by Sunday noon.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s46},
        "player_handoff": {
            "active_dilemma": "Bradford Keene just ambushed you with a notarized Saturday morning 'coercion' declaration from Tarek Haddad—hitting Arthur Glick's Manhattan inbox at 4:15 PM and threatening to collapse Section Four and expose Dennis Monday.",
            "prompt": "Time-skip three hours and twenty-five minutes to Saturday 5:45 PM in your stark $79 Phoenix motel room as Hannah steps inside from her separate local-counsel briefing carrying Claire's brutal verdict—right before an unexpected text pings from Tarek's Vegas number. How do you face the all-is-lost hour?",
        },
    }
    beats.append((p46, b46))

    # =========================================================================
    # BEAT 47: All Is Lost — The Notary Trap and the Unlisted Ping
    # (Time-skip +3h 25m -> Phoenix Motel Room; Beat 3 Silver Ring Callback)
    # =========================================================================
    p47 = (
        "Time-skip three hours and twenty-five minutes to Saturday 5:45 PM inside my stark seventy-nine-dollar Camelback motel room as dusty orange twilight settles behind vinyl blinds. "
        "Hannah knocks once from the courtyard walkway after locking her audio drive and press files inside Pacific Monthly's local counsel safe downtown and filing a formal recusal on Arizona docket reporting so zero shield waiver can stick. "
        "I leave my own laptop shut across the laminated desk beside my stamped blue filing receipt and meet her at the open doorway plainly: "
        "\"Before you step over the threshold, keep your press bag outside this room and do not share a syllable of Arthur Glick's private legal memo. "
        "Tell me only what hit the public Arizona docket at four-fifteen, because Bradford Keene ambushed me outside the courthouse at two-twenty waving a notarized Saturday morning declaration from Tarek claiming I coerced his Wednesday recall. "
        "I am down to nineteen hundred ten dollars after three Phoenix refunds, and I need to know straight whether Claire is pulling section four tomorrow night.\""
    )
    s47 = "\n".join([
        "INT. PHOENIX MOTEL ROOM - DUSK",
        "",
        "Low orange desert light leaks through crooked vinyl blinds onto a worn quilted bedspread and a single blue court filing receipt on the laminate desk. HANNAH stands just inside the doorway wearing a light denim jacket over a soft grey tank, hands completely empty, zero press tote or recorder anywhere near her.",
        "",
        "ROMAN",
        f"Before you step over the threshold, keep your press bag outside this room and do not share a syllable of Arthur Glick's private legal memo. Tell me only what hit the public Arizona docket at four-fifteen, because Bradford Keene ambushed me outside the courthouse at two-twenty waving a notarized Saturday morning declaration from Tarek claiming I coerced his Wednesday recall. I am down to nineteen hundred ten dollars after three Phoenix refunds, and I need to know straight whether Claire is pulling section four tomorrow night. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'phoenix_motel_room', 'emotional': 'stone_still_analytical_focus -> stark_unflinching_realism'}, 'Roman maintains strict privilege discipline at his motel door while facing the collapse of his Clark County anchor')}",
        "",
        "Hannah closes the motel door half an inch shy of latching, showing both open palms with dry, exhausted steadiness.",
        "",
        "HANNAH",
        f"Relax, Halek. My audio drive is locked in local First Amendment counsel's downtown safe, I booked my own room four miles east near Old Town, and I already filed formal recusal from any Arizona court coverage so Keene cannot touch our shield statute. Only public fact I am giving you is this: Keene served Tarek's Saturday declaration at four-fifteen, and unless verified primary proof breaks it before tomorrow at six p.m. Arizona time, Manhattan's carrier forces Claire to cut section four cleanly. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'phoenix_motel_room', 'emotional': 'contained_professional_fire -> sober_clear_eyed_bracing', 'social_relational': 'locks_editorial_drive_with_local_counsel_to_protect_shield_law'}, 'Hannah secures her audio in local counsel custody and delivers the grim Sunday 6 PM Arizona cutoff')}",
        "",
        "She walks two steps toward the laminated desk, glancing down at Roman's empty left hand resting beside his blue filing copy.",
        "",
        "HANNAH",
        f"And Samira Patel just got assigned to cover tomorrow's Maricopa hearing if Keene forces one. Look at your left hand, Roman. The hammered silver ring has been sitting in a Vegas trash tray for four days, you just refunded nine hundred dollars out of your last twenty-eight hundred so nine strangers in Scottsdale could choose freely, and Tarek still looks like he sold out for twenty-five hundred cash. Tell me honestly: do you actually believe daylight beats a twenty-five-hundred-dollar buyout? {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'hannah_recuses_from_arizona_docket_keeping_firewall_spotless_while_section_four_hangs_by_a_thread'}, 'Hannah formal recusal preserves the Dual-Byline Firewall under maximum subpoena pressure', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Before Roman can answer, his phone vibrates sharp and loud against the laminate beside the blue court receipt. Both look down at the lit screen: a direct SMS from TAREK HADDAD.",
        "",
        "HANNAH",
        f"Read it out loud, Roman. Do not touch my phone, do not ask me for notes, just read what your old partner sent from Las Vegas. {sc('W', 'object', 'obj_tarek_sms_clue', 75, {'spatial_location': 'roman_phone_phoenix_motel_desk', 'functional_or_digital_state': 'tarek_text_pointing_to_page_two_notary_stamp_and_sunday_10am_scottsdale_diner'}, 'Tarek texts Roman pointing to page two of his Saturday declaration and setting a 10 AM Sunday Scottsdale meet')}",
        "",
        "The screen glows crisp in the darkening motel room: TAREK HADDAD: 'Did not touch his four grand. Read paragraph three on page two beside the notary stamp. Sunset Grill patio, Scottsdale, 10 AM Sunday. Come alone or I walk.'",
        "",
        "HANNAH",
        f"Sunset Grill at ten tomorrow morning. And Keene only waved page one in your face outside the courthouse. Leave that right there on the desk until morning, Halek. Tonight I am completely off the clock until my cab comes at midnight. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_page_two_clue_opens_narrow_sunday_morning_reversal_window'}, 'Tarek unexpected SMS pointing to page two opens a razor-thin Sunday morning path to break Keene subpoena', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
    ])
    b47 = {
        "turn_metadata": {
            "beat_id": 47,
            "scene_title": "The Notary Trap and the Unlisted Ping",
            "location_id": "loc_phoenix_motel_room",
            "in_world_timestamp": "2026-10-31T17:45:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 5:45 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 25 minutes",
            "calendar_check": "Advances +3h25m monotonically from Saturday 2026-10-31T14:20:00Z to 2026-10-31T17:45:00Z inside Roman's Camelback motel room.",
            "why_cut_here": "Cuts at the exact hinge between all-is-lost despair and a cryptic Sunday 10:00 AM lifeline from Tarek pointing straight to paragraph three on page two of Keene's own declaration.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clarity on Manhattan's insurer cutoff without breaching Hannah's shield privilege; Hannah wants to preserve her legal firewall while facing the brutal likelihood that Section Four dies at 6:00 PM Sunday.",
                    "what_if_they_fail": "Section Four gets cut cleanly tomorrow evening and Keene presses forward toward Dennis's Monday deposition.",
                    "why_now": "Keene already served Tarek's declaration at 4:15 PM, leaving twenty-four hours before the Sunday 6:00 PM Arizona cutoff.",
                },
                "value_charge_flip": "all-is-lost legal collapse: bleak -> cracked open by Tarek's unexpected Sunset Grill text",
                "active_opposition_and_clock": "16h 15m to Tarek's Sunday 10:00 AM Sunset Grill meet; 18h 15m to Roman's nine-person noon workshop; 24h 15m to Manhattan's insurer cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even spotless ethics and $900 in painful refunds seemed powerless against a $2,500 cash buyout until Tarek's text hints Keene didn't read page two. SHOULD: Real accountability means protecting the ethics wall first and trusting truth to hold under pressure.",
            "pressure_and_dilemma": "Keep total editorial separation (zero talk of Section Four copy or legal strategy) while deciding whether to trust Tarek's 10:00 AM solo diner meet in Scottsdale tomorrow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Hannah echoes Beat 3's hammered silver ring as Roman sits at rock-bottom $1,910, right as Tarek's cryptic text proves Tarek did not simply roll over for Dante's four grand.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Hannah locked her raw Dennis audio inside local First Amendment counsel's safe so no accidental waiver can ever endanger Dennis.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah's formal recusal from Arizona court coverage and separate hotel booking keep the Dual-Byline Firewall 100% legally intact.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Tarek's SMS pointing to paragraph three on page two offers the first real lever to flip Keene's own filing back on Dante.",
                },
                {
                    "trigger_id": "trg_phoenix_daylight_compact",
                    "status": "active_latent",
                    "targets": ["npc_marcus", "npc_ray_mendoza", "npc_delgado"],
                    "interaction_or_collision": "Nine Phoenix attendees wait for noon tomorrow while Roman runs on $1,910.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Keene served Tarek's declaration at 4:15 PM", "Her audio drive is locked in local counsel's safe and Samira Patel handles Arizona docket coverage", "Tarek texted Roman pointing to paragraph three on page two and Sunset Grill at 10:00 AM Sunday"],
                    "falsely_believes": ["Tarek might be angling for a last-minute cash squeeze of his own at Sunset Grill"],
                    "hides": ["Fierce quiet tenderness watching Roman protect her ethics wall even while broke and cornered"],
                    "must_not_know": ["The exact witness-tampering sentence Tarek inserted into paragraph three on page two"],
                    "nested_tom": ["Hannah believes Roman knows Keene never read page two closely outside the courthouse."],
                },
                "npc_tarek": {
                    "knows": ["He drove straight down US-93 from Vegas to Scottsdale after notarizing his declaration Saturday morning", "He holds the original courier cash receipt and Devon Reyes's burner SIM"],
                    "falsely_believes": ["Roman might bring a lawyer or try to wire him up at Sunset Grill"],
                    "hides": ["Grim relish at watching Dante's polished Scottsdale attorney step on a landmine he built himself"],
                    "must_not_know": ["That Hannah is in Phoenix right now"],
                    "nested_tom": ["Tarek believes Roman thinks Tarek folded completely yesterday afternoon."],
                },
            },
            "cause_and_effect": "Beat 46 courthouse ambush -> Because Hannah locks her audio drive with local counsel and recuses from Arizona docket coverage before delivering Claire's Sunday 6 PM cutoff, Tarek's timely SMS cracks open a hidden page-two flaw ahead of Sunday morning -> Both earn one brief, quiet evening off the clock before Sunday's storm.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Violate Arthur Glick's privilege warning by bringing her laptop and strategizing over her raw recordings.",
                    "original_chosen_reaction": "Show empty palms at the doorway, prove she locked her audio drive with local counsel and booked her own hotel across town, challenge Roman's belief in daylight honestly, and claim her off-the-clock evening cleanly.",
                    "new_light_reframe": "Honors Arthur Glick's exact legal rule from Beat 42 while elevating the romantic tension through disciplined adult integrity.",
                    "voice_fingerprint_check": "Crisp reporter clarity ('locked in local First Amendment counsel's downtown safe', 'silver ring has been sitting in a Vegas trash tray', 'completely off the clock until my cab comes at midnight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Relief at seeing Hannah safeguard her own career cleanly merges with electric curiosity over what Tarek hid beside that notary stamp.",
                    "whole_life_pressure": "Three hours of sleep; $1,910 checking balance; two massive Sunday appointments back to back (10 AM Tarek, 12 PM nine Phoenix attendees).",
                    "sensory_perceptions": {
                        "sight": "Glowing white SMS lines on his phone screen beside the blue court filing copy; warm sunset stripes through dusty blinds.",
                        "hearing": "Buzz of a distant Camelback neon transformer and soft click of the motel latch.",
                        "touch_and_kinesthetics": "Cool laminate desk edge under his palm.",
                        "smell": "Dry desert air and faint clean detergent from Hannah's denim jacket.",
                        "taste": "Flat bottled water.",
                    },
                    "triggered_memories": ["Twisting the heavy hammered silver ring off his hand at the mahogany bar eight nights ago."],
                    "emotions": {
                        "surface_emotion": "taut_steady_alertness",
                        "hidden_underlying_emotion": "fierce_gratitude_for_hannah_presence_and_cautious_hope_over_tarek_clue",
                    },
                    "needs": ["Leave legal talk cleanly on the desk until morning and share one real unguarded evening with Hannah before Sunday's storm"],
                    "intentions": "Awaiting player move for the quiet Saturday night off the clock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Professional vigilance finally exhales the second she sees Roman respect her privilege boundary before she even crosses the door.",
                    "whole_life_pressure": "Scheduled midnight cab back to her Old Town hotel; local counsel check-in call at 8:30 AM Sunday.",
                    "sensory_perceptions": {
                        "sight": "Stark beige motel walls contrasting wildly with the Strip penthouse where they started.",
                        "hearing": "Low hum of the window AC unit cycling on.",
                        "touch_and_kinesthetics": "Warm desert air fading into cool autumn evening through the open transom.",
                        "smell": "Clean cedar soap and warm desert dust.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Thursday night's rain on Twenty-Fourth Street—realizing the quiet steadiness traveled with them all the way to a cheap Arizona motel."],
                    "emotions": {
                        "surface_emotion": "clear_eyed_warm_restraint",
                        "hidden_underlying_emotion": "deep_unhurried_desire_to_hold_onto_this_real_closeness_before_sunday_hits",
                    },
                    "needs": ["Step completely off the legal clock for a few honest hours before Sunday's showdown"],
                    "intentions": "Let the work stay on the laminate desk and stay close with Roman until her midnight cab.",
                    "internal_monologue": "A seventy-nine-dollar motel off Camelback with nineteen hundred bucks left and a Scottsdale subpoena hanging over both of us—and somehow I'd rather be in this room than any VIP suite on Las Vegas Boulevard.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s47},
        "player_handoff": {
            "active_dilemma": "Hannah locked her audio drive in local counsel's safe and recused from Arizona docket coverage to keep your shield intact, while Tarek's sudden SMS points to paragraph three on page two of Keene's declaration ahead of a 10:00 AM Sunday solo meet at Sunset Grill.",
            "prompt": "Time-skip three hours and forty-five minutes to Saturday 9:30 PM inside the quiet Phoenix motel room after dinner takeout boxes are cleared and both phones sit face-down on the desk, completely off the clock before Hannah's midnight cab back to Old Town. How do you meet her in the stillness before Sunday's storm?",
        },
    }
    beats.append((p47, b47))

    # =========================================================================
    # BEAT 48: Contrast Breath — No Neon Past the Blinds
    # (Adult Consenting Intimacy: 50% Soft-Erotic Sensual Prose / 50% Crisp HBO Fade-to-Black)
    # =========================================================================
    p48 = (
        "Time-skip three hours and forty-five minutes to Saturday 9:30 PM inside the quiet Camelback motel room after we clear paper takeout containers into the corner bin and turn both phones face-down across the desk, leaving every Scottsdale lawyer and Manhattan clock outside until morning. "
        "Only a single low amber nightstand lamp lights the room as desert night air cools outside the half-open blinds. "
        "Hannah stands near the foot of the bed slipping off her denim jacket, watching me with that quiet, unhurried steadiness that has nothing left to test. "
        "I step within arm's reach without rushing or putting on a single ounce of performance and speak softly: "
        "\"No penthouse view, no bottle minimums, and two hours before your cab pulls up for Old Town, Hannah. "
        "Five years on the Strip I thought winning meant keeping everyone in the room half a step off balance so nobody ever saw what I actually wanted. "
        "Sitting here with nineteen hundred dollars left and tomorrow wide open, I do not want a single routine or an ounce of armor between us. Come here.\""
    )
    s48 = "\n".join([
        "INT. PHOENIX MOTEL ROOM - NIGHT",
        "",
        "One low amber nightstand lamp warms the stark motel walls. Both phones rest face-down across the laminate desk. HANNAH slips her denim jacket neatly over the wooden chair, standing in her soft grey cotton tank as desert cool filters through the cracked window.",
        "",
        "ROMAN",
        f"No penthouse view, no bottle minimums, and two hours before your cab pulls up for Old Town, Hannah. Five years on the Strip I thought winning meant keeping everyone in the room half a step off balance so nobody ever saw what I actually wanted. Sitting here with nineteen hundred dollars left and tomorrow wide open, I do not want a single routine or an ounce of armor between us. Come here. {sc('W', 'person_or_agent', 'pc_roman', 50, {'emotional': 'stark_unflinching_realism -> warm_unguarded_closeness'}, 'Roman drops all Vegas armor choosing quiet authentic closeness in the cheap motel room before Sunday')}",
        "",
        "Hannah steps smoothly into his reach, resting both warm palms flat over his ribs where his dark cotton shirt hangs open at the collar.",
        "",
        "HANNAH",
        f"Good. Because Vegas sold you noise and called it winning, Roman. Look around this ugly beige room. Nobody is scoring us, nobody is selling a table, and for two whole hours neither of us owes Manhattan or Scottsdale a single word. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'sober_clear_eyed_bracing -> warm_sensual_presence'}, 'Hannah steps openly into Roman space contrasting authentic stillness against Strip noise')}",
        "",
        "Her palms slide up over his collarbones to cup the sides of his neck, thumbs tracing slow, warm circles beneath his ear as she leans in. Her lips meet his softly first, unhurried and deeply warm, parting as a quiet exhale mingles between them.",
        "",
        "HANNAH",
        "Slow down right there. Let me actually feel tonight instead of racing straight into ten o'clock tomorrow.",
        "",
        "Roman's hands settle warmly along her waist, fingers caressing slowly up the curve of her spine beneath the soft cotton hem as she eases closer against his chest. Her head tilts back gently while his mouth leaves her lips to trace unhurried warmth down the line of her throat to the soft hollow above her collarbone, her fingers sliding smoothly into his hair.",
        "",
        "HANNAH",
        "Right there. Feel how quiet your hands are when you aren't trying to steer a room? That is the man I stayed in Nevada for, and the only man I came down to Phoenix to stand beside.",
        "",
        "She eases her mouth back against his in a deeper, lingering kiss, warm skin pressed close beneath the amber glow as she draws him gently back onto the quilted bedspread. Her free hand reaches once across the nightstand and clicks the brass lamp switch dark.",
        "",
        "HANNAH",
        f"Leave tomorrow on the desk, Roman. Tonight is ours. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'warm_sensual_presence -> deeply_anchored_mutual_intimacy', 'social_relational': 'chooses_unperformed_intimate_closeness_before_sunday_climax'}, 'Both consenting adults share deeply grounded soft-erotic intimacy before Sunday showdown')}",
        "",
        "FADE TO BLACK.",
    ])
    b48 = {
        "turn_metadata": {
            "beat_id": 48,
            "scene_title": "No Neon Past the Blinds",
            "location_id": "loc_phoenix_motel_room",
            "in_world_timestamp": "2026-10-31T21:30:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 9:30 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances +3h45m monotonically from Saturday 2026-10-31T17:45:00Z to 2026-10-31T21:30:00Z inside Roman's Camelback motel room.",
            "why_cut_here": "Cuts via crisp HBO FADE TO BLACK after an unhurried, non-graphic sensual threshold grounded in authentic mutual choice right before Sunday's high-stakes climax.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unguarded, unperformed closeness stripped of Strip status games; Hannah wants real, unhurried physical and emotional presence before her midnight cab back to Old Town.",
                    "what_if_they_fail": "They let Scottsdale subpoenas and exhaustion turn their last quiet night before print lock into anxious strategy.",
                    "why_now": "Hannah's cab arrives in two hours, both phones are off the clock, and Sunday brings three consecutive confrontations starting at 10:00 AM.",
                },
                "value_charge_flip": "pre-climax legal exhaustion: heavy -> transformed into deeply anchored adult intimacy and mutual courage",
                "active_opposition_and_clock": "Midnight cab preserving Hannah's separate Old Town room; Sunday 10:00 AM Tarek meet at Sunset Grill; Sunday 12:00 PM nine-person workshop; Sunday 6:00 PM Arizona insurer cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Las Vegas taught Roman to confuse status, leverage, and conquest with closeness. SHOULD: Authentic intimacy thrives even inside a cheap $79 motel room when both adults drop every mask and meet each other in stillness.",
            "pressure_and_dilemma": "Claim two quiet, unperformed hours together while respecting the strict midnight separation required to keep Hannah's journalistic shield untouchable.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman's complete absence of steering or scoring stands as the quiet antithesis of Velvet's old transactional mirror.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's audio remains locked safely downtown with local counsel while both step off duty.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Zero press notes or editorial copy enter the room, and Hannah's midnight cab to Old Town preserves complete legal separation.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Sunday's 10:00 AM Sunset Grill reveal waits right outside the blinds.",
                },
                {
                    "trigger_id": "trg_phoenix_daylight_compact",
                    "status": "active_latent",
                    "targets": ["npc_marcus", "npc_ray_mendoza", "npc_delgado"],
                    "interaction_or_collision": "Nine folding chairs at Ray Mendoza's studio await noon tomorrow.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Her midnight cab returns her to her separate Old Town hotel so zero legal waiver occurs", "Roman meets Tarek alone at Sunset Grill at 10:00 AM tomorrow"],
                    "falsely_believes": ["Her career choice after Monday print lock will simply be returning to San Francisco under six-month probation"],
                    "hides": ["Deep quiet certainty that she has never felt more grounded with another adult than in this stark $79 room"],
                    "must_not_know": ["That Claire Bennett is already weighing a lead Manhattan staff-writer offer if Hannah brings the Scottsdale ethics test home clean"],
                    "nested_tom": ["Hannah believes Roman knows neither of them wants Vegas glamour back at any price."],
                },
            },
            "cause_and_effect": "Beat 47 Tarek SMS lifeline -> Because both set legal panic aside on the desk and honor their strict off-the-clock boundary, they share deeply grounded soft-erotic intimacy before crisp HBO fade-to-black -> Roman wakes centered and unshakeable for Sunday morning's Sunset Grill confrontation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver breathless romance clichés or forget the real legal constraints waiting at midnight.",
                    "original_chosen_reaction": "Contrast the ugly $79 beige motel room warmly against Vegas noise, notice how quiet Roman's hands are when he isn't steering a room, and click the amber lamp dark with grounded adult warmth.",
                    "new_light_reframe": "Balances lush non-graphic soft-erotic sensuality with crisp HBO fade-to-black and weaves unspoken tension between hollow Strip hedonism and genuine presence.",
                    "voice_fingerprint_check": "Pure Hannah cadence ('ugly beige room', 'nobody is selling a table', 'how quiet your hands are when you aren't trying to steer a room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total absorption in warm touch and quiet breath replaces every lingering instinct to measure status or control outcomes.",
                    "whole_life_pressure": "10:00 AM Tarek meet at Sunset Grill; 12:00 PM nine-person workshop at Ray's studio; $1,910 checking balance.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamplight catching the curve of Hannah's collarbone and dark hair before the brass switch clicks dark.",
                        "hearing": "Quiet night air outside Camelback blinds and Hannah's warm exhale beside his ear.",
                        "touch_and_kinesthetics": "Warm palms sliding along his neck and jawline; soft cotton and warm skin beneath his fingers at her waist.",
                        "smell": "Clean cedar soap, cool desert night air, and warm skin.",
                        "taste": "Soft warmth of her mouth.",
                    },
                    "triggered_memories": ["The loud brass bass of the Strip lounge nine nights ago—now feeling completely hollow beside this quiet stillness."],
                    "emotions": {
                        "surface_emotion": "unhurried_warm_presence",
                        "hidden_underlying_emotion": "deep_steady_certainty_that_honest_craft_and_real_closeness_are_worth_every_scar",
                    },
                    "needs": ["Be fully present with Hannah before her midnight cab without looking past tonight"],
                    "intentions": "Awaiting player move for Sunday 10:05 AM at Sunset Grill patio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unguarded warmth grounded in knowing nothing between them is performed, hidden, or transactional.",
                    "whole_life_pressure": "Midnight cab confirmation alert set silently; 8:30 AM Sunday call with local First Amendment counsel.",
                    "sensory_perceptions": {
                        "sight": "Amber shadows falling across Roman's calm eyes as she switches off the bedside lamp.",
                        "hearing": "Crisp metallic click of the lamp switch and distant desert traffic.",
                        "touch_and_kinesthetics": "Steady warmth of his palms tracing her spine; his lips warm against the curve of her neck.",
                        "smell": "Warm skin and dry Arizona night air.",
                        "taste": "Warm closeness.",
                    },
                    "triggered_memories": ["Watching Roman slide his phone face-up in Noe Valley Friday morning without hiding a word."],
                    "emotions": {
                        "surface_emotion": "deep_unhurried_warmth",
                        "hidden_underlying_emotion": "quiet_fierce_wonder_at_how_real_this_feels_far_away_from_strip_theater",
                    },
                    "needs": ["Share two completely real hours together before stepping back into Sunday's legal arena"],
                    "intentions": "Switch off the nightstand lamp and hold onto tonight completely.",
                    "internal_monologue": "Two hours before my cab pulls up, nineteen hundred dollars in his pocket, and zero masks left in the room. Let tomorrow bring whatever it brings.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s48},
        "player_handoff": {
            "active_dilemma": "After two deeply grounded hours together before Hannah's midnight cab returned her to Old Town, Sunday morning has arrived—and Tarek Haddad is waiting alone on the Sunset Grill patio in Scottsdale.",
            "prompt": "Fade in Sunday 10:05 AM on the sunlit back patio of Sunset Grill in Scottsdale where Tarek sits in dark sunglasses beside an untouched black coffee. Walk up alone without threats or old routines and find out what he hid beside that notary stamp on page two.",
        },
    }
    beats.append((p48, b48))

    # =========================================================================
    # BEAT 49: Reframing Reveal — The Notary Stamp and the Prime Rib
    # (Time-skip #4: +12h 35m -> Sunday Scottsdale Diner; Beat 1 Wager Callback!)
    # =========================================================================
    p49 = (
        "Fade in twelve hours and thirty-five minutes later at Sunday 10:05 AM on the sun-bleached back patio of Sunset Grill in Scottsdale. "
        "Tarek sits alone at a corner metal table wearing dark sunglasses over a faded hoodie, untouched diner mug steaming beside a folded manila envelope. "
        "I pull out the steel chair opposite him with zero swagger, keep both hands visible on the tabletop, and speak straight: "
        "\"I came alone, Tarek, no lawyer and no recorder. Bradford Keene waved page one of your Saturday declaration in my face outside the courthouse yesterday, bragging that your twenty-five-hundred-dollar Clark County fine cleared at four-forty-eight Friday afternoon. "
        "You texted me you never touched his four grand and told me to read paragraph three on page two beside the notary stamp. Lay it on the steel, and tell me straight why you drove five hours from Vegas to hand it to me.\""
    )
    s49 = "\n".join([
        "FADE IN:",
        "",
        "EXT. SCOTTSDALE SUNSET GRILL PATIO - MORNING",
        "",
        "Bright desert sun bleaches concrete planters and green patio umbrellas. TAREK sits gaunt behind dark sunglasses beside a cold black coffee and a thin manila envelope. Roman takes the opposite metal chair cleanly, hands flat on the perforated steel.",
        "",
        "ROMAN",
        f"I came alone, Tarek, no lawyer and no recorder. Bradford Keene waved page one of your Saturday declaration in my face outside the courthouse yesterday, bragging that your twenty-five-hundred-dollar Clark County fine cleared at four-forty-eight Friday afternoon. You texted me you never touched his four grand and told me to read paragraph three on page two beside the notary stamp. Lay it on the steel, and tell me straight why you drove five hours from Vegas to hand it to me. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_sunset_grill_patio'}, 'Roman meets Tarek alone in Scottsdale daylight with zero manipulation or hidden recorder')}",
        "",
        "Tarek slides a crisp two-page notarized copy plus a small zip bag across the steel tabletop, corners of his mouth twisting into a dry, unsentimental smirk.",
        "",
        "TAREK",
        f"Do not start getting misty-eyed, Halek, I did not find Jesus on Highway Ninety-Three. Dante Morales threw me under the Mirage terrace table Monday morning while smiling at Valeria. When his sleek little Lexus runner walked across my motel lot Friday afternoon waving twenty-five hundred cash for Judge Castellano's clerk, I knew Dante was going to stiff me on the extra four grand the second Monday print lock passed. {sc('M', 'person_or_agent', 'npc_tarek', 50, {'location': 'scottsdale_sunset_grill_patio', 'emotional': 'cornered_calculating_bitterness -> dry_vindictive_self_preservation'}, 'Tarek confirms he acted strictly out of cynical Strip self-preservation rather than sudden saintliness')}",
        "",
        "He taps one nicotine-stained fingernail squarely onto paragraph three on page two, right above the raised Nevada notary seal.",
        "",
        "TAREK",
        f"Keene emailed a sloppy Word doc to Dante's runner and never checked page two after I printed it at Kinko's. Read paragraph three out loud: 'This supplemental statement is executed following Mr. Dante Morales's cash courier delivering two thousand five hundred dollars to satisfy my Clark County court sanction on October thirtieth in exchange for withdrawing my October twenty-eighth recall.' Then I walked straight into a strip-mall notary and had it stamped under oath. {sc('W', 'object', 'obj_tarek_poison_pill_packet', 100, {'spatial_location': 'scottsdale_sunset_grill_table', 'functional_or_digital_state': 'notarized_page_two_exposing_dante_2500_witness_payoff_plus_courier_receipt_and_devon_burner_sim'}, 'Tarek delivers notarized page-two witness-tampering poison pill, cash courier receipt, and Devon burner SIM')}",
        "",
        "Tarek nudges the small zip bag two inches closer, revealing a pink cash-courier receipt and a cracked prepaid SIM card.",
        "",
        "TAREK",
        f"Inside the bag: my photographed cash-courier receipt from room one-eighteen and the prepaid SIM Dante used to text Devon Reyes that five-hundred-dollar Zelle code. Keene just emailed his own client's felony witness-tampering confession straight to Pacific Monthly's lawyers in Manhattan! {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 75, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_page_two_poison_pill_turns_keene_own_filing_into_dante_witness_tampering_bomb'}, 'Tarek page-two notary trap detonates Bradford Keene defamation claim from the inside', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
        "",
        "Tarek pushes back his steel chair and stands slowly, slipping his keys out of his faded hoodie pocket.",
        "",
        "TAREK",
        f"Nine days ago on that blackjack terrace I bet you prime rib at Carbone you couldn't fly without instruments, Roman. Look at you: down to nineteen hundred bucks in a desert motel, still preaching straight lines. Terrible business model, partner. I still don't buy your religion. I just hate watching Dante Morales walk away laughing. Bury him before six o'clock and lose my number. {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_honors_transactional_code_by_burning_dante_while_closing_velvet_era_forever'}, 'Tarek keeps his hard transactional invariant intact while handing Roman the decisive weapon against Dante', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Tarek drops three crumpled dollar bills beside his untouched coffee cup and walks out through the sunlit patio gate without looking back once.",
    ])
    b49 = {
        "turn_metadata": {
            "beat_id": 49,
            "scene_title": "The Notary Stamp and the Prime Rib",
            "location_id": "loc_scottsdale_diner_patio",
            "in_world_timestamp": "2026-11-01T10:05:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 10:05 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 35 minutes",
            "calendar_check": "Advances +12h35m monotonically overnight from Saturday 2026-10-31T21:30:00Z to Sunday 2026-11-01T10:05:00Z on Sunset Grill patio in Scottsdale.",
            "why_cut_here": "Cuts as Tarek walks out of Roman's life forever—preserving his cynical transactional pride while leaving Roman holding the notarized page-two witness-tampering bomb, cash courier receipt, and Devon Reyes burner SIM.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to know why Tarek sent the page-two clue; Tarek wants Dante Morales buried for burning him Monday without pretending to convert to Roman's morality.",
                    "what_if_they_fail": "Keene's Saturday declaration stands unchallenged and Manhattan insurers pull Section Four at 6:00 PM Arizona time.",
                    "why_now": "Eight hours remain until Manhattan's 6:00 PM Arizona / 8:00 PM Eastern insurer cutoff, and Roman's nine-person workshop starts in two hours.",
                },
                "value_charge_flip": "devastating witness recantation: catastrophic -> inverted into a self-detonating witness-tampering confession filed by Keene himself",
                "active_opposition_and_clock": "1h 55m until Roman's nine-person Scottsdale workshop; 7h 55m until Manhattan's insurer cutoff.",
                "someone_behaves_badly": "Tarek flatly rejects redemption, mocks Roman's $1,910 'terrible business model' using Beat 1's Carbone prime rib bet, and tells Roman to lose his number.",
            },
            "core_problem": "IS: Dante assumed buying a broke Vegas hustler for $2,500 guaranteed blind compliance. SHOULD: Treating people purely as disposable transactions breeds precisely the ruthless street counter-strike Tarek just planted on page two.",
            "pressure_and_dilemma": "Deliver Tarek's poison-pill packet strictly through public/legal channels (never through Hannah!) while still showing up fully present for his nine paying Phoenix attendees at noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's hard invariant ('transactional game is the only honest currency') achieves its crowning ironic payoff: Tarek burns Dante strictly for breaking Vegas honor, closing Beat 1's blackjack terrace wager.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Devon's original prepaid burner SIM proves Dante's bribery directly without ever touching Dennis's audio or naming Valeria's casino.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Roman will deliver this evidence strictly on the formal legal table, never privately through Hannah.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Keene already emailed page two to Manhattan without scrutinizing paragraph three, handing Arthur Glick instant felony witness-tampering ammunition.",
                },
                {
                    "trigger_id": "trg_phoenix_daylight_compact",
                    "status": "active_latent",
                    "targets": ["npc_marcus", "npc_ray_mendoza", "npc_delgado"],
                    "interaction_or_collision": "Roman has under two hours to reach Ray Mendoza's studio and earn his nine attendees' trust.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Judge Castellano's $2,500 fine is legally paid using Dante's own courier money", "Roman now holds page two, the courier receipt, and the burner SIM"],
                    "falsely_believes": ["He will never hear Roman Halek's name again after leaving Scottsdale"],
                    "hides": ["A tiny, unacknowledged sliver of respect that Roman showed up alone with zero bluff"],
                    "must_not_know": ["About Hannah's presence in Scottsdale or Claire's upcoming Manhattan offer"],
                    "nested_tom": ["Tarek believes Dante thinks Keene's Saturday filing already won the weekend."],
                },
                "npc_dante": {
                    "knows": ["Keene scheduled a 5:00 PM Sunday Civic Plaza conference call with Arthur Glick's local Arizona counsel to force a formal section-four withdrawal"],
                    "falsely_believes": ["Tarek's Saturday declaration cleanly buried Clark County"],
                    "hides": ["Nervous sweat waiting for Nevada Gaming Enforcement's Monday morning inquiry"],
                    "must_not_know": ["That Tarek edited paragraph three on page two to admit Dante's $2,500 cash payoff under oath and just handed Roman the courier receipt"],
                    "nested_tom": ["Dante believes Roman is broke and cornered inside his cheap Camelback motel."],
                },
            },
            "cause_and_effect": "Beat 47 Tarek SMS -> Because Tarek hated Dante's Monday Mirage betrayal and suspected Dante would stiff him on the $4,000, he used Dante's $2,500 to satisfy Judge Castellano while notarizing a paragraph-three witness-tampering confession and handing Roman the receipt and burner SIM -> Roman now holds decisive daylight proof as he heads to Ray Mendoza's noon workshop.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Apologize tearfully for stealing the client list and hug Roman as redeemed brothers.",
                    "original_chosen_reaction": "Sneer dryly that he didn't find Jesus on Highway 93, explain his ruthless Kinko's paragraph-three trap out of pure street spite toward Dante, mock Roman's $1,910 business model with Beat 1's Carbone prime rib bet, and walk away permanently.",
                    "new_light_reframe": "Delivers an unforgettable, 100% in-character exit that respects Tarek's hard invariant while paying off Beat 1's opening wager.",
                    "voice_fingerprint_check": "Unmistakable Tarek voice ('find Jesus on Highway Ninety-Three', 'sleek little Lexus runner', 'prime rib at Carbone', 'lose my number').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Admiration for Tarek's ice-cold survival cunning mixes with quiet sadness watching the last remnant of his Vegas years walk through the sunlit patio gate.",
                    "whole_life_pressure": "Workshop at Ray Mendoza's studio starts in under two hours; still needs Nadia Osei's public Gaming Enforcement docket number from Valeria before evening.",
                    "sensory_perceptions": {
                        "sight": "Raised circular Nevada notary seal pressed deep over paragraph three; three crumpled dollar bills pinned beneath Tarek's cold coffee mug.",
                        "hearing": "Metallic latch of the patio gate swinging shut behind Tarek.",
                        "touch_and_kinesthetics": "Warm plastic zip bag holding the cracked prepaid SIM and pink courier slip.",
                        "smell": "Sun-heated concrete, bacon grease from the diner vents, and stale coffee.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Standing on the blackjack terrace nine nights ago while Tarek bet prime rib that unscripted honesty couldn't survive ninety seconds."],
                    "emotions": {
                        "surface_emotion": "sharp_quiet_awe",
                        "hidden_underlying_emotion": "sober_finality_closing_the_chapter_on_tarek_and_old_velvet_forever",
                    },
                    "needs": ["Get straight to Ray Mendoza's studio, teach nine men honestly at noon, and receive Valeria's public Gaming Enforcement docket number before the 5:00 PM showdown"],
                    "intentions": "Awaiting player move inside Ray Mendoza's Scottsdale roastery studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Vindictive pride finally feels clean: his court fine is paid with Dante's money and Dante's lawyer is walking straight into a buzzsaw.",
                    "whole_life_pressure": "Quarter tank of gas left to drive back to Nevada and pack out of room 118 before checkout.",
                    "sensory_perceptions": {
                        "sight": "Roman sitting completely steady in a plain dark shirt without gloating or preaching.",
                        "hearing": "Gravel crunching under his scuffed loafers outside the patio gate.",
                        "touch_and_kinesthetics": "Warm steering wheel waiting in the parking lot.",
                        "smell": "Desert sage and fried diner potatoes.",
                        "taste": "Cold bitter coffee.",
                    },
                    "triggered_memories": ["Dante casually telling Valeria on Monday morning that Tarek didn't even have a real contract."],
                    "emotions": {
                        "surface_emotion": "dry_cynical_detachment",
                        "hidden_underlying_emotion": "dark_street_satisfaction_knowing_morales_just_paid_for_his_own_funeral",
                    },
                    "needs": ["Get back to Nevada with zero warrants and start fresh far away from both Dante and Roman"],
                    "intentions": "Drive back up US-93 and disappear from Las Vegas coaching circles cleanly.",
                    "internal_monologue": "Judge Castellano got her twenty-five hundred out of Dante's pocket, Roman didn't try to preach, and Morales is about to learn what happens when you stiff a guy who knows how to use a notary. We're even.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s49},
        "player_handoff": {
            "active_dilemma": "Tarek just handed you the notarized page-two witness-tampering confession, Dante's cash-courier receipt, and Devon Reyes's burner SIM before walking out of your life for good. Now nine paying Phoenix men are gathering at Ray Mendoza's roastery studio for noon.",
            "prompt": "Time-skip three hours and twenty-five minutes to Sunday 1:30 PM mid-session inside Ray Mendoza's Scottsdale studio as you coach Paul through unscripted listening—right when Valeria calls with Nadia Osei's public Gaming Enforcement confirmation and Bradford Keene's 5:00 PM Old Town ultimatum slips under the door. How do you close the studio cleanly?",
        },
    }
    beats.append((p49, b49))

    # =========================================================================
    # BEAT 50: Recognition — Twelve Chairs, Nine Men, Zero Tricks
    # (Time-skip +3h 25m -> Scottsdale Roastery Studio; Beat 1-2 Callback;
    #  Resolves trg_phoenix_daylight_compact cleanly!)
    # =========================================================================
    p50 = (
        "Time-skip three hours and twenty-five minutes to Sunday 1:30 PM inside Ray Mendoza's sun-filled Scottsdale roastery studio, ninety minutes into our unscripted workshop with all nine men seated in a loose circle around plain wooden tables. "
        "Aerospace technician Paul just caught himself rehearsing a memorized opener mid-sentence and stopped laughing at his own nerves. "
        "Before taking our ten-minute coffee break, I answer Paul cleanly without a single Strip slogan, then step to the cedar side door where Marcus holds out my buzzing phone with Valeria's 702 number while Ray holds a crisp white courier envelope slipped under the studio glass: "
        "\"Notice what happened right there, Paul? Seven days ago a guy named Dennis froze at a Vegas bar because he tried delivering a canned story about a jealous girlfriend instead of listening to the person across from him. "
        "The second you dropped your rehearsed second sentence and laughed at yourself, every guy in this room leaned in because you were actually here. Take ten minutes for coffee.\" "
        "Then I step outside the cedar door, tap Valeria's line onto speaker beside Marcus and Ray, and ask straight: \"Tell me Nadia Osei posted the public docket number, Valeria.\""
    )
    s50 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "Afternoon desert light warms nine folding chairs arranged in an open circle. PAUL (32) grins in relaxed relief beside eight attentive Phoenix attendees pouring fresh coffee. Near the cedar side door, MARCUS hands Roman his buzzing phone while RAY MENDOZA holds a stiff white courier envelope stamped KEENE LAW GROUP.",
        "",
        "ROMAN",
        f"Notice what happened right there, Paul? Seven days ago a guy named Dennis froze at a Vegas bar because he tried delivering a canned story about a jealous girlfriend instead of listening to the person across from him. The second you dropped your rehearsed second sentence and laughed at yourself, every guy in this room leaned in because you were actually here. Take ten minutes for coffee. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'scottsdale_roastery_studio', 'emotional': 'sharp_quiet_awe -> calm_deep_craft_flow'}, 'Roman channels Dennis Beat 1 lesson into genuine unscripted teaching for his nine Phoenix students')}",
        "",
        "Paul gives Roman an easy nod as the nine men break into lively, unhurried conversation around the espresso bar. Outside the cedar side door, Roman clicks the phone onto speaker.",
        "",
        "ROMAN",
        "Tell me Nadia Osei posted the public docket number, Valeria.",
        "",
        "VALERIA (V.O.)",
        f"Public Nevada Gaming Control Enforcement inquiry number N-G-C-twenty-six-four-zero-nine-two, naming Apex Hospitality Scottsdale LLC strictly on outside commercial surveillance tampering. Zero mention of my casino floor, zero mention of any VIP host, and Nadia already uploaded the public notice to the state portal twenty minutes ago. Email that case number to your Manhattan lawyer and never call my direct line again, Roman. {sc('W', 'object', 'obj_ngc_public_docket', 100, {'spatial_location': 'nevada_gaming_portal_and_roman_phone', 'functional_or_digital_state': 'public_inquiry_ngc_26_4092_naming_apex_hospitality_scottsdale_with_zero_casino_attribution'}, 'Valeria delivers official public Nevada Gaming Enforcement docket number NGC-26-4092 while keeping Mirage completely unnamed')}",
        "",
        "Valeria's line clicks clean and final. Ray Mendoza hands Roman the stiff white courier envelope alongside a crisp green deposit check.",
        "",
        "RAY MENDOZA",
        f"First, the good paper: all nine of those men just put their names down on Marcus's sheet for next month's follow-up Saturday. Your twelve-hundred-dollar deposit is cleared back to your account plus your net workshop split, which puts honest working money in your pocket without a single Strip trick. {sc('N', 'rule_or_effect', 'trg_phoenix_daylight_compact', 100, {'activation_status': 'active -> expired', 'intensity_level': 'nine_students_rebooked_deposit_released_honest_phoenix_craft_established'}, 'The Twelve-Chair Daylight Ledger resolves cleanly as nine attendees rebook freely and Ray releases the deposit', trigger_id='trg_phoenix_daylight_compact', targets=['npc_marcus', 'npc_ray_mendoza', 'npc_delgado'])}",
        "",
        "Marcus taps the crisp white law-firm envelope in Roman's other hand, lowering his voice.",
        "",
        "MARCUS",
        f"And the courier who dropped that five minutes ago said Bradford Keene, Dante Morales, and Victor Delgado are holding an emergency pre-lock settlement conference at five p.m. inside Old Town Civic Plaza Suite four-ten with Pacific Monthly's local counsel on video. Finish our last two hours here, Roman, then go take those three pieces of daylight paper straight through their glass door. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 75, {'cohesion': 'small_honest_core_formed -> self_sustaining_nine_person_phoenix_practice', 'resources': 'deposit_1200_released_and_workshop_invoice_settled_honestly'}, 'Roman modest honest Phoenix communication practice locks in sustainable footing without Vegas theater')}",
    ])
    b50 = {
        "turn_metadata": {
            "beat_id": 50,
            "scene_title": "Twelve Chairs, Nine Men, Zero Tricks",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2026-11-01T13:30:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 1:30 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 25 minutes",
            "calendar_check": "Advances +3h25m monotonically from Sunday 2026-11-01T10:05:00Z to 2026-11-01T13:30:00Z inside Ray Mendoza's Scottsdale roastery studio.",
            "why_cut_here": "Cuts as Roman achieves genuine craft flow with nine rebooking students, secures public Gaming Enforcement docket NGC-26-4092 from Valeria, and receives Keene's 5:00 PM Old Town showdown summons.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants his honest nine-person workshop to stand on real human listening and needs Valeria's public regulatory docket number before 5:00 PM; Valeria wants Mirage forever sealed off the docket.",
                    "what_if_they_fail": "Roman enters Old Town Civic Plaza without regulatory corroboration, leaving Arthur Glick hesitant on insurer coverage.",
                    "why_now": "Keene's emergency settlement conference convenes at 5:00 PM—fifty minutes before Manhattan's 6:00 PM Arizona / 8:00 PM Eastern insurer cutoff.",
                },
                "value_charge_flip": "fragile honest rebuild: uncertain -> nine men rebooked, deposit cleared, and three ironclad public-record weapons assembled for 5:00 PM",
                "active_opposition_and_clock": "3h 30m until 5:00 PM Old Town Civic Plaza Suite 410 showdown; 4h 30m until Manhattan's insurer cutoff.",
                "someone_behaves_badly": "Valeria stays unsentimental to the last second, telling Roman coldly to never call her direct line again once she hands over NGC-26-4092.",
            },
            "core_problem": "IS: Teaching nine ordinary men to listen honestly yields modest working income instead of Strip penthouses—yet it generates real craft absorption, respect, and clean footing. SHOULD: That quiet earned footing must now face Dante, Delgado, and Keene inside Old Town Civic Plaza at 5:00 PM.",
            "pressure_and_dilemma": "Finish teaching the final two hours with total presence for his nine students instead of rushing out early, then walk straight into Suite 410 alone carrying strictly public-record proof.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis's Beat 1 fake-girlfriend lesson directly liberates Paul in Scottsdale, proving the honest method works cleanly across ordinary adults.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Valeria's public docket NGC-26-4092 proves outside bribery while keeping Mirage casino and Dennis 100% invisible.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Roman prepares to present all three public items formally on Glick's conference table without a single private whisper to Hannah.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "All three independent evidentiary pillars (Tarek's notarized page two + courier receipt, NGC-26-4092, and Ray's Brickell SMTP header) now converge on Suite 410 at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_phoenix_daylight_compact",
                    "status": "expired_explicitly",
                    "targets": ["npc_marcus", "npc_ray_mendoza", "npc_delgado"],
                    "interaction_or_collision": "Resolves and expires cleanly as all nine remaining Phoenix attendees rebook for next month and Ray releases the $1,200 deposit.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Nadia Osei posted public inquiry NGC-26-4092 naming Apex Hospitality Scottsdale LLC with zero Mirage reference"],
                    "falsely_believes": ["She has permanently closed the book on both Roman and Dante"],
                    "hides": ["Cool satisfaction that her casino license emerged spotless while Dante faces formal state enforcement"],
                    "must_not_know": ["About Tarek's page-two notary poison pill"],
                    "nested_tom": ["Valeria believes Roman will finally stay off Las Vegas Boulevard for good."],
                },
                "npc_marcus": {
                    "knows": ["All nine attendees signed up for next month", "Keene, Dante, and Delgado summoned local counsel to Suite 410 at 5:00 PM"],
                    "falsely_believes": ["Roman's evening meeting is simply a straightforward settlement drop"],
                    "hides": ["Genuine excitement watching an authentic Phoenix communication workshop take root"],
                    "must_not_know": ["About Hannah's presence inside Suite 410 or Claire Bennett's Manhattan ultimatum"],
                    "nested_tom": ["Marcus believes Ray is proud he backed Roman yesterday morning."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Nine attendees rebooked freely and Roman's deposit is cleared cleanly"],
                    "falsely_believes": ["Delgado's Miami smear is completely dead after yesterday's header forward"],
                    "hides": ["Quiet pride seeing his roastery studio host real human conversation instead of hustle theater"],
                    "must_not_know": ["About Nevada Gaming Enforcement docket NGC-26-4092"],
                    "nested_tom": ["Ray believes Roman finally found work that fits him."],
                },
            },
            "cause_and_effect": "Beat 49 Tarek poison pill -> Because Roman teaches his nine men honestly while Valeria delivers public Gaming Enforcement docket NGC-26-4092 and Ray releases the deposit, The Twelve-Chair Daylight Ledger resolves cleanly -> Roman enters Old Town Civic Plaza Suite 410 at 5:00 PM holding three independent public-record bombs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Wish Roman heartfelt luck and invite him back for drinks in Las Vegas sometime.",
                    "original_chosen_reaction": "Read out public docket NGC-26-4092 like a crisp wire confirmation, stress zero Mirage attribution, and tell him coolly never to call her direct line again.",
                    "new_light_reframe": "Gives Valeria a razor-sharp, unforgettable final beat true to her unsentimental Strip professionalism.",
                    "voice_fingerprint_check": "Exact Valeria steel ('zero mention of my casino floor', 'never call my direct line again, Roman').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching nine ordinary men laugh easily over real conversation fills him with a steady, unhurried absorption no Vegas podium ever produced.",
                    "whole_life_pressure": "Two hours left to finish teaching cleanly before changing into his charcoal suit for Suite 410 at 5:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Bright studio light falling over nine open faces; crisp green deposit check resting beside Keene's white law-firm envelope.",
                        "hearing": "Warm laughter from the espresso bar and the crisp click of Valeria ending her call forever.",
                        "touch_and_kinesthetics": "Heavy folded cardstock of Keene's summons against his fingers.",
                        "smell": "Fresh dark espresso roast and warm Scottsdale sun.",
                        "taste": "Clean black coffee.",
                    },
                    "triggered_memories": ["Dennis standing at the mahogany bar nine nights ago frozen behind a rehearsed jealous-girlfriend script."],
                    "emotions": {
                        "surface_emotion": "grounded_unhurried_purpose",
                        "hidden_underlying_emotion": "quiet_formidable_readiness_for_five_oclock_in_old_town",
                    },
                    "needs": ["Finish the workshop cleanly for his nine students, then dismantle Dante, Delgado, and Keene inside Suite 410 before 6:00 PM"],
                    "intentions": "Awaiting player move inside Old Town Civic Plaza Suite 410.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet craftsman satisfaction watching his space filled with genuine conversation instead of rented hype.",
                    "whole_life_pressure": "Sunday afternoon green-bean inventory count at 4:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Nine names inked cleanly onto Marcus's November signup clipboard.",
                        "hearing": "Easy murmur of nine men talking like real neighbors instead of sales marks.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting on his cedar bar.",
                        "smell": "Dark Guatemalan roast.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Opening his first roastery ten years ago on three thousand dollars and stubborn honesty."],
                    "emotions": {
                        "surface_emotion": "dry_satisfied_warmth",
                        "hidden_underlying_emotion": "genuine_hope_that_roman_comes_out_clean_from_that_five_oclock_meeting",
                    },
                    "needs": ["Keep coffee flowing for the final two hours of Roman's workshop"],
                    "intentions": "Brew another fresh pot for the break table.",
                    "internal_monologue": "Nine guys rebooked on their own without a single closing pitch. Whatever lawyer sent that white envelope is about to have a rough Sunday afternoon.",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Deep pride that their modest twelve-chair experiment actually held under real fire.",
                    "whole_life_pressure": "Driving home to Tempe for Sunday family dinner at 6:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Keene's embossed envelope beside the folded green deposit check.",
                        "hearing": "Paul chatting comfortably with two other attendees near the window.",
                        "touch_and_kinesthetics": "Pen clipped neatly to his shirt collar.",
                        "smell": "Warm coffee and cedar.",
                        "taste": "Iced tea.",
                    },
                    "triggered_memories": ["Doubting Friday morning whether Delgado's Miami smear had killed their workshop before day one."],
                    "emotions": {
                        "surface_emotion": "steady_encouraging_calm",
                        "hidden_underlying_emotion": "fierce_loyalty_toward_roman_earned_in_broad_daylight",
                    },
                    "needs": ["Keep the final workshop session running smoothly so Roman leaves for Old Town centered"],
                    "intentions": "Call the nine men back to their chairs after the ten-minute break.",
                    "internal_monologue": "Two hours left on the room, then Suite four-ten. Roman's finally fighting with real ground underneath his feet.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s50},
        "player_handoff": {
            "active_dilemma": "Your honest Phoenix workshop just locked nine rebooking students and cleared your deposit, and Valeria handed you public Nevada Gaming Enforcement docket NGC-26-4092—now Dante Morales, Victor Delgado, and Bradford Keene are waiting inside Old Town Civic Plaza Suite 410 with Manhattan on live video fifty minutes before the insurer cutoff.",
            "prompt": "Time-skip three hours and forty minutes to Sunday 5:10 PM as you walk alone into the glass-walled Old Town Scottsdale conference room opposite Dante, Delgado, and Keene while Claire Bennett and Arthur Glick watch on screen and Hannah sits strictly behind Pacific Monthly's press table. Lay down your three pieces of daylight proof.",
        },
    }
    beats.append((p50, b50))

    # =========================================================================
    # BEAT 51: Crisis — Old Town Daylight
    # (Time-skip +3h 40m -> Scottsdale Conference Room; Multi-Rule Collision Climax!)
    # =========================================================================
    p51 = (
        "Time-skip three hours and forty minutes to Sunday 5:10 PM, fifty minutes before Pacific Monthly's six p.m. Arizona insurer cutoff. "
        "I walk alone into the sunset-lit glass conference room of Old Town Civic Plaza Suite 410 wearing my plain charcoal suit with no tie and bare hands—no silver ring, zero glances toward Hannah seated strictly behind Pacific Monthly's press table with her legal recorder on the wood, while Claire Bennett and Arthur Glick look on from the wide Manhattan video screen. "
        "I stop opposite Dante Morales, Victor Delgado, and Bradford Keene and set three crisp public-record documents straight down the center of the glass table without raising my voice: "
        "\"Fifty minutes to Manhattan's cutoff, Mr. Keene, so let us skip the theater and read strictly public records. "
        "Item one: page two of your own client's Saturday Tarek Haddad declaration, paragraph three, where Mr. Haddad swore before a Nevada notary that Mr. Morales's courier delivered two thousand five hundred dollars cash on Friday to buy his recantation—clipped beside the pink courier receipt and the prepaid SIM used to bribe a Strip clerk. "
        "Item two: Nevada Gaming Control public inquiry N-G-C-twenty-six-four-zero-nine-two posted this afternoon naming Apex Hospitality Scottsdale LLC for surveillance tampering, with zero casino floor attribution. "
        "Item three: Ray Mendoza's unstripped SMTP header tying Victor Delgado's Brickell proxy directly to Friday's Scottsdale venue smear. "
        "Mr. Glick, you have your independent sworn proof without touching a syllable of Hannah's raw audio. Mr. Keene, read paragraph three to your client before he answers another word.\""
    )
    s51 = "\n".join([
        "INT. OLD TOWN SCOTTSDALE CONFERENCE ROOM - SUNSET",
        "",
        "Low orange sun floods glass walls overlooking Old Town palms. On one side sit DANTE MORALES (34), VICTOR DELGADO, and BRADFORD KEENE. Across the glass sits HANNAH behind a separate press table, recorder steady, zero personal glance toward Roman. On the wall screen, CLAIRE BENNETT and ARTHUR GLICK lean sharply forward from Manhattan. Roman sets three clipped packets squarely down the center glass.",
        "",
        "ROMAN",
        f"Fifty minutes to Manhattan's cutoff, Mr. Keene, so let us skip the theater and read strictly public records. Item one: page two of your own client's Saturday Tarek Haddad declaration, paragraph three, where Mr. Haddad swore before a Nevada notary that Mr. Morales's courier delivered two thousand five hundred dollars cash on Friday to buy his recantation, clipped beside the pink courier receipt and the prepaid SIM used to bribe a Strip clerk. Item two: Nevada Gaming Control public inquiry N-G-C-twenty-six-four-zero-nine-two posted this afternoon naming Apex Hospitality Scottsdale LLC for surveillance tampering, with zero casino floor attribution. Item three: Ray Mendoza's unstripped SMTP header tying Victor Delgado's Brickell proxy directly to Friday's Scottsdale venue smear. Mr. Glick, you have your independent sworn proof without touching a syllable of Hannah's raw audio. Mr. Keene, read paragraph three to your client before he answers another word. {sc('W', 'person_or_agent', 'pc_roman', 75, {'location': 'scottsdale_conference_room', 'emotional': 'calm_deep_craft_flow -> razor_daylight_command'}, 'Roman drops all three independent public-record bombs straight onto the Old Town conference table preserving Hannah firewall')}",
        "",
        "Bradford Keene snatches page two off the glass, scans three lines above the embossed notary seal, and drains chalk-white across his temples.",
        "",
        "BRADFORD KEENE",
        f"Dante! You told me Haddad signed my exact Friday draft! You sent a cash runner to pay a witness's court fine and NEVER READ PAGE TWO BEFORE MY OFFICE TRANSMITTED IT TO NEW YORK?! {sc('M', 'person_or_agent', 'npc_bradford_keene', 100, {'location': 'scottsdale_conference_room', 'emotional': 'polished_corporate_detachment -> horrified_bar_license_panic'}, 'Bradford Keene discovers he unknowingly transmitted a sworn witness-tampering confession to Manhattan')}",
        "",
        "Dante jerks upright in his leather chair, snapping furiously across the glass straight at Victor Delgado.",
        "",
        "DANTE",
        f"That slimy Vegas rat doctored the sheet at Kinko's! And you, Delgado, you promised your Miami proxy was untraceable when you hit Roman's coffee shop! Why is a Brickell IP sitting on the same table as my Scottsdale LLC?! {sc('M', 'person_or_agent', 'npc_dante', 100, {'location': 'scottsdale_conference_room', 'emotional': 'cold_self_preserving_betrayal -> cornered_explosive_collapse'}, 'Dante alliance with Delgado fractures live on Manhattan video as witness tampering and NGC-26-4092 close in')}",
        "",
        "Delgado shoves his chair back two feet from Dante, snatching his leather portfolio off the glass with glacial self-preservation.",
        "",
        "DELGADO",
        f"Do not drag Biscayne Apex into your Clark County witness-tampering felony, Morales! I never paid a Vegas clerk five hundred dollars and I never sent a Lexus runner to Tarek Haddad's motel! {sc('M', 'person_or_agent', 'npc_delgado', 75, {'location': 'scottsdale_conference_room', 'emotional': 'rattled_gliding_cruelty -> cold_frantic_self_extraction'}, 'Delgado publicly cuts Dante loose on recorded conference line to escape felony bribery fallout')}",
        "",
        "From the Manhattan wall screen, Arthur Glick flips his own printed copy of page two, letting a thin, lethal smile cross his face as Claire watches silently beside him.",
        "",
        "ARTHUR GLICK (V.O.)",
        f"Fascinating afternoon, Mr. Keene. Your office transmitted a notarized admission of cash witness tampering directly into my inbox yesterday at four-fifteen, Nevada Gaming Enforcement just posted public docket N-G-C-twenty-six-four-zero-nine-two confirming outside bribery, and your client's co-venturer just disavowed him on a recorded bridge. You have thirty-eight minutes before my six p.m. Arizona cutoff to withdraw your defamation notice and Rule Forty-Five subpoena with prejudice, or I file our Arizona anti-SLAPP sanctions motion and forward your page-two transmission to the Clark County District Attorney myself. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 100, {'activation_status': 'active -> firing', 'intensity_level': 'keene_subpoena_and_defamation_claim_shattered_live_under_38_minute_withdrawal_ultimatum'}, 'Arthur Glick turns Keene own transmitted page two and NGC-26-4092 into a 38-minute surrender ultimatum', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
    ])
    b51 = {
        "turn_metadata": {
            "beat_id": 51,
            "scene_title": "Old Town Daylight",
            "location_id": "loc_scottsdale_conference_room",
            "in_world_timestamp": "2026-11-01T17:10:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 5:10 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances +3h40m monotonically from Sunday 2026-11-01T13:30:00Z to 2026-11-01T17:10:00Z inside Old Town Civic Plaza Suite 410.",
            "why_cut_here": "Cuts on the electric multi-rule climax as Dante and Delgado tear each other apart live on video and Arthur Glick gives Bradford Keene 38 minutes to withdraw with prejudice or face Clark County criminal referral.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Arthur Glick want immediate withdrawal of Dante's defamation claim and Rule 45 subpoena without touching Hannah's audio; Keene wants to save his Arizona bar license from a witness-tampering transmission.",
                    "what_if_they_fail": "Dante faces immediate criminal referral to Clark County DA plus Nevada Gaming Enforcement prosecution; Delgado faces reciprocal Scottsdale tortious-interference discovery.",
                    "why_now": "Fifty minutes remain until Manhattan's 6:00 PM Arizona / 8:00 PM Eastern insurer cutoff before Monday's 6:00 AM print lock.",
                },
                "value_charge_flip": "Dante and Delgado offensive: dominating -> shattered live on video as their alliance detonates",
                "active_opposition_and_clock": "38 minutes to Arthur Glick's 6:00 PM Arizona cutoff; Monday 6:00 AM December print lock.",
                "someone_behaves_badly": "Dante screams at Delgado over the unstripped Brickell IP while Delgado shoves his chair back to disavow Dante's witness-tampering felony live on Arthur Glick's recorded bridge.",
            },
            "core_problem": "IS: Dante and Delgado built an entire intimidation campaign on back-door bribes, bought recantations, and hidden relays assuming Roman would stay isolated in the dark. SHOULD: Three independent public-record facts placed cleanly on glass dismantle the entire syndicate in broad daylight.",
            "pressure_and_dilemma": "Hold absolute composure without gloating or breaking Hannah's editorial firewall while Keene scrambles to execute formal withdrawal with prejudice.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's transactional revenge on Dante collides directly with Roman's bare-handed daylight discipline—zero silver ring, zero bluster.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's identity and Valeria's casino stay 100% protected because public docket NGC-26-4092 and page two crush the subpoena cleanly.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah stays strictly behind her press table with zero off-docket glances, proving complete editorial independence in front of Claire and Arthur Glick.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "The Maricopa Discovery Vise snaps backward onto Keene and Dante under a 38-minute surrender ultimatum.",
                },
            ],
            "who_knows_what": {
                "npc_dante": {
                    "knows": ["Tarek embedded a notarized witness-tampering admission on page two", "Nevada Gaming Enforcement posted public inquiry NGC-26-4092 on Apex Hospitality Scottsdale", "Delgado just disavowed him on a recorded Manhattan bridge"],
                    "falsely_believes": ["He might still salvage some face by threatening to sue Tarek personally"],
                    "hides": ["Sheer cold terror over facing Clark County criminal witness-tampering charges alongside Nevada Gaming Enforcement"],
                    "must_not_know": ["That Claire Bennett is about to offer Hannah a Manhattan lead desk"],
                    "nested_tom": ["Dante believes Keene will drop him instantly if he refuses to withdraw with prejudice."],
                },
                "npc_bradford_keene": {
                    "knows": ["He transmitted a client-paid witness recantation to New York counsel without reading page two", "Arthur Glick holds instant sanctions and DA referral leverage"],
                    "falsely_believes": ["Withdrawing with prejudice cleanly insulates his firm from Arizona bar discipline"],
                    "hides": ["Burning humiliation in front of senior Manhattan First Amendment counsel"],
                    "must_not_know": ["How Roman obtained the pink cash-courier receipt directly from Tarek at Sunset Grill"],
                    "nested_tom": ["Keene believes Glick knows Keene was blindsided by Morales's cash courier."],
                },
                "npc_hannah": {
                    "knows": ["All three public-record weapons just shattered Dante's subpoena without touching a syllable of her raw tape", "Claire watched her hold the ethics firewall spotless through every second"],
                    "falsely_believes": ["Monday morning simply closes her probation story and sends her back to San Francisco"],
                    "hides": ["Fierce electric pride watching Roman dismantle two sharks bare-handed in sunset light without a single Vegas routine"],
                    "must_not_know": ["That Claire Bennett is preparing a game-changing New York staff offer in thirty-eight minutes"],
                    "nested_tom": ["Hannah believes Arthur Glick finally respects both of them without reservation."],
                },
            },
            "cause_and_effect": "Beat 50 NGC-26-4092 delivery -> Because Roman drops Tarek's page-two notary bomb, Nevada Gaming Enforcement's public docket, and Ray's Brickell SMTP header cleanly on glass, Dante and Delgado implode live and Arthur Glick forces a 38-minute surrender ultimatum -> Sets up the final pre-print-lock climax and Season 1 Finale launchpad.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_delgado",
                    "obvious_cliche_reaction": "Stand shoulder to shoulder with Dante making cartoonish villain vows.",
                    "original_chosen_reaction": "Shove his chair back two feet instantly and disavow Dante's Clark County witness tampering on Arthur Glick's recorded line strictly to save his own Brickell skin.",
                    "new_light_reframe": "Shows how transactional alliances disintegrate the instant daylight hits the ledger.",
                    "voice_fingerprint_check": "Sharp Miami corporate self-preservation ('Do not drag Biscayne Apex into your Clark County witness-tampering felony', 'never sent a Lexus runner').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Dante and Delgado turn on each other feels strangely quiet—zero adrenaline rush, zero craving for victory applause, only steady relief that Dennis's tape is safe.",
                    "whole_life_pressure": "Fifty minutes until Manhattan's cutoff; December cover drops online at midnight tomorrow with his verbatim March 16 Rio quote.",
                    "sensory_perceptions": {
                        "sight": "Orange desert glare slicing across Keene's chalk-white temples and Hannah's poised silhouette behind the separate press table.",
                        "hearing": "Scrape of Delgado's chair legs across tile and Glick's crisp New York baritone over the wall speakers.",
                        "touch_and_kinesthetics": "Cool polished glass table beneath his empty hands.",
                        "smell": "Air-conditioned office carpet and sharp dry toner.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing on the Mirage terrace Monday noon watching Dante sell Tarek out in ninety seconds—now watching Delgado return the exact favor."],
                    "emotions": {
                        "surface_emotion": "cool_unperformed_steadiness",
                        "hidden_underlying_emotion": "deep_quiet_relief_that_dennis_valeria_and_hannah_came_through_clean",
                    },
                    "needs": ["Watch Keene execute formal withdrawal with prejudice and face whatever Monday's December cover brings"],
                    "intentions": "Awaiting player move for the final 5:48 PM climax twelve minutes before print lock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Every reporter instinct sings seeing a rock-solid paper trail crush a bully without needing a single sensationalized line.",
                    "whole_life_pressure": "Final December cover copy locks at 6:00 AM Eastern tomorrow; return flight to San Francisco booked for Monday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Red steady record light on her table beside Claire Bennett's quiet nod on the Manhattan wall screen.",
                        "hearing": "Dante's panicked shout bouncing off the glass walls.",
                        "touch_and_kinesthetics": "Uncapped felt-tip pen resting still between two fingers.",
                        "smell": "Cool conference room air.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Asking Roman over Noe Valley coffee Friday morning how he fights two sharks in Scottsdale without picking up the silver ring."],
                    "emotions": {
                        "surface_emotion": "composed_journalistic_precision",
                        "hidden_underlying_emotion": "luminous_fierce_pride_in_roman_and_in_how_cleanly_they_won_in_daylight",
                    },
                    "needs": ["Log Keene's formal withdrawal on the record and hear Claire's final lock confirmation"],
                    "intentions": "Keep her eyes strictly on the Manhattan monitor and the recorder until Keene signs.",
                    "internal_monologue": "Not one trick. Not one leak. Not one wink across the table. Look at Claire's face on that monitor—she knows we earned every word of section four.",
                },
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered promoter panic erupts outward at Delgado because admitting Tarek outplayed him is unbearable.",
                    "whole_life_pressure": "Scottsdale club partners calling twice since 4:00 PM asking why Apex Hospitality Scottsdale appeared on Nevada's public gaming portal.",
                    "sensory_perceptions": {
                        "sight": "Glick tapping page two on the Manhattan monitor while Keene's hands shake slightly over the withdrawal form.",
                        "hearing": "Delgado cutting him loose in ice-cold Miami phrasing.",
                        "touch_and_kinesthetics": "Hot collar sticking against his neck.",
                        "smell": "Expensive cologne turning sour in the warm afternoon light.",
                        "taste": "Bitter metallic panic.",
                    },
                    "triggered_memories": ["Laughing on Monday morning thinking Tarek was too dumb and too broke to ever hit back."],
                    "emotions": {
                        "surface_emotion": "furious_blaming_rage",
                        "hidden_underlying_emotion": "cold_nauseous_dread_of_nevada_gaming_enforcement_and_clark_county_da",
                    },
                    "needs": ["Stop Arthur Glick from sending page two to the Clark County District Attorney right now"],
                    "intentions": "Force Keene to cut the fastest exit before criminal charges attach.",
                    "internal_monologue": "Tarek actually went to Kinko's and notarized my cash runner into page two?! And Delgado's already sliding out the door. Sign the damn withdrawal before Glick calls Clark County.",
                },
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Pure corporate survival instinct severs Dante instantly while plotting one parting verbal sting against Roman.",
                    "whole_life_pressure": "Red-eye back to Miami at 9:15 PM; Stripe reserve still locking $42,000 of Biscayne Apex receivables.",
                    "sensory_perceptions": {
                        "sight": "Ray Mendoza's unstripped Brickell SMTP header gleaming starkly on the glass.",
                        "hearing": "Dante snarling his name on a recorded Manhattan conference line.",
                        "touch_and_kinesthetics": "Smooth calfskin portfolio handle gripped tight.",
                        "smell": "Leather and dry Scottsdale air.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Roman refuse his $16,000 extortion deal Tuesday afternoon without blinking."],
                    "emotions": {
                        "surface_emotion": "icy_corporate_disavowal",
                        "hidden_underlying_emotion": "seething_resentment_that_roman_killed_both_his_list_and_his_scottsdale_retaliation",
                    },
                    "needs": ["Exit Suite 410 without getting swept into Dante's criminal witness-tampering mess"],
                    "intentions": "Stay silent until Keene withdraws Dante's claim, then land one bitter truth about Monday's print drop on his way out.",
                    "internal_monologue": "Morales is radioactive. Let Keene clean up his felony mess—and let's see how smug Halek feels tomorrow morning when his own March sixteenth Rio quote hits every inbox from Phoenix to San Jose.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s51},
        "player_handoff": {
            "active_dilemma": "Dante and Delgado just imploded live on Arthur Glick's recorded conference line under a 38-minute withdrawal ultimatum—with Dennis's anonymity, Valeria's casino, and Hannah's ethics firewall holding 100% spotless.",
            "prompt": "Advance thirty-eight minutes to Sunday 5:48 PM, twelve minutes before Manhattan's cutoff, as Bradford Keene executes formal withdrawal with prejudice, Delgado delivers one last bitter sting on his way out the glass door, and Claire Bennett drops an unexpected career offer on the Manhattan screen right on the brink of Monday's December cover drop. How do you meet the threshold of the Season 1 Finale?",
        },
    }
    beats.append((p51, b51))

    # =========================================================================
    # BEAT 52: Climax & Season 1 Finale Launchpad — Twelve Minutes to Print Lock
    # (Resolves trg_scottsdale_subpoena_shield; launches Chunk 6 Season 1 Finale!)
    # =========================================================================
    p52 = (
        "Thirty-eight minutes later at Sunday 5:48 PM, twelve minutes before Manhattan's six p.m. Arizona cutoff, Bradford Keene finishes countersigning the formal withdrawal with prejudice of both the defamation claim and the Maricopa Rule 45 subpoena while Dante Morales storms silently out the glass doorway into the fading desert sunset. "
        "Victor Delgado pauses half a beat by the door frame, clearly winding up one final parting shot, while Claire Bennett stays on the Manhattan screen beside Arthur Glick waiting for the signed PDF scan to hit her inbox. "
        "I do not gloat at Delgado or step across the press-table line toward Hannah yet. I pick up my stamped Clark County folder calmly and address both the departing broker and Manhattan cleanly: "
        "\"Signed withdrawal is on the wire, Mr. Glick. Dennis stays sealed inside your escrow vault forever, Valeria's casino never touches print, and every word of section four locks clean for six a.m. tomorrow. "
        "Keep my verbatim March sixteenth Rio quote right where it sits in section three, Claire, I am not asking for an inch of mercy when December hits the web at midnight. "
        "Now go ahead, Delgado: say whatever parting line you saved for the doorway, then catch your flight back to Miami.\""
    )
    s52 = "\n".join([
        "INT. OLD TOWN SCOTTSDALE CONFERENCE ROOM - TWILIGHT",
        "",
        "Deep desert twilight turns the glass conference walls violet. BRADFORD KEENE snaps his briefcase shut over the signed withdrawal with prejudice and follows DANTE MORALES swiftly down the outer corridor, where Dante stares rigid at an urgent Nevada Gaming Enforcement email lighting his phone. VICTOR DELGADO pauses one beat at the glass doorway. On the Manhattan screen, ARTHUR GLICK gives a crisp nod beside CLAIRE BENNETT as HANNAH clicks her table recorder off.",
        "",
        "ROMAN",
        f"Signed withdrawal is on the wire, Mr. Glick. Dennis stays sealed inside your escrow vault forever, Valeria's casino never touches print, and every word of section four locks clean for six a.m. tomorrow. Keep my verbatim March sixteenth Rio quote right where it sits in section three, Claire, I am not asking for an inch of mercy when December hits the web at midnight. Now go ahead, Delgado: say whatever parting line you saved for the doorway, then catch your flight back to Miami. {sc('W', 'object', 'obj_dante_defamation_claim', 100, {'spatial_location': 'maricopa_court_and_manhattan_legal_archive', 'functional_or_digital_state': 'withdrawn_with_prejudice_alongside_rule_45_subpoena'}, 'Bradford Keene executes formal withdrawal with prejudice ending Dante defamation claim and Rule 45 subpoena permanently')}",
        "",
        "Delgado lifts one cool hand onto the chrome door push-bar, letting a thin, poisonous smile linger across the twilight room.",
        "",
        "DELGADO",
        f"Enjoy your victory lap, Halek. At midnight Pacific Monthly drops 'The Loneliness Invoice' online to two million readers. Let's see how saintly those nine Phoenix coffee-shop men and every woman you ever meet feel tomorrow morning once they read your own sixteen-second Rio voice memo in bold pull-quote type. Good luck living inside daylight. {sc('N', 'rule_or_effect', 'trg_scottsdale_subpoena_shield', 100, {'activation_status': 'active -> expired', 'intensity_level': 'subpoena_and_defamation_withdrawn_with_prejudice_dennis_and_valeria_permanently_shielded'}, 'The Maricopa Discovery Vise expires completely as Keene withdraws all Scottsdale claims with prejudice', trigger_id='trg_scottsdale_subpoena_shield', targets=['npc_hannah', 'npc_claire', 'npc_dante', 'npc_dennis'])}",
        "",
        "The glass door clicks shut behind Delgado. Arthur Glick taps his pen once on the Manhattan desk, satisfied, and steps off camera, leaving Claire Bennett alone on the bright screen.",
        "",
        "CLAIRE (V.O.)",
        f"Withdrawal verified, all four sections of 'The Loneliness Invoice' are locked for Monday six a.m. print and midnight digital release. Dennis remains permanently protected under first-name escrow, and your March sixteenth quote runs verbatim in section three, Roman. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'december_issue_locked_with_dennis_and_valeria_100_percent_protected'}, 'Claire confirms December print lock preserves The First-Name Glass Wall completely', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Claire shifts her gaze squarely onto Hannah behind the press table, icy reserve cracking into rare, unmistakable institutional respect.",
        "",
        "CLAIRE (V.O.)",
        f"And Ms. Cole. You disclosed honestly Monday, accepted six-month probation without bargaining, locked your audio with local counsel, and walked through an Arizona subpoena without giving a single inch of privilege away. Because of that, I am lifting your probation effective Monday morning and offering you a permanent lead investigative desk in Manhattan starting January second. Take tonight to think, Hannah. Call me before noon tomorrow. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'location': 'scottsdale_conference_room', 'emotional': 'composed_journalistic_precision -> stunned_electric_crossroads', 'knowledge_gained': 'claire_lifted_probation_and_offered_permanent_manhattan_lead_investigative_desk_starting_january_2'}, 'Claire lifts Hannah probation and offers a permanent Manhattan lead staff desk starting January 2')}",
        "",
        "The Manhattan screen blinks dark. Silence settles across the violet-lit conference room. Across ten feet of polished glass, Hannah looks slowly from the dark monitor straight into Roman's eyes, Phoenix's nine folding chairs on his side, Manhattan's lead desk on hers, and midnight's December cover drop six hours away.",
        "",
        "HANNAH",
        f"Well, Halek. We beat two sharks in Scottsdale without touching the silver ring, midnight hits in six hours, and Claire just put New York City on the table. Walk outside with me and tell me what daylight actually looks like tomorrow morning. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'probation_lifted_december_cover_drops_at_midnight_manhattan_vs_phoenix_crossroads_live'}, 'Print lock completes and probation lifts launching the Season 1 Finale publication-day and life-crossroads reckoning', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
    ])
    b52 = {
        "turn_metadata": {
            "beat_id": 52,
            "scene_title": "Twelve Minutes to Print Lock",
            "location_id": "loc_scottsdale_conference_room",
            "in_world_timestamp": "2026-11-01T17:48:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 5:48 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "38 minutes",
            "calendar_check": "Advances +38m monotonically from Sunday 2026-11-01T17:10:00Z to 2026-11-01T17:48:00Z inside Old Town Civic Plaza Suite 410.",
            "why_cut_here": "Cuts at the electrifying brink of the Season 1 Finale (Chunk 6): Dante's claim and subpoena are withdrawn with prejudice, 'The Loneliness Invoice' locks for midnight digital drop with Roman's Rio quote verbatim, and Claire offers Hannah a permanent Manhattan lead desk opposite Roman's nine-chair Phoenix rebuild.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want formal withdrawal with prejudice locking Section Four and Dennis's escrow; Delgado wants to poison Roman's anticipation of midnight publication; Claire wants Hannah's answer on a Manhattan lead desk by Monday noon.",
                    "what_if_they_fail": "Even after beating Dante and Delgado legally, midnight publication of Roman's Rio quote and a coast-to-coast career divergence threaten everything they just built.",
                    "why_now": "Twelve minutes remain to Manhattan's 6:00 PM cutoff, six hours remain until midnight digital publication, and Claire wants Hannah's Manhattan answer by Monday noon.",
                },
                "value_charge_flip": "legal victory over Scottsdale sharks: achieved -> immediately reframed into the real Season 1 Finale crucible of public reckoning and Manhattan vs. Phoenix",
                "active_opposition_and_clock": "6h 12m until midnight digital publication of 'The Loneliness Invoice'; 12h 12m until 6:00 AM print lock; 18h 12m until Claire's Monday noon deadline for Hannah's Manhattan lead desk.",
                "someone_behaves_badly": "Victor Delgado pauses in the doorway to twist the knife about two million readers reading Roman's March 16 Rio voice memo in bold pull-quote type at midnight.",
            },
            "core_problem": "IS: Beating legal and commercial predators in daylight worked completely—yet real life refuses neat fairytale endings: midnight's publication still brings public judgment over Rio, and Hannah just earned New York while Roman just planted roots in Phoenix. SHOULD: Two free, honest adults must face publication day and their real futures without shrinking each other's lives.",
            "pressure_and_dilemma": "Step out into the Scottsdale evening with Hannah facing two real, unscripted reckonings at dawn: surviving two million readers seeing Roman's worst 2024 quote, and honoring Hannah's earned Manhattan opportunity without ever trying to hold her back or play a game.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Midnight publication of 'The Loneliness Invoice' puts Roman's real transformation before two million readers and his old coaching world in Chunk 6.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Claire confirms Dennis's first-name escrow and Valeria's casino invisibility are permanently locked into the published issue.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Holding the Dual-Byline Firewall spotless earns Hannah immediate probation lift and a permanent Manhattan lead desk starting January 2.",
                },
                {
                    "trigger_id": "trg_scottsdale_subpoena_shield",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah", "npc_claire", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Expires completely as Bradford Keene signs formal withdrawal with prejudice of both the defamation claim and Maricopa Rule 45 subpoena.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Dante withdrew his claim and subpoena with prejudice", "All four sections lock for midnight digital release with Dennis completely safe", "Claire lifted her probation and offered a permanent Manhattan lead investigative desk starting January 2, answer due Monday noon"],
                    "falsely_believes": ["Roman might reflexively push her to take Manhattan cleanly even if part of him aches at losing her proximity"],
                    "hides": ["Exhilarated career joy colliding straight into fierce reluctance to build three thousand miles of distance right after finding real closeness"],
                    "must_not_know": ["How Dennis, Maya, and Roman's nine Phoenix attendees will actually react when midnight's cover drops online"],
                    "nested_tom": ["Hannah believes Roman knows neither of them would ever ask the other to shrink their real craft."],
                },
                "npc_claire": {
                    "knows": ["Withdrawal with prejudice is verified, December issue is locked, and she offered Hannah a permanent Manhattan lead desk"],
                    "falsely_believes": ["Hannah will accept Manhattan easily by Monday noon"],
                    "hides": ["Genuine editorial pride at publishing the sharpest investigation Pacific Monthly has run in five years"],
                    "must_not_know": ["How deeply rooted Hannah's connection to Roman has grown outside Vegas"],
                    "nested_tom": ["Claire believes Roman will face midnight's digital reaction without hiding."],
                },
                "npc_dante": {
                    "knows": ["His defamation suit and subpoena are dead with prejudice", "Nevada Gaming Enforcement just emailed Apex Hospitality Scottsdale a formal Monday morning production order"],
                    "falsely_believes": ["He can still hire another Scottsdale attorney to contain Nevada Gaming Enforcement"],
                    "hides": ["Mounting panic walking alone across the twilight parking garage"],
                    "must_not_know": ["What Claire offered Hannah inside Suite 410 after he left"],
                    "nested_tom": ["Dante believes Delgado will cut every tie with him permanently by morning."],
                },
            },
            "cause_and_effect": "Beat 51 Old Town climax -> Because Keene executes formal withdrawal with prejudice, Dennis and Valeria stay permanently shielded and December's cover locks cleanly—yet Delgado's midnight-publication sting and Claire's Manhattan lead-desk offer ignite the ultimate personal and public crossroads -> Drives straight onto the brink of the Season 1 Finale (Chunk 6).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Deliver a sentimental speech congratulating Hannah and Roman on their romance.",
                    "original_chosen_reaction": "Confirm the legal lock clinically, praise strictly Hannah's spotless ethics discipline under subpoena pressure, and drop a career-altering January 2 Manhattan lead-desk offer with a Monday noon deadline.",
                    "new_light_reframe": "Elevates the Season 1 Finale from simple villain-defeat into a rich, deeply adult dilemma of craft, public accountability, and authentic love.",
                    "voice_fingerprint_check": "Pure Claire Bennett iron ('Withdrawal verified', 'without giving a single inch of privilege away', 'Call me before noon tomorrow').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Claire offer Hannah a permanent Manhattan lead desk brings an immediate rush of honest pride alongside a sharp, quiet ache at the three thousand miles between New York and Phoenix.",
                    "whole_life_pressure": "Midnight digital release of 'The Loneliness Invoice' in six hours; nine Phoenix attendees and Dennis reading his verbatim March 16 Rio quote by breakfast.",
                    "sensory_perceptions": {
                        "sight": "Violet Arizona twilight gleaming across ten feet of polished glass; Hannah standing poised beside her switched-off recorder.",
                        "hearing": "Soft hum of the blank wall monitor and muffled footsteps receding down the outer hall.",
                        "touch_and_kinesthetics": "Worn edges of his Clark County court folder resting steady in his left hand.",
                        "smell": "Cool office air and faint desert evening filtering from the open stairwell.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Nine nights ago leaning over the blackjack terrace rail thinking winning meant steering a stranger across a walnut bar."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_pride",
                        "hidden_underlying_emotion": "tender_unperformed_ache_facing_both_midnight_publication_and_hannah_manhattan_choice",
                    },
                    "needs": ["Step outside into the Scottsdale twilight with Hannah and face publication night and Monday's crossroads with total honesty"],
                    "intentions": "Awaiting player move for Chunk 6 (Season 1 Finale: Midnight Publication, Public Reckoning & Manhattan/Phoenix Crossroads).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Thrilling vindication of her entire journalistic career collides head-on with realizing how completely real her connection to Roman has become.",
                    "whole_life_pressure": "Monday noon deadline to answer Claire Bennett on moving from San Francisco to Manhattan by January 2; midnight digital launch of 'The Loneliness Invoice'.",
                    "sensory_perceptions": {
                        "sight": "Roman standing calm across ten feet of glass in his plain charcoal suit with no tie and no silver ring.",
                        "hearing": "Quiet click of her table recorder switching off.",
                        "touch_and_kinesthetics": "Warm leather strap of her notebook tucked under one arm.",
                        "smell": "Cool conference room air and faint evening desert jasmine outside the plaza.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": ["Sitting in the Peppermint Diner telling Roman she wanted to see whether the man selling the armor actually lived inside it—and watching him dismantle every piece of that armor in nine days."],
                    "emotions": {
                        "surface_emotion": "bright_clear_eyed_steadiness",
                        "hidden_underlying_emotion": "fierce_exhilaration_tangled_with_real_vulnerability_over_manhattan_and_phoenix",
                    },
                    "needs": ["Walk out into the desert evening with Roman and talk honestly about midnight publication and what January second means for both of them"],
                    "intentions": "Step outside Old Town Civic Plaza beside Roman as equals before midnight drops.",
                    "internal_monologue": "Permanent lead investigative desk in Manhattan. Ten days ago I would have popped champagne before Claire finished the sentence. Now I want to hear what daylight looks like to Roman Halek before I make a single phone call.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s52},
        "player_handoff": {
            "active_dilemma": "Bradford Keene just withdrew Dante's defamation claim and Rule 45 subpoena with prejudice, locking all four sections of 'The Loneliness Invoice' for midnight digital release with Dennis and Valeria 100% protected—yet Delgado warned that two million readers will read your verbatim March 16 Rio quote by dawn, and Claire just lifted Hannah's probation to offer her a permanent Manhattan lead desk starting January 2.",
            "prompt": "Step out into the Old Town Scottsdale twilight beside Hannah six hours before midnight publication to launch the Season 1 Finale (Chunk 6): how do you face both public judgment over Rio and Hannah's Manhattan career crossroads without ever trying to hold her back?",
        },
    }
    beats.append((p52, b52))

    return beats


CHUNK_05_ARC_SUMMARY = {
    "chunk_index": 5,
    "beat_range": "41-52",
    "timespan": "2026-10-30T07:35:00Z -> 2026-11-01T17:48:00Z",
    "summary": (
        "Friday morning, Bradford Keene served an expedited Maricopa Rule 45 subpoena targeting Hannah's raw audio to unmask Dennis and Valeria before Pacific Monthly's Sunday insurer cutoff. "
        "Flying coach to Phoenix on his last $2,940 while respecting strict editorial separation, Roman warned Dennis, who flagged Delgado's raw SMTP headers, and secured public Nevada Gaming Enforcement docket NGC-26-4092 from Valeria. "
        "Saturday in Scottsdale, Roman showed his verbatim March 16 Rio quote to Ray Mendoza and twelve attendees, absorbing $900 in refunds so nine stayed freely, unfreezing the room and capturing Delgado's Brickell relay tag. "
        "After Keene ambushed Roman with Tarek's paid recantation, Tarek handed over a notarized page-two witness-tampering trap Sunday, forcing withdrawal with prejudice as Claire locked December print and offered Hannah a Manhattan lead desk."
    ),
}


def main() -> None:
    # Load reproducibly from Chunk 4 checkpoint (beat_count == 40).
    # If world_state.json is missing or beat_count != 40, rebuild Chunk 4 cleanly first.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 40:
            import build_chunk_04

            build_chunk_04.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_04

        build_chunk_04.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 40, f"Expected Chunk 4 checkpoint beat_count == 40, got {engine.beat_count}"

    beats = build_chunk_05_beats()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 5, got {len(beats)}"

    chunk5_visible_words = 0
    chunk5_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=41):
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
        chunk5_visible_words += rec["visible_words"]
        chunk5_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            **v.metrics,
        })

    assert engine.beat_count == 52, f"Expected 52 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 52, f"Expected 52 beat_log entries, got {len(engine.beat_log)}"

    # Append factual ~120-word Chunk 5 chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_05_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=6,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_06_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active", "suppressed")
    ]
    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "chunk_05_beats": len(beats),
        "chunk_05_visible_words": chunk5_visible_words,
        "chunk_05_words_with_notes": chunk5_words_with_notes,
        "total_visible_words_all_52": total_visible_words,
        "total_words_with_notes_all_52": total_words_with_notes,
        "approx_visible_tokens_all_52": sp_info["approx_visible_tokens"],
        "arc_summary_word_count": len(CHUNK_05_ARC_SUMMARY["summary"].split()),
        "active_or_suppressed_triggers_count": len(active_triggers),
        "all_triggers": {tid: tr.status for tid, tr in engine.triggers.items()},
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "qa_items": qa_info["total_qa_items"],
        "per_beat_metrics": per_beat_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_05.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": str(sp_info["out_path"]),
            "benchmark_qa": str(qa_info["out_path"]),
            "chunk_06_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 05 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

