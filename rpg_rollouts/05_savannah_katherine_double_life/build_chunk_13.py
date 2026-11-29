#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 13 - Season 3 Act III (Beats 161-176) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 3 Act III: The Forty-Seven-Hour Auction & The Geneva Censure Grab.
Resumes deterministically from the verified Chunk 12 Season 3 Act II checkpoint
(beat_count == 160) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_12.py if beat_count != 160 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 161-176) with monotonic ISO timestamps across New Orleans, Savannah,
and Lake Geneva, validates every beat with 0 errors and 0 warnings, plants 2 new intricate
conditional triggers while colliding active Season 3 triggers live (with zero innocent
Savannah or New Orleans mortals compelled), saves cumulative world_state.json and
beats.jsonl (176 beats), and exports FULL_SCREENPLAY.fountain (zero em-dashes),
benchmark_qa.jsonl (appending rich Beat 1->176 cross-season multi-hop & trigger QA items),
and chunk_14_handoff.md (clean Season 3 Finale handoff brief for Beats 177-192).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent
STORYTREE_ROOT = OUT_DIR.parents[1]

if str(STORYTREE_ROOT) not in sys.path:
    sys.path.insert(0, str(STORYTREE_ROOT))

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
    """Emit a guaranteed-valid inline state_change JSON string for screenplay_beat.script."""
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


def _build_beats_161_to_164() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 161-164: Post-writ legal audit inside Camille's 1842 studio exposing
    Article 2652 litigious redemption and Celeste's 1919 Paris bank tie-breaker; Savannah's
    uncompelled circle mobilizing $245,000 while Lukas Steiner flags Quarter Syndicate Wharf
    Syndic Etienne Vasseur ($68,400 June purchase); Helena and Camille enforcing an open-cards
    honesty oath around Beat 1's sapphire brooch and Gabriel's customs bar; and an earned
    consensual adult night fading cleanly into Monday morning's Geneva censure alert."""

    # =========================================================================
    # BEAT 161: Camille's 1842 Studio - The Forty-Seven-Hour Ledger
    # =========================================================================
    move_161 = (
        "Advancing twenty-five minutes to Sunday afternoon at 1:30 PM CST (2:30 PM EST / 8:30 PM "
        "CET) inside Dr. Camille Bouchard-Dupre's consecrated 1842 Garden District ironwork "
        "studio while rain drums on the clerestory glass, I lay Sebastian Rochefort's 47-hour "
        "Tuesday $420,000 municipal auction writ flat beside the authentic 1919 Bayou St. John "
        "Wharf Mortgage under Camille's raking lamp. Dialing censured Celeste de Montclair live "
        "over our encrypted Geneva wire without touching a single mortal mind, I ask uncompelled "
        "Maître Simone Broussard straight whether Louisiana Civil Code gives us a lawful weapon "
        "against June's Antwerp tax-lien purchase before noon Tuesday, and press Celeste squarely "
        "on how her dormant 1919 Paris Merchant Bank ended up inside Clause Seven."
    )

    beat_161_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - DAY (SUNDAY, DEC 20, 2026 - 1:30 PM CST / 8:30 PM CET)\n\n"
        "Rain stripes the high glass panes above Camille's oak drafting table. Uncompelled Maître "
        "Simone Broussard sets her brass-rimmed spectacles square over Scheldt-Gulf Receivership's "
        "June 2026 tax certificate as Celeste's clipped alpine cadence snaps through the speaker. "
        + sc(
            "M",
            "person_or_agent",
            "npc_simone_broussard",
            25,
            {
                "emotional": "fierce_creole_indignation -> laser_sharp_civil_code_focus",
                "knowledge_gained": "antwerp_june_2026_notice_is_facially_valid_requiring_article_2652_litigious_redemption_proof",
            },
            "Uncompelled Maître Simone Broussard audited Antwerp's June 2026 tax-lien writ under Louisiana Civil Code Article 2652",
        )
        + "\n\nBROUSSARD\n"
        "Do not ask me for a Monday morning dismissal miracle, ladies, because Scheldt-Gulf "
        "posted proper parish publication back in June. No Orleans Parish judge can throw out "
        "Tuesday noon's sheriff's sale on sloppy service. However, read Louisiana Civil Code "
        "Article 2652 right beside that Antwerp stamp: retrait litigieux! If an outside buyer "
        "purchases a contested claim specifically to force a litigant off a pending probate "
        "docket, the debtor can extinguish the entire lien by paying the exact price the buyer "
        "actually paid in June, plus legal interest! Prove Antwerp paid pennies in June instead "
        "of four hundred twenty thousand, and their penalty rider collapses on the courthouse steps!\n\n"
        "CELESTE (V.O.)\n"
        "Practical suggestion before Louisiana chases tax receipts in the rain, Katarina: let "
        "Antwerp auction the old ironwork shed Tuesday, let Camille step aside cleanly, and "
        "we re-acquire the building in January once Vienna settles.\n\n"
        "Camille sets her bronze counter-seal down hard enough to dent soft pine, leaning "
        "straight over the encrypted microphone with fierce Creole heat. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "emotional": "fierce_unbreakable_bouchard_solidarity -> blazing_protective_craft_pride",
                "social_relational": "refusing_celeste_aristocratic_detachment_and_claiming_equal_voice_at_the_table",
            },
            "Dr. Camille Bouchard-Dupre rebuked Celeste's suggestion to abandon her consecrated 1842 Garden District workshop",
        )
        + "\n\nCAMILLE\n"
        "Excuse me, Madame de Montclair? My great-grandmother forged these iron hinges in "
        "eighteen forty-two, my father kept our parish records dry through four hurricanes "
        "inside these walls, and losing this deed Tuesday hands Clause Seven straight to Alois "
        "Gruber on Wednesday! This studio is not a Paris townhouse you trade like spare gloves!\n\n"
        "CELESTE (V.O.)\n"
        "Touché, Doctor Bouchard-Dupre; Clarisse's temper certainly survived in Louisiana. Very "
        "well, Katarina, since you asked straight about Clause Seven: in October 1919 Adeline's "
        "father begged me for a neutral Paris banking fail-safe in case Henri Delacroix ever "
        "cornered the Garden District line. I signed the dormant charter and forgot it for a "
        "century. I never imagined Alois Gruber would use my Beat One-Twenty Vienna censure "
        "to claim my own private bank on Wednesday!\n\n"
        "HELENA\n"
        "So we have two hard jobs before Wednesday noon. First, raise real daylight cash in "
        "Savannah and New Orleans AND expose what Antwerp actually paid in June under Article "
        "2652. Second, find out why Gruber thinks a two-year enforcement censure lets him steal "
        "a private 1919 Paris bank.\n\n"
        "GABRIEL\n"
        "Call Beatrice Moreau onto the Savannah wire right now, Katarina. Let us find out how "
        "much clean daylight cash our circle can put on this table before sunrise, and who in "
        "New Orleans brokered June's sale."
    )

    beat_161 = {
        "turn_metadata": {
            "beat_id": 161,
            "scene_title": "The Forty-Seven-Hour Ledger",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-20T19:30:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 - 1:30 PM CST / 2:30 PM EST / 8:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 160 (2026-12-20T19:05:00Z -> 2026-12-20T19:30:00Z, Sun Dec 20 1:30 PM CST). 46h 30m remain to Tue Dec 22 noon $420k auction; 71h 30m to Wed Dec 23 Geneva censure grab; 5d 22h 30m to Sat Dec 26 noon.",
            "why_cut_here": "Immediately eliminates any cheap legal dismissal of Tuesday's auction, establishes the real Louisiana Civil Code Article 2652 (retrait litigieux) counter-path, sparks sharp friction between Camille's living craft and Celeste's aristocratic detachment, and uncovers why Celeste's 1919 Paris bank sits inside Clause 7.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Camille want a lawful civil-code wedge from Maître Broussard and straight 1919 facts from Celeste before 46.5 hours expire.",
                    "what_if_they_fail": "Camille loses her consecrated 1842 studio Tuesday noon, triggering Clause 7 and handing Gruber Celeste's 1919 Paris tie-breaker Wednesday.",
                    "why_now": "Antwerp's June 2026 publication is facially valid, leaving zero Monday court stay and only 46.5 hours to prove the real June price and fund redemption.",
                },
                "value_charge_flip": "tactical_clarity: cornered_shock -> narrowed_lawful_counterpath",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (46h 30m to Tue Dec 22 noon $420k auction); trg_s3_atlantic_eighth_seat_governance_audit (71h 30m to Wed Dec 23 Geneva censure grab); trg_s3_gulf_atlantic_escrow_parity_clock (5d 22h 30m to Sat Dec 26 noon).",
                "someone_behaves_badly": "Celeste dismissively suggests letting Camille's 1842 ironwork workshop go to sheriff's auction as a disposable property, provoking Camille's fierce Creole rebuke across the Geneva wire.",
            },
            "core_problem": "IS: Antwerp spent six months preparing a facially lawful $420,000 foreclosure tied directly to Celeste's censured 1919 Paris bank; SHOULD: Clean daylight craft, uncompelled Louisiana civil law, and solidarity across both rivers must defeat a centuries-old cartel without compelling a single mortal clerk.",
            "pressure_and_dilemma": "Abandoning the studio hands Gruber Clause 7 on Wednesday; fighting it legally requires BOTH unencumbered daylight funds AND hard proof of Scheldt-Gulf's concealed June 2026 purchase price inside 46.5 hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "46h 30m remain to Tuesday noon's $420,000 sheriff's auction on Camille's studio; Broussard identifies Article 2652 retrait litigieux as the sole lawful statutory cut.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Celeste admits she co-drafted Clause 7's 1919 Paris bank fail-safe with Adeline's father; Gruber now weaponizes her Beat 120 two-year censure against it for Wed Dec 23.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Exception 1 remains unbroken after Rochefort's sidewalk service; Exception 2 strictly prohibits compelling Broussard, Camille, or any parish auction clerk.",
                },
            ],
            "who_knows_what": {
                "npc_simone_broussard": {
                    "knows": [
                        "Scheldt-Gulf's June 2026 tax-lien notice is facially valid under Orleans Parish rules",
                        "Louisiana Civil Code Article 2652 (retrait litigieux) lets Camille redeem at the actual June purchase price if they prove collusive litigious transfer before Tuesday noon",
                    ],
                    "falsely_believes": ["The Parisian banker on the speaker is simply an eccentric European aristocratic co-trustee"],
                    "hides": ["Quiet professional admiration for Camille standing her ground against billionaire European receivers"],
                    "must_not_know": ["Anything supernatural about vampires, mind compulsion, or Geneva's immortal council"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Celeste de Montclair co-drafted Clause 7's 1919 Paris bank fail-safe with Adeline's father",
                        "Article 2652 requires proving what Scheldt-Gulf actually paid in June 2026",
                    ],
                    "falsely_believes": ["Celeste still views New Orleans mortals as expendable chess pieces"],
                    "hides": ["Cold knot of fear that even Article 2652 might fail if they cannot locate the June sale receipt in 46 hours"],
                    "must_not_know": ["That Etienne Vasseur personally brokered the $68,400 June purchase for Delacroix and Rochefort"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her forgotten 1919 Paris Merchant Bank charter is Clause 7's exact alternate Gulf tie-breaker",
                        "Camille Bouchard-Dupre refuses to trade her consecrated 1842 studio",
                    ],
                    "falsely_believes": ["Her Beat 120 censure might still be outmaneuvered purely by delaying Wednesday's quorum"],
                    "hides": ["Stung aristocratic guilt that her own 1919 signature handed Alois Gruber his Season 3 lever"],
                    "must_not_know": ["That Gruber is already courting two Zurich swing seats before Henrik Lindholm arrives in Geneva"],
                },
            },
            "cause_and_effect": "Delacroix and Rochefort served a lawful 47-hour $420,000 auction writ tied to Clause 7 -> Because Broussard audits the writ under Louisiana Civil Code and Celeste explains her 1919 Paris tie-breaker -> The group commits to saving Camille's 1842 studio via Article 2652 litigious redemption and turns to Savannah to mobilize daylight cash and trace June's broker.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Panic tearfully about losing her studio and beg Katarina to work magic on the sheriff.",
                    "original_chosen_reaction": "Snap sharply back at 420-year-old Celeste for treating an 1842 forged family sanctuary like disposable real estate and insist on holding the line in daylight.",
                    "new_light_reframe": "Anchors the season's core tension between living craft/belonging and centuries-old aristocratic detachment.",
                    "voice_fingerprint_check": "Crisp Tulane architectural ironwork conservator grounded in concrete dates, hinges, and hurricanes.",
                },
                {
                    "character_id": "npc_simone_broussard",
                    "obvious_cliche_reaction": "Find a magical loophole to cancel Tuesday's auction immediately.",
                    "original_chosen_reaction": "Refuse false hope on service defects, then pinpoint Louisiana Civil Code Article 2652 (retrait litigieux) with its heavy evidentiary burden.",
                    "new_light_reframe": "Keeps legal stakes high and concrete, forcing genuine investigation and sacrifice.",
                    "voice_fingerprint_check": "No-nonsense Orleans Parish civil-law notary citing statutory articles without sentimentality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old predator math whispers how fast one whisper to a parish clerk would erase Tuesday's auction, yet watching Camille defend her great-grandmother's iron hinges hardens her resolve to win clean.",
                    "whole_life_pressure": "Must bridge Savannah, New Orleans, and Lake Geneva inside 46.5 hours without breaching Exception 2 or letting Gabriel's Austrian bar lock forever.",
                    "sensory_perceptions": {
                        "sight": "Adeline's bronze counter-seal resting beside Helena's sapphire brooch on scarred oak.",
                        "hearing": "Steady December rain hammering clerestory panes and Celeste's dry Parisian tone on speaker.",
                        "touch_and_kinesthetics": "Warm brass lamp glare across her Beat 59 scarred left palm; Beat 119 left-rib scar steady beneath dark wool.",
                        "smell": "Crushed lemon vervain, forge oil, and damp Louisiana mortar.",
                        "taste": "Bitter chicory.",
                    },
                    "triggered_memories": ["Standing over Helena's Beat 61 ledger promising zero innocent mortals would pay for old blood debts again."],
                    "emotions": {
                        "surface_emotion": "razor_focused_command",
                        "hidden_underlying_emotion": "quiet_respect_for_camilles_unbending_craft_pride",
                    },
                    "needs": ["Mobilize clean Savannah daylight capital", "Uncover who brokered Scheldt-Gulf's June 2026 purchase"],
                    "intentions": "Await player move opening the live Savannah funding and archival check-in with Beatrice Moreau.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain vinaigrette keeps her mind razor-clear; four generations of Creole preservation pride bristle instantly at European aristocrats calling her workshop a shed.",
                    "whole_life_pressure": "Three Tulane preservation restoration deadlines sit stacked behind her forge bench while Antwerp tries to auction her roof.",
                    "sensory_perceptions": {
                        "sight": "Red sheriff's auction ink glaring beside her father's 1998 notes.",
                        "hearing": "Celeste's clipped alpine drawl cracking out of the brass speaker.",
                        "touch_and_kinesthetics": "Cool heavy bronze of Adeline's counter-seal against her thumb.",
                        "smell": "Beeswax, iron filings, and hot vervain tea.",
                        "taste": "Sharp herbal warmth.",
                    },
                    "triggered_memories": ["Helping her father sandbag these exact 1842 doors during hurricane season when she was twelve."],
                    "emotions": {
                        "surface_emotion": "blazing_protective_craft_pride",
                        "hidden_underlying_emotion": "fierce_resolve_hiding_genuine_financial_dread",
                    },
                    "needs": ["Prove June's real sale price under Article 2652", "Keep her 1842 deed intact without surrendering to Antwerp"],
                    "intentions": "Stand shoulder to shoulder beside Helena and Broussard while calling Savannah's circle onto the wire.",
                    "internal_monologue": "Four hundred years in Europe and she still thinks a workshop is a line item. Nobody auctions my great-grandmother's iron while I can still swing a hammer.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Katarina listen cleanly to Camille's anger instead of managing her reinforces every inch of their unmasked partnership.",
                    "whole_life_pressure": "His Beat 23 Austrian customs bar locks permanently if Dec 26 fails.",
                    "sensory_perceptions": {
                        "sight": "Rain streaming past the wrought-iron garden gate outside.",
                        "hearing": "Broussard tapping her tortoiseshell glasses cleanly against the Civil Code brief.",
                        "touch_and_kinesthetics": "Cool silver pocket watch case inside his wool coat.",
                        "smell": "Wet brick and lemon vervain.",
                        "taste": "Clean humid air.",
                    },
                    "triggered_memories": ["Watching Beatrice and thirty Savannah merchants block Vienna's Whitaker Archive lien in Beat 109."],
                    "emotions": {
                        "surface_emotion": "steady_tactical_resolve",
                        "hidden_underlying_emotion": "quiet_pride_watching_camille_push_celeste_back",
                    },
                    "needs": ["Connect Savannah's uncompelled circle into the Tuesday funding and archival hunt immediately"],
                    "intentions": "Open Beatrice Moreau's Savannah line to mobilize real daylight money and Lukas Steiner's archival check.",
                    "internal_monologue": "Article 2652 gives us a real chisel, not a fairy tale. Now let us see what Bay Street, Arthur Pendelton, and Lukas Steiner can pull out of Savannah before sundown.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Beat 120's censure weighs cold beneath her collarbone scar as Gruber weaponizes her own 1919 Paris banking signature.",
                    "whole_life_pressure": "Must rally moderate Geneva peers before Wednesday Dec 23's emergency sitting.",
                    "sensory_perceptions": {
                        "sight": "Winter mist curling across dark Lake Geneva outside her study window.",
                        "hearing": "Camille's fierce Creole rebuke echoing crisp across her diplomatic receiver.",
                        "touch_and_kinesthetics": "Old calfskin copy of her 1919 Paris bank charter under gloved fingers.",
                        "smell": "Pine smoke and cold Swiss air.",
                        "taste": "Dry burgundy.",
                    },
                    "triggered_memories": ["Unclipping her silver unilateral envoy cord in Beat 120 knowing Gruber would eventually test the ink."],
                    "emotions": {
                        "surface_emotion": "dry_unsentimental_poise",
                        "hidden_underlying_emotion": "sharp_stung_respect_for_camille_and_cold_alarm_over_wednesday",
                    },
                    "needs": ["Locate a statutory counter-weapon inside her own Beat 120 censure text before Wednesday"],
                    "intentions": "Pull her original midnight Beat 120 censure draft and alert Senior Assessor Henrik Lindholm in Bern.",
                    "internal_monologue": "Touché indeed, little ironworker. If Adeline's granddaughter refuses to bend, then I had better pull Henrik Lindholm off the Bern train before Alois buys the whole bench.",
                    "offscreen_activity": "In her Geneva study, Celeste pulls her midnight Beat 120 censure manuscript out of its iron box and dispatches an urgent encrypted cipher to Senior Assessor Henrik Lindholm.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_161_script},
        "player_handoff": {
            "active_dilemma": "Broussard confirmed Antwerp's June notice cannot be dismissed Monday, leaving Louisiana Civil Code Article 2652 (retrait litigieux) as the only lawful blade, which demands BOTH real daylight redemption funds AND proof of Antwerp's true June purchase price within 46.5 hours.",
            "prompt": "How do you open the live Savannah wire with Beatrice Moreau, Marcel, Arthur Pendelton, Margot, Raymond, and Lukas Steiner to assemble clean cash and trace who brokered June's sale?",
        },
    }

    # =========================================================================
    # BEAT 162: Camille's Studio / Savannah Wire - Savannah Counts Its Silver
    # =========================================================================
    move_162 = (
        "Advancing one hour and forty-five minutes to Sunday afternoon at 3:15 PM CST (4:15 PM "
        "EST) as Beatrice Moreau bridges River Street Exchange live into Dr. Camille "
        "Bouchard-Dupre's drafting room, I lay out the exact `$420,000` Tuesday noon demand and "
        "Maître Simone Broussard's Article 2652 strategy with zero velvet gloss. Refusing to "
        "ask Beatrice for a single dime of restricted Chatham County escrow, I ask uncompelled "
        "Marcel, Arthur Pendelton, Dr. Margot Beauchamp, Raymond Cleary, and Lukas Steiner what "
        "honest daylight capital Savannah can pledge by Monday afternoon, and whether Lukas's "
        "Beat 121 gray Viennese notebook exposes who actually bought Camille's 1924 lien in June."
    )

    beat_162_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - AFTERNOON (SUNDAY, DEC 20, 2026 - 3:15 PM CST / 4:15 PM EST)\n\n"
        "Rain cools to gray drizzle outside Camille's leaded panes. Around the brass speaker, "
        "Helena tracks figures in crisp pencil beside Maître Broussard's open Civil Code volume "
        "as Magistrate Beatrice Moreau opens Savannah's Sunday parlor line. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "emotional": "steel_eyed_constitutional_readiness -> iron_disciplined_savannah_solidarity",
                "knowledge_gained": "camille_faces_tuesday_noon_420k_auction_requiring_article_2652_june_purchase_proof",
            },
            "Beatrice Moreau held Chatham County's restitution escrow strictly untouchable while coordinating Savannah's private solidarity pledge",
        )
        + "\n\nBEATRICE (V.O.)\n"
        "Thank you for not even asking, Katarina, because my answer stays no: Chatham County's "
        "twelve-million-franc Vienna restitution escrow sits under Georgia statutory court lock. "
        "Touch one penny for private Louisiana real estate, and Alois Gruber nails Georgia to "
        "the wall by sunrise. Fortunately, Savannah has citizens who own their own checkbooks.\n\n"
        "MARCEL (V.O.)\n"
        "Count me in for seventy-five thousand off my newly unlocked Bay Street warehouse line, "
        "Helena! Doctor Bouchard-Dupre kept Antwerp busy so my winter crates stayed floating; "
        "Bay Street pays its own debts in cash, zero magic required!\n\n"
        "ARTHUR (V.O.)\n"
        "And Owen Gallagher sends his warm Scottish regards from River Street, Miss Katarina! "
        "Between my Oglethorpe practice reserve, Owen's Edinburgh-Savannah preservation credit "
        "union, Margot's private trustees, and Helena's Bull Street vault account, we wire one "
        "hundred thirty thousand clean by Monday at two Eastern. Add Camille's forty thousand "
        "from Tulane's historic ironwork grant co-signers, and you hold two hundred forty-five "
        "thousand certified dollars!\n\n"
        "Uncompelled Dr. Camille Bouchard-Dupre blinks once at the speaker, steady gratitude "
        "cutting cleanly through her Creole skepticism as Helena underlines `$245,000` twice. "
        + sc(
            "W",
            "object",
            "obj_savannah_nola_solidarity_draft",
            50,
            {
                "spatial_location": "savannah_new_orleans_interbank_escrow_wire",
                "physical_condition": "certified_245000_daylight_solidarity_draft_leaving_175000_gap_against_420000_demand",
                "ownership_possession": "assembled_voluntarily_by_uncompelled_marcel_arthur_owen_helena_and_camille",
            },
            "Uncompelled Savannah and New Orleans allies assembled $245,000 in clean daylight capital, still $175,000 short of Antwerp's $420,000 inflated demand",
        )
        + "\n\nCAMILLE\n"
        "Two hundred forty-five thousand from people who have never even stepped inside my "
        "garden gate! Only check the brutal math, Arthur: that still leaves us one hundred "
        "seventy-five thousand short of Antwerp's four hundred twenty thousand unless we prove "
        "their real June purchase price!\n\n"
        "LUKAS STEINER (V.O.)\n"
        "Wait right there, Doctor Bouchard-Dupre! Look what Arthur and I just cross-matched "
        "between my mother's Beat One-Twenty-One gray Viennese notebook under serial ANT-1919-74 "
        "and Orleans Parish's June 2026 tax-certificate transfer roll! Scheldt-Gulf did NOT pay "
        "four hundred twenty thousand in June! A local Quarter Syndicate Wharf Syndic named "
        "Etienne Vasseur bought your 1924 tax certificate at parish discount on June ninth for "
        "exactly sixty-eight thousand four hundred dollars, then assigned it to Sebastian "
        "Rochefort, who stacked a century of Belgian penalty riders on top!\n\n"
        "BROUSSARD\n"
        "Sixty-eight thousand four hundred dollars! If we put Etienne Vasseur's original June "
        "ninth wire receipt onto the sheriff's tape Tuesday morning, Article 2652 cuts the "
        "redemption ceiling straight down to sixty-eight thousand four hundred plus statutory "
        "interest, and your two hundred forty-five thousand crushes them flat!\n\n"
        "GABRIEL\n"
        "Etienne Vasseur. One hundred eighty-five years old, Henri Delacroix's Bayou St. John "
        "cotton factor, and famously prickly about European bankers treating Creole wharf men "
        "like clerks. Only proving sixty-eight thousand four hundred without touching a mortal "
        "clerk means getting straight to Vasseur before Tuesday noon."
    )

    beat_162 = {
        "turn_metadata": {
            "beat_id": 162,
            "scene_title": "Savannah Counts Its Silver",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-20T21:15:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 - 3:15 PM CST / 4:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 161 (2026-12-20T19:30:00Z -> 2026-12-20T21:15:00Z, Sun Dec 20 3:15 PM CST). 44h 45m remain to Tue Dec 22 noon auction.",
            "why_cut_here": "Pays off chosen-family loyalty organically across Season 1 (Marcel, Arthur, Owen Gallagher) and Season 2 (Lukas Steiner's Beat 121 gray notebook) while enforcing strict financial realism ($245,000 leaves a real $175,000 shortfall) and naming the exact culpable immortal broker Etienne Vasseur ($68,400).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Helena, and Camille need real daylight cash and hard proof of Scheldt-Gulf's June consideration from Savannah's uncompelled circle.",
                    "what_if_they_fail": "Even $245,000 loses Tuesday's $420,000 auction unless Vasseur's concealed $68,400 June purchase receipt hits the sheriff's record.",
                    "why_now": "Interbank wire cutoffs close Monday afternoon and Tuesday's auction gavel falls in 44 hours and 45 minutes.",
                },
                "value_charge_flip": "financial_solvency: hopeless_420k_wall -> 245k_pooled_yet_175k_short_without_vasseur_proof",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (44h 45m to Tue Dec 22 noon auction); trg_s3_atlantic_eighth_seat_governance_audit (69h 45m to Wed Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (5d 20h 45m to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Honest uncompelled solidarity can raise $245,000, not $420,000, because Antwerp padded a $68,400 June purchase with fraudulent century-old penalty riders; SHOULD: Exposing culpable immortal Etienne Vasseur's $68,400 receipt without compelling a single mortal bridges the exact $175,000 gap lawfully.",
            "pressure_and_dilemma": "Dipping into Beatrice's official Georgia restitution escrow would hand Gruber a fatal constitutional weapon; relying solely on $245,000 requires breaking Vasseur's concealed June receipt open before Tuesday noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Uncompelled Savannah and New Orleans allies pledge $245,000 while Lukas Steiner identifies culpable immortal Etienne Vasseur's $68,400 June 9 transfer.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Beatrice keeps Chatham County's Vienna restitution escrow 100% locked to protect Savannah's constitutional standing ahead of Wednesday's Geneva sitting.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Every dollar pledged comes from 100% uncompelled allies; Exception 2 stays spotless.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "Scheldt-Gulf acquired Camille's 1924 tax certificate on June 9, 2026 through broker Etienne Vasseur for exactly $68,400",
                        "Serial ANT-1919-74 from Ingrid's Beat 121 gray notebook matches the June transfer conduit",
                    ],
                    "falsely_believes": ["Vasseur is simply a corrupt local New Orleans commercial tax-lien syndicator"],
                    "hides": ["Quiet pride watching his mother's Viennese stitching help save a second historic workshop"],
                    "must_not_know": ["That Etienne Vasseur is a 185-year-old immortal Quarter Syndicate wharf syndic"],
                },
                "npc_arthur_pendelton": {
                    "knows": [
                        "Savannah's circle and Owen Gallagher's preservation credit union pooled $245,000 cleanly alongside Camille's Tulane co-signers",
                        "They remain $175,000 short unless Broussard wins Article 2652 litigious redemption Tuesday",
                    ],
                    "falsely_believes": ["This is a pure high-stakes international real-estate litigation battle"],
                    "hides": ["Deep personal gladness repaying Katarina and Gabriel for Tybee Lazaretto Dock"],
                    "must_not_know": ["Anything supernatural about vampires or conditional compulsion"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Savannah's uncompelled circle just risked $205,000 of their own personal capital to stand beside her $40,000",
                        "Etienne Vasseur paid $68,400 for her 1924 lien on June 9, 2026",
                    ],
                    "falsely_believes": ["Finding Vasseur's private June wire slip may require a subpoena Broussard cannot get before Tuesday"],
                    "hides": ["Moved disbelief realizing Savannah genuinely treats New Orleans as family rather than collateral"],
                    "must_not_know": ["That Katarina will target culpable immortal Vasseur with a clean self-dissolving guild rule Monday dusk"],
                },
            },
            "cause_and_effect": "Article 2652 demands both cash and proof of June's real sale price -> Because Savannah's uncompelled circle pledges $245,000 and Lukas Steiner's Beat 121 notebook exposes Etienne Vasseur's $68,400 June purchase -> The target narrows cleanly onto culpable immortal Wharf Syndic Etienne Vasseur before Tuesday noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Quietly unlock Georgia's 12M-franc restitution fund to hand Katarina $420,000 easily.",
                    "original_chosen_reaction": "Draw a hard constitutional line keeping Georgia's court escrow untouchable so Gruber never gains a statutory weapon, forcing real personal skin in the game from Savannah's citizens.",
                    "new_light_reframe": "Makes Marcel, Arthur, and Owen's $245,000 pledge deeply earned and keeps the $175,000 tension genuinely lethal.",
                    "voice_fingerprint_check": "Unbending Georgia jurist separating institutional court law from private loyalty.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Offer vague moral support from afar.",
                    "original_chosen_reaction": "Put $75,000 of his newly restored Bay Street warehouse line on the wire in plain, unsentimental Lowcountry cash.",
                    "new_light_reframe": "Transforms the Beat 3 compelled bartender into a fully autonomous, generous equal partner.",
                    "voice_fingerprint_check": "Blunt, warm Bay Street antique dealer speaking in warehouse lines, crates, and square cash.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Marcel, Arthur, and Owen put real personal capital onto the wire for a woman they have never met quietly dissolves another layer of her five-century cynicism.",
                    "whole_life_pressure": "Must bridge the $175,000 gap through culpable immortal Etienne Vasseur before Tuesday noon while honoring Helena and Camille's trust.",
                    "sensory_perceptions": {
                        "sight": "Helena's neat pencil column reading '$245,000 vs $420,000 -> -$175,000' beside '$68,400 June 9.'",
                        "hearing": "Marcel's warm Bay Street rasp and Lukas Steiner's crisp Viennese precision over speaker.",
                        "touch_and_kinesthetics": "Warm cedar edge of Camille's drafting table under her scarred left palm.",
                        "smell": "Lemon vervain and damp iron dust.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Marcel unlocking his Beat 3 back safe voluntarily just thirty-eight hours ago."],
                    "emotions": {
                        "surface_emotion": "composed_strategic_focus",
                        "hidden_underlying_emotion": "deep_quiet_wonder_at_what_uncompelled_chosen_family_builds",
                    },
                    "needs": ["Learn Etienne Vasseur's routine from Camille", "Coordinate transparently with Helena and Camille before moving"],
                    "intentions": "Await player move consulting Helena and Camille about Etienne Vasseur and Adeline's 1919 brooch gauge.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her clarity razor-sharp as she watches Savannah's everyday merchants step up for her newly found cousin.",
                    "whole_life_pressure": "Putting up her Bull Street vault reserve while measuring the 34mm sapphire brooch notch beside Camille.",
                    "sensory_perceptions": {
                        "sight": "Camille's quiet, struck expression staring at the Savannah speaker.",
                        "hearing": "Arthur Pendelton invoking Owen Gallagher's Scottish credit union.",
                        "touch_and_kinesthetics": "Pencil smooth between her fingers; Beat 1 sapphire brooch cool on the oak table.",
                        "smell": "Varnish, vervain steam, and wet limestone.",
                        "taste": "Crisp lemon vervain.",
                    },
                    "triggered_memories": ["Standing on Tybee dock in Beat 60 when Arthur and Owen walked off the barge alive."],
                    "emotions": {
                        "surface_emotion": "fierce_steady_savannah_pride",
                        "hidden_underlying_emotion": "watchful_determination_to_keep_katarina_honest_about_vasseur",
                    },
                    "needs": ["Keep Katarina transparent before she approaches Etienne Vasseur", "Verify how the 34mm brooch clasp mates with Adeline's bronze counter-seal"],
                    "intentions": "Demand an open-cards oath from Katarina before anyone steps near Bayou St. John tomorrow.",
                    "internal_monologue": "Marcel, Arthur, Owen, and Lukas just handed us two hundred forty-five thousand dollars in pure daylight. We are not spoiling that clean record with a single secret play behind Camille's back.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_etienne_vasseur",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred eighty-five years of fierce Creole cotton-factor pride simmer cold after Sebastian Rochefort dismissed Louisiana wharf syndics as provincial bookkeepers over Sunday lunch.",
                    "whole_life_pressure": "Must bring his brass-bound 1841 ledger to his private Bayou St. John wharf loft Monday at 5:30 PM to reconcile Delacroix's pre-auction numbers.",
                    "sensory_perceptions": {
                        "sight": "The June 9, 2026 $68,400 Orleans Parish tax receipt tucked cleanly inside his brass-bound 1841 cotton ledger.",
                        "hearing": "Rain drumming softly on Bourbon Street shutters.",
                        "touch_and_kinesthetics": "Heavy gold Creole cufflinks cool against his wrists.",
                        "smell": "Aged tobacco leaf, bayou damp, and dry ledger ink.",
                        "taste": "Bitter black café brûlot.",
                    },
                    "triggered_memories": ["Signing Henri Delacroix's 1841 Bayou St. John Wharf Charter believing Creole factors ruled the Mississippi forever."],
                    "emotions": {
                        "surface_emotion": "clipped_creole_dignity",
                        "hidden_underlying_emotion": "smoldering_resentment_toward_antwerp_banker_arrogance",
                    },
                    "needs": ["Protect his wharf honor without crossing Delacroix's 1841 oath"],
                    "intentions": "Audit his June 9 accounts strictly alone at his Bayou St. John loft Monday at 5:30 PM before Tuesday's sheriff sale.",
                    "internal_monologue": "Belgian clerks flying in to triple my clean June figure with Antwerp penalty ink and calling Louisiana factors provincial. Wait until Tuesday's bell rings; I keep every true number locked in my own brass book.",
                    "offscreen_activity": "In his quiet Quarter study, culpable immortal Wharf Syndic Etienne Vasseur locks the original June 9, 2026 $68,400 Scheldt-Gulf transfer receipt inside his brass-bound 1841 ledger ahead of his solitary Monday 5:30 PM Bayou St. John loft inspection.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_162_script},
        "player_handoff": {
            "active_dilemma": "Savannah and New Orleans pooled $245,000 in clean daylight cash, still $175,000 short unless culpable immortal Quarter Syndicate Wharf Syndic Etienne Vasseur's concealed June 9 $68,400 wire receipt enters Tuesday's auction record.",
            "prompt": "With Maître Broussard heading back to draft the Article 2652 petition, how do you meet Helena and Camille's scrutiny over your plan for Vasseur and inspect the 34mm sapphire brooch gauge?",
        },
    }

    # =========================================================================
    # BEAT 163: Camille's 1842 Studio - The Forged Iron Bench
    # =========================================================================
    move_163 = (
        "Advancing two hours and fifty-five minutes to Sunday evening at 6:10 PM CST after "
        "uncompelled Maître Simone Broussard heads back to Royal Street to draft the Article "
        "2652 petition, I stay beside Camille's oak bench watching Helena and Camille gauge "
        "Helena's Beat 1 sapphire brooch clasp against Adeline's 1919 bronze counter-seal with "
        "Marcel's German-silver dividers. Catching Helena's sharp glance across the magnifying "
        "lamp toward Gabriel's quiet profile, I lay my Beat 59 scarred left palm open on the "
        "wood and invite both Bouchard cousins to state their exact terms before I go anywhere "
        "near Etienne Vasseur tomorrow."
    )

    beat_163_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - EVENING (SUNDAY, DEC 20, 2026 - 6:10 PM CST)\n\n"
        "Amber lamp glow picks out the crisp 34-millimeter steel notch where Marcel's Beat 96 "
        "German-silver dividers bridge Helena's Beat 1 sapphire brooch clasp and Adeline's 1919 "
        "bronze counter-seal. Helena sets the dividers down sharply, her cool gaze pinning "
        "Katarina straight across the bench without softening an inch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "emotional": "fierce_sovereign_independence -> unblinking_open_cards_accountability",
                "knowledge_gained": "beat_1_sapphire_brooch_and_adeline_bronze_counterseal_align_to_exact_34mm_key_sleeve_gauge",
            },
            "Helena verified the 34mm sapphire-bronze alignment and demanded an explicit open-cards oath from Katarina before Monday's move on Vasseur",
        )
        + "\n\nHELENA\n"
        "Hold still right there, Katarina, before you start sketching Monday evening in your "
        "head. I saw Gabriel staring at the Savannah speaker ten minutes ago when Beatrice "
        "reminded us his Beat Twenty-Three Austrian bar locks permanently if December twenty-sixth "
        "goes sideways. We all know what you are thinking about Etienne Vasseur, so put it on "
        "this oak table right now instead of walking back through the door tomorrow night with "
        "a clever surprise already done!\n"
        "Swear on both Bouchard seals right here in front of Camille: zero innocent Orleans "
        "Parish clerks touched, zero Tulane trustees touched, AND if you plant a single guild "
        "rule on culpable immortal Etienne Vasseur, you hand Camille the exact off-switch phrase "
        "in writing BEFORE you step onto Bayou St. John!\n\n"
        "Camille studies Katarina's unblinking composure for two crisp seconds, then slides a "
        "folded Bayou St. John wharf survey map squarely beside Adeline's bronze counter-seal. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "emotional": "blazing_protective_craft_pride -> sharp_tactical_solidarity",
                "knowledge_gained": "etienne_vasseur_inspects_bayou_st_john_cotton_loft_alone_monday_530pm",
            },
            "Camille shared Etienne Vasseur's solitary Monday 5:30 PM Bayou St. John loft routine and agreed to hold the Exception 2 release phrase",
        )
        + "\n\nCAMILLE\n"
        "Good rule, Helena; I do not take invisible favors from anyone, living or five "
        "centuries old. Give me your word on that written off-switch, Katarina Petrova, and "
        "I will give you something Savannah's archives do not have. Etienne Vasseur's family "
        "held cotton factoring stalls along Bayou St. John since 1841, and my grandfather "
        "restored his iron hoist doors. Vasseur despises Belgian bankers talking down to "
        "Creole wharf factors, his motto stamped right into his brass gate reads 'Creole Wharf "
        "Paper Answers Only to Creole Gold,' and every Monday at five-thirty sharp he audits "
        "his old cypress loft strictly alone with zero dock clerks within three blocks.\n\n"
        "GABRIEL\n"
        "Nobody hides a trigger behind your back in this house, Helena, and nobody buys my "
        "Austrian passport stamp by bending one innocent Louisiana citizen. Katarina puts "
        "the exact release words in Camille's hand before Monday dusk, and I hold the loft "
        "stairs myself to guarantee zero mortals step near that timber.\n\n"
        "HELENA\n"
        "Fair bargain. Look down once more at this 34-millimeter notch before you two head "
        "back to Royal Street for the night: Clarisse's brooch and Adeline's bronze fit flush "
        "to the hundredth of a millimeter. Save this studio Tuesday, survive Geneva Wednesday, "
        "and Thursday we find out what Clarisse hid inside that silver Gulf key."
    )

    beat_163 = {
        "turn_metadata": {
            "beat_id": 163,
            "scene_title": "The Forged Iron Bench",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-21T00:10:00Z",
            "in_world_day_label": "Sunday, Dec 20, 2026 - 6:10 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from Beat 162 (2026-12-20T21:15:00Z -> 2026-12-21T00:10:00Z, Sun Dec 20 6:10 PM CST). 41h 50m remain to Tue Dec 22 noon auction.",
            "why_cut_here": "Delivers sharp, character-grounded friction as Helena holds Katarina strictly accountable in front of Camille (demanding the off-switch in advance!), confirms the 34mm sapphire-bronze alignment via Marcel's dividers, and organically seeds Vasseur's 1841 motto and solitary Monday 5:30 PM Bayou St. John loft.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena demands an explicit open-cards oath and advance written off-switch from Katarina before Monday's strike; Katarina needs Vasseur's routine and motto from Camille.",
                    "what_if_they_fail": "Pulling another solo secret play shatters the fragile Savannah-New Orleans Bouchard alliance right before Tuesday's gavel.",
                    "why_now": "Vasseur's sole unguarded window on Bayou St. John opens tomorrow evening at 5:30 PM CST, eighteen hours before the auction.",
                },
                "value_charge_flip": "alliance_transparency: cautious_truce -> sworn_open_cards_compact",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (41h 50m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (66h 50m to Wed Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (5d 17h 50m to Dec 26).",
                "someone_behaves_badly": "Helena puts Katarina squarely on the spot in front of Camille over Gabriel's customs bar and old solo habits, refusing to grant blanket trust without advance off-switch control.",
            },
            "core_problem": "IS: Centuries of operating as a lone chessmaster tempt Katarina to keep her trigger architecture close to her vest; SHOULD: Chosen family demands shared control of the off-switch BEFORE a move is played.",
            "pressure_and_dilemma": "Handing Camille the exact Exception 2 off-switch beforehand surrenders Katarina's unilateral control over Tuesday's courtroom tempo, yet withholding it destroys the trust that binds both Bouchard cousins together.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena and Camille verify the exact 34mm alignment between Beat 1's sapphire brooch and Adeline's bronze counter-seal while locking down Monday's Bayou St. John plan.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gabriel's Beat 23 Austrian customs bar looms visibly as unspoken leverage testing Katarina's restraint.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Helena codifies Exception 2's zero-mortal-compulsion bar into an explicit advance-disclosure pact with Camille.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Her Beat 1 sapphire brooch clasp and Adeline's 1919 bronze counter-seal mate to an exact 34mm tolerance",
                        "Etienne Vasseur audits his Bayou St. John cotton loft strictly alone Monday at 5:30 PM CST",
                    ],
                    "falsely_believes": ["Monday's biggest danger is solely whether Vasseur notices Gabriel on the stairs"],
                    "hides": ["Quiet pride seeing Camille treat her as an equal sister rather than an out-of-state guest"],
                    "must_not_know": ["That Alois Gruber is already locking up two Zurich swing votes in Geneva overnight"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Katarina and Gabriel accepted Helena's open-cards off-switch pact without a single velvet dodge",
                        "Vasseur's 1841 guild motto is 'Creole Wharf Paper Answers Only to Creole Gold'",
                    ],
                    "falsely_believes": ["Tuesday's auction will strictly be a legal contest over Article 2652 inside Orleans Parish"],
                    "hides": ["Deep relief that Helena stays inside her consecrated house tonight while Katarina and Gabriel guard Royal Street"],
                    "must_not_know": ["That Henri Delacroix plans to invite three Tulane trustees onto the courthouse steps Tuesday to rattle her nerve"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Vasseur's Bayou St. John loft opens unguarded at 5:30 PM Monday",
                        "Helena called out his quiet glance at the Savannah wire cleanly",
                    ],
                    "falsely_believes": ["They have a quiet Sunday night ahead before Monday's Geneva call"],
                    "hides": ["Aching awareness of how heavy his locked Beat 23 Austrian bar sits on every move Katarina makes"],
                    "must_not_know": ["That Senior Assessor Henrik Lindholm is boarding a night train from Bern to Geneva right now"],
                },
            },
            "cause_and_effect": "Lukas Steiner identified Etienne Vasseur's $68,400 June purchase -> Because Helena enforces an open-cards oath and Camille trusts them with Vasseur's 1841 motto and solitary Monday 5:30 PM loft routine -> The alliance locks onto Monday dusk with shared control of the off-switch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Cheerfully endorse Katarina's secret compulsion scheme against Vasseur.",
                    "original_chosen_reaction": "Call out Gabriel's customs-bar tension openly in front of Camille and insist on receiving the exact Exception 2 off-switch in writing BEFORE Monday dusk.",
                    "new_light_reframe": "Demonstrates how Helena's growth from Beat 1 to Beat 163 transformed her into a genuine sovereign co-leader.",
                    "voice_fingerprint_check": "Direct, razor-clear 26-year-old art restorer wielding institutional sovereignty without arrogance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Being checked cleanly in front of a stranger once would have triggered instant cold withdrawal; tonight she recognizes the fairness of Helena's boundary without flinching.",
                    "whole_life_pressure": "Must draft a tight, airtight trigger architecture for Monday 5:30 PM while keeping Gabriel steady through Sunday night.",
                    "sensory_perceptions": {
                        "sight": "Marcel's German-silver dividers spanning the exact 34mm arc between sapphire gold and dark bronze.",
                        "hearing": "Rain hushed to soft gutter drips outside Camille's iron gate.",
                        "touch_and_kinesthetics": "Warm scarred palm flat against oiled oak.",
                        "smell": "Beeswax, crushed vervain, and damp cedar.",
                        "taste": "Clean humid night air.",
                    },
                    "triggered_memories": ["Handing Helena the Beat 1 sapphire brooch across Forsyth's rug in Beat 7."],
                    "emotions": {
                        "surface_emotion": "candid_composed_parity",
                        "hidden_underlying_emotion": "warm_fierce_gratitude_for_a_partner_who_keeps_her_honest",
                    },
                    "needs": ["Honor Helena and Camille's open-cards pact", "Step away with Gabriel for one unguarded evening before Monday's storm"],
                    "intentions": "Await player move returning to Royal Street hotel parlor with Gabriel for Sunday night.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stung for one second that Helena caught his gaze on the Savannah speaker, yet grounded instantly by standing openly beside Katarina.",
                    "whole_life_pressure": "Checking weather radar and Bayou St. John sightlines before tomorrow evening's 5:30 PM intercept.",
                    "sensory_perceptions": {
                        "sight": "Bayou St. John wharf survey spread crisp under Camille's draft lamp.",
                        "hearing": "Helena's steady voice closing the bargain without rancor.",
                        "touch_and_kinesthetics": "Permanent Beat 59 rib scar aching faintly in Gulf damp.",
                        "smell": "Lemon vervain and old iron.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing on Beat 23's Tybee chalk line pledging his own surety without hesitation."],
                    "emotions": {
                        "surface_emotion": "granite_honest_steadiness",
                        "hidden_underlying_emotion": "quiet_need_for_one_unguarded_hour_with_katarina_before_tuesday",
                    },
                    "needs": ["Keep Katarina centered and unarmored tonight", "Prepare Monday's Bayou St. John perimeter"],
                    "intentions": "Walk back with Katarina to their quiet Royal Street parlor once Helena settles inside Camille's consecrated house.",
                    "internal_monologue": "Helena missed nothing, and she is right. Let us walk back to Royal Street, shut the corridor latch, and breathe without Vienna or Antwerp in the room until sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Icy five-century parliamentary command sharpening inside Palais Bruckner as Zurich swing proxies respond to his private courier terms.",
                    "whole_life_pressure": "Locking down a Wednesday Dec 23 voting majority in Geneva before Celeste can rally Senior Assessor Henrik Lindholm.",
                    "sensory_perceptions": {
                        "sight": "Two wet-ink Zurich proxy confirmations resting beside Celeste's Beat 120 censure decree.",
                        "hearing": "Vienna snow tapping double-glazed palais windows.",
                        "touch_and_kinesthetics": "Heavy gold Haus Bruckner signet warm from wax.",
                        "smell": "Beeswax, cedar, and dry Riesling.",
                        "taste": "Crisp Austrian wine.",
                    },
                    "triggered_memories": ["Losing Beat 120's 5-to-2 Vienna vote and swearing never to leave a swing house unbought again."],
                    "emotions": {
                        "surface_emotion": "glacial_aristocratic_calculation",
                        "hidden_underlying_emotion": "cold_satisfaction_closing_the_geneva_vice",
                    },
                    "needs": ["Secure Geneva's emergency docket Wednesday before Savannah clears Tuesday's auction"],
                    "intentions": "Transmit both Zurich swing commitments to Geneva's clerk overnight and track Henrik Lindholm's morning arrival.",
                    "internal_monologue": "Two Zurich houses inked before midnight. Let Savannah scramble for Louisiana cash in the rain; Wednesday's alpine gavel is already weighted in our favor.",
                    "offscreen_activity": "In snowy Vienna, Director Alois Gruber secures wet-ink Wednesday voting commitments from two Zurich swing proxies to support seizing censured Celeste's dormant 1919 Paris bank seat.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_163_script},
        "player_handoff": {
            "active_dilemma": "Helena and Camille locked in the open-cards off-switch pact and handed you Etienne Vasseur's 1841 motto plus his solitary Monday 5:30 PM Bayou St. John loft routine, while 41 hours remain before Tuesday's auction.",
            "prompt": "Returning to your quiet Royal Street hotel parlor beside Gabriel for Sunday night while Helena sleeps safe inside Camille's consecrated Garden District house, how do you meet Gabriel before Monday dawn breaks?",
        },
    }

    # =========================================================================
    # BEAT 164: Royal Street Parlor - Rain on the Iron Magnolia (Adult Intimacy #1)
    # =========================================================================
    move_164 = (
        "Advancing four hours and five minutes to Sunday night at 10:15 PM CST inside our quiet "
        "candlelit Royal Street hotel parlor while Helena sleeps safe inside Camille's "
        "consecrated Garden District house, I lay Camille's Bayou St. John wharf survey and my "
        "written draft of Tuesday's off-switch neatly on the desk beside Gabriel's Beat 1 silver "
        "pocket watch. Stepping straight into Gabriel's arms without a single velvet mask left "
        "between us, I let his warm palms ease the damp wool off my shoulders as slow kisses "
        "move unhurried along jaw, neck, collarbone, and parted lips with our Beat 59 and Beat "
        "119 silver scars pressed close in quiet shared breath and equal adult parity, before "
        "fading cleanly to black straight into Monday morning at 6:45 AM CST over hot chicory "
        "coffee as Celeste's red Geneva line chimes urgent across the room."
    )

    beat_164_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - NIGHT (SUNDAY, DEC 20, 2026 - 10:15 PM CST)\n\n"
        "Candlelight pools gold over Gabriel's closed Beat 1 silver pocket watch and the written "
        "Bayou St. John off-switch draft. Gabriel eases the damp wool coat smoothly off "
        "Katarina's shoulders, drawing her close while his warm palms cup her face and his "
        "thumb brushes slowly beneath her jawline. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "granite_honest_steadiness -> deeply_anchored_unguarded_presence",
                "social_relational": "unarmored_equal_intimacy_strengthening_solidarity_before_triple_clock",
            },
            "Gabriel and Katarina shared unhurried, deeply consenting adult intimacy in Royal Street parlor ahead of Monday's Bayou St. John move",
        )
        + "\n\nGABRIEL\n"
        "Thirty-eight hours until a Louisiana auction bell, sixty-two hours until Alois Gruber "
        "tries taking Celeste's bank in Geneva, and right now not one of them gets a key to "
        "this door. Look at me without counting hours for ten minutes, Katarina.\n"
        "Stay right here inside my reach while the rain slows on the ironwork outside. Let my "
        "lips linger warm along the curve of your jaw and down your throat, kissing the soft "
        "hollow above your collarbone while my hands glide unhurried down your back, waist, "
        "and hips beneath unbuttoned silk. Easy over your knitted left ribs, love; feel how "
        "quiet and steady your breath stays against my mouth when every mask is gone and both "
        "of us carry the exact same weight.\n\n"
        "Katarina rests her Beat 59 scarred palm warm across his chest over his permanent "
        "silver rib line as unhurried kisses and gentle caresses deepen in golden candlelight. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "candid_composed_parity -> deeply_centered_unmasked_resolve",
            },
            "Katarina let every five-century survivalist shield dissolve in unguarded mutual parity beside Gabriel before Monday dawn",
        )
        + "\n\nGABRIEL\n"
        "No solo covenants, no quiet boats waiting at dawn, just warm skin and your lips "
        "against mine until Monday finds the shutters.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. ROYAL STREET HOTEL PARLOR - MORNING (MONDAY, DEC 21, 2026 - 6:45 AM CST / 1:45 PM CET)\n\n"
        "Pale Monday light stripes two steaming chicory cups beside the brass watch as "
        "Celeste's encrypted Geneva receiver chimes crisp on the mahogany table.\n\n"
        "CELESTE (V.O.)\n"
        "Wake up fast, Katarina and Gabriel! Alois Gruber did not sleep a wink in Vienna: "
        "two Zurich swing proxies just filed wet-ink endorsements backing his Wednesday "
        "motion to seize my dormant 1919 Paris bank seat using my Beat One-Twenty censure!\n"
        "Only I did not sit idle either: Senior Assessor Henrik Lindholm just stepped off "
        "the morning train from Bern onto Lake Geneva demanding to inspect my 1919 charter "
        "and Beat One-Twenty censure manuscript himself! Be at Camille's speaker at ten-twenty "
        "Central sharp, because Lindholm and Mathilde von Sternberg are opening a pre-session "
        "inquiry that decides whether we even survive to Wednesday!\n\n"
        "GABRIEL\n"
        "Henrik Lindholm from Tybee Dock! The one Swiss assessor who saw you bleed for cold "
        "wax in daylight instead of hiding behind velvet. Drink your coffee, love; three hours "
        "to Geneva's pre-session wire, and then Bayou St. John at five-thirty sharp."
    )

    beat_164 = {
        "turn_metadata": {
            "beat_id": 164,
            "scene_title": "Rain on the Iron Magnolia",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-21T12:45:00Z",
            "in_world_day_label": "Sunday, Dec 20, 10:15 PM CST -> Monday, Dec 21, 2026 - 6:45 AM CST / 1:45 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 35 minutes (including overnight fade-to-black to Mon 6:45 AM CST)",
            "calendar_check": "Advances monotonically +12h 35m from Beat 163 (2026-12-21T00:10:00Z -> 2026-12-21T12:45:00Z, Mon Dec 21 6:45 AM CST / 1:45 PM CET). 29h 15m remain to Tue Dec 22 noon auction; 54h 15m to Wed Dec 23 Geneva sitting.",
            "why_cut_here": "Delivers Chunk 13's first earned consensual adult gothic sensual interlude (50% non-graphic soft-erotic warmth, kissing, caressing, matching scars in equal parity + 50% crisp HBO fade-to-black) cutting straight into Monday dawn's Geneva escalation and Season 1 Beat 59/60 callback Senior Assessor Henrik Lindholm.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Katarina claim one unguarded night of mutual presence before Monday's twin storms; at dawn Celeste needs Katarina on Camille's wire at 10:20 AM CST sharp for Henrik Lindholm.",
                    "what_if_they_fail": "Gruber's two newly bought Zurich proxies hand him Celeste's 1919 Paris bank Wednesday before Thursday's probate hearing even opens.",
                    "why_now": "Only 29h 15m remain to Tuesday's auction and 3h 35m to Geneva's pre-session inquiry.",
                },
                "value_charge_flip": "emotional_anchor_vs_external_siege: grounded_night_parity -> sudden_monday_dawn_geneva_escalation",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (29h 15m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (54h 15m to Wed Geneva grab; Gruber holds 2 Zurich swing votes); trg_s3_gulf_atlantic_escrow_parity_clock (5d 5h 15m to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Authentic chosen belonging makes every looming threat sharper rather than numbness; SHOULD: Facing Monday's Zurich swing lock and Bayou St. John together without masks gives them steadiness no velvet alibi ever could.",
            "pressure_and_dilemma": "They have barely three hours to prepare for Henrik Lindholm and Mathilde von Sternberg's critical Geneva inquiry before shifting straight to Bayou St. John at 5:30 PM CST.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "29h 15m remain until Tuesday noon's $420,000 auction; Savannah's $245,000 wire clears this afternoon while Vasseur's Bayou St. John loft opens at 5:30 PM CST.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber locked two Zurich swing proxies overnight for Wednesday's censure grab, while Celeste brought Season 1 Beat 60 neutral Senior Assessor Henrik Lindholm onto Lake Geneva for 10:20 AM CST.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "All invariants intact; zero innocent mortals touched.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Gruber secured two Zurich swing proxies overnight backing Wednesday's Paris bank seizure",
                        "Senior Assessor Henrik Lindholm just arrived in Geneva demanding to inspect Celeste's Beat 120 censure manuscript at 10:20 AM CST",
                    ],
                    "falsely_believes": ["Lindholm's Beat 60 gratitude toward Savannah might sway Mathilde von Sternberg cleanly"],
                    "hides": ["Deep lingering warmth from Sunday night sharpening his quiet resolve"],
                    "must_not_know": ["That Mathilde von Sternberg will refuse any charity exemption on Celeste's censure"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber holds two Zurich swing votes for Wednesday Dec 23",
                        "Henrik Lindholm arrived from Bern ready to read the exact midnight phrasing of her Beat 120 censure",
                    ],
                    "falsely_believes": ["Her midnight censure drafting distinction alone may defeat Gruber if Tuesday's auction holds"],
                    "hides": ["Cold exhilaration stepping back onto Geneva's chess floor beside Lindholm"],
                    "must_not_know": ["What specific upset-bid trap Rochefort and Delacroix prepared for Tuesday noon"],
                },
            },
            "cause_and_effect": "Helena and Camille sealed Sunday's open-cards pact -> Because Katarina and Gabriel anchor themselves in unguarded adult parity overnight before Monday's storm -> They wake razor-steady at 6:45 AM CST to Celeste's alert bringing Season 1 Senior Assessor Henrik Lindholm onto Lake Geneva's wire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Brood melodramatically about his locked Austrian bar or rush straight into graphic clichés.",
                    "original_chosen_reaction": "Claim ten unhurried minutes of warm, unguarded adult closeness in candlelight with zero masks, then pivot crisp and clear-headed at 6:45 AM the instant Lindholm's name hits the wire.",
                    "new_light_reframe": "Balances genuine adult tenderness with prestige-TV narrative velocity.",
                    "voice_fingerprint_check": "Low, grounded, unsentimental warmth paired with razor tactical clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unguarded physical closeness without a single exit strategy waiting downstairs anchors her far deeper than five centuries of velvet detachment ever did.",
                    "whole_life_pressure": "Must prep for Henrik Lindholm and Mathilde von Sternberg's 10:20 AM CST Geneva inquiry before walking into Etienne Vasseur's Bayou St. John loft at 5:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Morning sun striping warm chicory steam beside Gabriel's Beat 1 silver pocket watch.",
                        "hearing": "Celeste's sharp alpine cadence crackling out of the red diplomatic handset.",
                        "touch_and_kinesthetics": "Warm linen collar and lingering heat across her lips and collarbone.",
                        "smell": "Dark roasted chicory, wax, and rain-washed magnolia leaves.",
                        "taste": "Rich black chicory coffee.",
                    },
                    "triggered_memories": ["Henrik Lindholm squinting through his brass loupe over Helena's cold-wax cast on Tybee stone in Beat 59."],
                    "emotions": {
                        "surface_emotion": "centered_morning_clarity",
                        "hidden_underlying_emotion": "quiet_anchored_belonging_fueling_surgical_focus",
                    },
                    "needs": ["Join Helena and Camille at 10:20 AM CST for Henrik Lindholm's Geneva inquiry", "Secure Vasseur's $68,400 June receipt at 5:30 PM"],
                    "intentions": "Await player move crossing to Camille's Garden District studio for the 10:20 AM Geneva pre-session call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep physical stillness after an unguarded night steadies his pulse as Monday's twin clocks accelerate.",
                    "whole_life_pressure": "Coordinating both morning Geneva wire strategy and evening Bayou St. John stair watch.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze across steaming coffee mugs.",
                        "hearing": "French Quarter streetcar bell clanging faintly two blocks over.",
                        "touch_and_kinesthetics": "Crisp buttoned linen over his Beat 59 rib scar.",
                        "smell": "Chicory coffee and wet slate.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Watching Henrik Lindholm hold fair law on Tybee Dock despite Novak's blades."],
                    "emotions": {
                        "surface_emotion": "alert_grounded_resolve",
                        "hidden_underlying_emotion": "deep_steady_devotion_without_illusion",
                    },
                    "needs": ["Get to Camille's consecrated workshop before 10:20 AM CST", "Check Bayou St. John sightlines before dusk"],
                    "intentions": "Walk beside Katarina to the Garden District ready to back Celeste before Henrik Lindholm.",
                    "internal_monologue": "Henrik Lindholm is not an ally who gives favors; he is a jurist who honors clean evidence. If Celeste's midnight censure ink holds water, he is the exact man we want holding the Swiss gavel.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik_lindholm",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of scrupulous Bernese judicial impartiality reject Alois Gruber's opportunistic raid on a censured peer's private bank, yet refuse to bend Geneva statute out of sympathy.",
                    "whole_life_pressure": "Just stepped off the early snow-delayed train from Bern with wet wool boots and two stacks of 1919 Paris banking charters.",
                    "sensory_perceptions": {
                        "sight": "Celeste's black-ink Beat 120 censure scroll lying beside Haus Bruckner's emergency motion.",
                        "hearing": "Lake Geneva steamboat horn sounding dull through December fog.",
                        "touch_and_kinesthetics": "Cold brass reading loupe resting familiar in his breast pocket.",
                        "smell": "Wet wool, old Swiss vellum, and espresso.",
                        "taste": "Bitter Bernese espresso.",
                    },
                    "triggered_memories": ["Watching Katarina Petrova catch Ludvik Kral's Prague blade in Beat 59 to keep Helena's cold-wax proof clean."],
                    "emotions": {
                        "surface_emotion": "scrupulous_judicial_precision",
                        "hidden_underlying_emotion": "dry_distaste_for_grubers_opportunism",
                    },
                    "needs": ["Verify the exact statutory distinction in Celeste's Beat 120 censure text before Wednesday's roll-call"],
                    "intentions": "Question Savannah, New Orleans, and Mathilde von Sternberg crisply on the 10:20 AM CST pre-session bridge.",
                    "internal_monologue": "Gruber thinks two Zurich proxies erase statutory precision. Let us hear whether Savannah can keep Camille Bouchard-Dupre's 1842 roof intact tomorrow before I rule one word on Wednesday's docket.",
                    "offscreen_activity": "Inside Lake Geneva's marble archive annex, Senior Assessor Henrik Lindholm compares Celeste's Beat 120 censure text line by line against Geneva Charter Article Nine ahead of the 5:20 PM CET / 10:20 AM CST bridge.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_164_script},
        "player_handoff": {
            "active_dilemma": "Overnight, Director Alois Gruber locked two Zurich swing proxies for Wednesday's Geneva seizure of Celeste's 1919 Paris bank, while Celeste summoned Season 1 Senior Assessor Henrik Lindholm for a decisive 10:20 AM CST pre-session inquiry.",
            "prompt": "Crossing to Camille's consecrated 1842 Garden District studio for the 10:20 AM CST bridge with Henrik Lindholm, Mathilde von Sternberg, Beatrice Moreau, and Celeste, how do you lay down Savannah's opening line?",
        },
    }

    return [
        (move_161, beat_161),
        (move_162, beat_162),
        (move_163, beat_163),
        (move_164, beat_164),
    ]


def _build_beats_165_to_168() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 165-168: Monday morning Geneva pre-session inquiry with Season 1 Senior
    Assessor Henrik Lindholm and Mathilde von Sternberg; planting New Trigger #1
    (trg_s3_vasseur_litigious_assignment_echo) strictly on culpable immortal Wharf Syndic
    Etienne Vasseur in his deserted Bayou St. John loft (zero innocent mortals present);
    delivering the written Exception 2 off-switch and clearing Savannah's $245,000 certified
    solidarity wire beside Broussard's Article 2652 brief; and Tuesday morning's Tulane
    trustee intimidation strike outside Camille's iron gate."""

    # =========================================================================
    # BEAT 165: Camille's Studio / Geneva Bridge - The Bernese Assessor and the Censure Ink
    # =========================================================================
    move_165 = (
        "Advancing three hours and thirty-five minutes to Monday morning at 10:20 AM CST "
        "(11:20 AM EST / 5:20 PM CET) inside Dr. Camille Bouchard-Dupre's sunlit 1842 studio "
        "beside Sovereign Eighth Peer Helena, Camille, and Gabriel, I click Beatrice Moreau's "
        "three-continent diplomatic speaker live to Lake Geneva. Greeting Senior Assessor "
        "Henrik Lindholm openly under my true legal name without asking for a single favor "
        "from Tybee Dock, I ask Celeste to read page three of her own Beat 120 Vienna censure "
        "manuscript aloud so Lindholm and Grafin Mathilde von Sternberg can judge whether "
        "Alois Gruber actually has statutory standing to seize a private 1919 Paris bank."
    )

    beat_165_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - DAY (MONDAY, DEC 21, 2026 - 10:20 AM CST / 5:20 PM CET)\n\n"
        "Crisp winter glare slants through tall studio glass onto Camille's iron templates and "
        "the glowing emerald Geneva speaker. Senior Assessor Henrik Lindholm's dry Bernese "
        "cadence cuts crisp across four thousand miles beside Grafin Mathilde von Sternberg. "
        + sc(
            "M",
            "person_or_agent",
            "npc_henrik_lindholm",
            25,
            {
                "location": "geneva_high_seat_chamber",
                "emotional": "chilled_devastated_judicial_clarity -> scrupulous_watchful_impartiality",
                "knowledge_gained": "celeste_beat_120_censure_distinguishes_unilateral_warrants_from_private_civil_fiduciary_seats",
            },
            "Senior Assessor Henrik Lindholm audited Celeste's Beat 120 censure manuscript on Lake Geneva's pre-session wire",
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Good morning, Katarina Petrova and Sovereign Eighth Peer Bouchard. Before Director "
        "Gruber's allies whisper favoritism, let the record show Tybee Dock earned my respect "
        "for physical evidence, not blank pardons. I am reading page three of Madame Celeste's "
        "Beat One-Twenty censure right now under my brass loupe. Her midnight text stripped "
        "her unilateral High Seat enforcement warrant for two years; it did NOT strip her "
        "private 1919 Paris civil-law trusteeship.\n\n"
        "STERNBERG (V.O.)\n"
        "Hold your Bernese applause one second, Henrik! I am nobody's sentimental aunt, "
        "Katarina, and Celeste signed that censure in black ink knowing the price. Read "
        "the second sentence of Alois Gruber's brief: if Tuesday's New Orleans auction strips "
        "or clouds Camille Bouchard-Dupre's 1842 homestead title, Clause Seven activates "
        "Celeste's Paris bank as an active diplomatic tie-breaker over Savannah's Eighth Seat! "
        "Once a private bank becomes an active Council tie-breaker, two Zurich houses will "
        "vote Wednesday to bar a censured peer from casting it, and House Sternberg cannot "
        "block them on air!\n\n"
        "CELESTE (V.O.)\n"
        "Then stop talking about air and read Geneva Charter Article Nine, Mathilde! If "
        "Alois Gruber demands Haus Bruckner step in as emergency successor trustee for my "
        "1919 Paris bank, Article Nine requires any successor fiduciary to open its own "
        "1919 Zurich-Paris clearinghouse books to Henrik Lindholm on the chamber floor! "
        "Will Alois really open his Zurich books two days after eight million francs leaked "
        "in Savannah?!\n\n"
        "LINDHOLM (V.O.)\n"
        "An astute statutory wedge, Madame Celeste, yet observe what decides Wednesday at "
        "one o'clock Central European: tomorrow's noon gavel in New Orleans. Keep Doctor "
        "Bouchard-Dupre's 1842 studio deed intact Tuesday without touching one innocent "
        "mortal clerk, and bring certified Louisiana proof to Geneva Wednesday. Lose the "
        "studio Tuesday, and even Article Nine will not save your Paris bank from Gruber's "
        "Zurich majority.\n\n"
        "BEATRICE (V.O.)\n"
        "Heard loud and clear from Chatham County, Assessor Lindholm! Our two hundred forty-five "
        "thousand dollar private Savannah-New Orleans draft hits Maître Broussard's trust "
        "account by three Eastern today, zero public escrow touched.\n\n"
        "HELENA\n"
        "Twenty-five hours and forty minutes to Tuesday's auction, Katarina. And seven hours "
        "until Etienne Vasseur walks alone up his Bayou St. John cotton loft stairs at "
        "five-thirty sharp."
    )

    beat_165 = {
        "turn_metadata": {
            "beat_id": 165,
            "scene_title": "The Bernese Assessor and the Censure Ink",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-21T16:20:00Z",
            "in_world_day_label": "Monday, Dec 21, 2026 - 10:20 AM CST / 11:20 AM EST / 5:20 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 35 minutes",
            "calendar_check": "Advances monotonically +3h 35m from Beat 164 (2026-12-21T12:45:00Z -> 2026-12-21T16:20:00Z, Mon Dec 21 10:20 AM CST / 5:20 PM CET). 25h 40m remain to Tue Dec 22 noon auction; 50h 40m to Wed Dec 23 1:00 PM CET Geneva sitting.",
            "why_cut_here": "Weaves Season 1 Senior Assessor Henrik Lindholm and Season 2 Celeste's Beat 120 censure drafting together seamlessly, lets Mathilde von Sternberg push back hard (zero free miracles!), plants Geneva Charter Article Nine for Wednesday's counterlock, and pins everything squarely onto Tuesday's auction and Monday 5:30 PM on Bayou St. John.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste and Katarina want Lindholm and Sternberg to reject Gruber's Wednesday censure grab; Lindholm and Sternberg demand unbroken Louisiana title Tuesday noon before Article Nine can hold.",
                    "what_if_they_fail": "If Camille's 1842 deed falls or clouds fatally Tuesday, Gruber's Zurich majority strips Celeste's 1919 Paris bank Wednesday before Thursday's probate hearing.",
                    "why_now": "Only 25h 40m remain to Tuesday's auction and 7h 10m until Etienne Vasseur enters his Bayou St. John loft alone.",
                },
                "value_charge_flip": "geneva_defense: uncertain_panicked_exposure -> conditional_article_nine_wedge_tied_to_tuesday",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (25h 40m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (50h 40m to Wed 1:00 PM CET Geneva sitting); trg_s3_gulf_atlantic_escrow_parity_clock (5d 1h 40m to Dec 26).",
                "someone_behaves_badly": "Grafin Mathilde von Sternberg cuts sharply across Henrik Lindholm, refusing to offer Savannah or censured Celeste an ounce of unearned parliamentary sympathy.",
            },
            "core_problem": "IS: Celeste's Beat 120 censure legally shields her private Paris bank ONLY while Clause 7 stays dormant, yet Tuesday's New Orleans auction threatens to trigger Clause 7 live; SHOULD: Winning Tuesday's auction lawfully while arming Article Nine turns Gruber's own Wednesday censure grab back against Haus Bruckner's 1919 Zurich ledger.",
            "pressure_and_dilemma": "Even Article Nine fails if Tuesday's sheriff's sale strips Camille's homestead possession, making Monday dusk's intercept of Etienne Vasseur non-negotiable.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "25h 40m to Tuesday noon's $420,000 sheriff's auction; Lindholm warns that Tuesday's outcome directly determines Wednesday's Geneva vote.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Lindholm verifies Celeste's Beat 120 censure distinction while Celeste primes Geneva Charter Article Nine (Reciprocal Fiduciary Disclosure) against Gruber's Wednesday grab.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Both rivers are now explicitly locked together on Geneva's wire; Exception 2 strictly forbids compelling any Louisiana or Georgia mortal.",
                },
            ],
            "who_knows_what": {
                "npc_henrik_lindholm": {
                    "knows": [
                        "Celeste's Beat 120 censure stripped unilateral enforcement warrants, not private 1919 civil-law trusteeships",
                        "Geneva Charter Article Nine requires any successor trustee to disclose its own 1919 Zurich-Paris clearinghouse ledger",
                    ],
                    "falsely_believes": ["Tuesday's auction will yield either a clean redemption or an outright foreclosure, not a contested partial escrow cloud"],
                    "hides": ["Quiet judicial respect seeing Katarina Petrova face Geneva openly under her real name again"],
                    "must_not_know": ["That Katarina will intercept culpable immortal Etienne Vasseur on Bayou St. John at 5:30 PM CST today"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Gruber already lined up two Zurich swing proxies for Wednesday Dec 23",
                        "Beatrice Moreau kept Chatham County's official restitution escrow strictly separate from Savannah's private $245,000 solidarity pledge",
                    ],
                    "falsely_believes": ["Savannah's $245,000 pledge will struggle to match Antwerp's $420,000 demand Tuesday"],
                    "hides": ["Sharp political intrigue wondering if Article Nine finally forces Gruber's 1919 Zurich books open"],
                    "must_not_know": ["About Louisiana Civil Code Article 2652 or Etienne Vasseur's $68,400 June purchase"],
                },
                "npc_celeste": {
                    "knows": [
                        "Henrik Lindholm verified her midnight Beat 120 wording under his loupe",
                        "Article Nine gives her a devastating counter-blade Wednesday if Camille holds her studio Tuesday",
                    ],
                    "falsely_believes": ["If Gruber backs off Wednesday, her two-year censure remains her maximum permanent risk"],
                    "hides": ["Cold exhilaration realizing she and Katarina are fighting on the exact same side of a razor edge"],
                    "must_not_know": ["That Gruber will counter Article Nine on Wednesday by staking Celeste's permanent High Seat expulsion on Thursday's Gulf key opening"],
                },
            },
            "cause_and_effect": "Gruber locked two Zurich swing votes overnight -> Because Lindholm audits Celeste's Beat 120 text and Celeste arms Geneva Charter Article Nine while Sternberg ties everything to Tuesday's deed -> Tuesday's Orleans Parish auction becomes the sole hinge holding both continents, propelling Katarina and Gabriel straight toward Bayou St. John at 5:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Cheerfully side with Katarina and promise to veto Gruber on Wednesday.",
                    "original_chosen_reaction": "Cut straight across Lindholm's analysis, refuse sentimental exemptions for Celeste's Beat 120 ink, and force Savannah to win Tuesday's deed cleanly in daylight first.",
                    "new_light_reframe": "Preserves Sternberg's signature unsentimental Habsburg pragmatism and raises Tuesday's stakes.",
                    "voice_fingerprint_check": "Acidic Viennese aristocratic realist speaking strictly in votes, statutes, and cold leverage.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Henrik Lindholm honor clean daylight evidence without sentimentality sharpens her discipline ahead of tonight's surgical move on Bayou St. John.",
                    "whole_life_pressure": "Must hand Camille the written Exception 2 off-switch before heading to Etienne Vasseur's loft at 5:30 PM CST.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun glazing Camille's wrought-iron scrolls beside Helena's sapphire brooch.",
                        "hearing": "Lindholm's measured Swiss cadence and Beatrice's firm Savannah confirmation over speaker.",
                        "touch_and_kinesthetics": "Crisp folded off-switch card tucked inside her coat pocket.",
                        "smell": "Lemon vervain, forge oil, and crisp December air.",
                        "taste": "Clean morning chicory.",
                    },
                    "triggered_memories": ["Standing on Tybee Lazaretto stone watching Henrik Lindholm inspect the 0.42mm forged chisel scar."],
                    "emotions": {
                        "surface_emotion": "ice_clear_tactical_precision",
                        "hidden_underlying_emotion": "fierce_determination_to_protect_celestes_seat_and_camilles_studio",
                    },
                    "needs": ["Hand Camille the written Exception 2 phrase", "Intercept culpable immortal Etienne Vasseur strictly alone at 5:30 PM CST"],
                    "intentions": "Await player move advancing to Bayou St. John's deserted 1841 cotton loft at 5:30 PM CST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps every detail crystalline as she maps how Tuesday's auction, Wednesday's Geneva vote, and Thursday's key sleeve interlock.",
                    "whole_life_pressure": "Confirming her Bull Street reserve transfer clears Beatrice's wire by 3:00 PM EST today.",
                    "sensory_perceptions": {
                        "sight": "Camille's steady hand gripping a pencil over the Bayou St. John wharf chart.",
                        "hearing": "Sternberg's crisp Viennese warning fading off the encrypted line.",
                        "touch_and_kinesthetics": "Warm steel vervain cup against her palm.",
                        "smell": "Hot lemon vervain and old cypress wood.",
                        "taste": "Crisp herbal tisane.",
                    },
                    "triggered_memories": ["Looking Mathilde von Sternberg dead in the eye inside Palais Sternberg's frosty conservatory in Beat 115."],
                    "emotions": {
                        "surface_emotion": "sovereign_focused_command",
                        "hidden_underlying_emotion": "steady_trust_watching_katarina_honor_their_open_cards_pact",
                    },
                    "needs": ["Receive the written Exception 2 release phrase before Katarina leaves for Bayou St. John", "Meet Maître Broussard tonight once the wire lands"],
                    "intentions": "Hold Camille's studio secure with Camille while Katarina and Gabriel handle Vasseur at dusk.",
                    "internal_monologue": "Sternberg never gives anything away free, which means we earn Tuesday cleanly. Put that off-switch card in Camille's hand before five o'clock, Katarina, and go get that June receipt.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smooth Flemish calculation savoring how cleanly a Brussels credit-bid neutralizes any lowball Louisiana redemption trick.",
                    "whole_life_pressure": "Reviewing his irrevocable $420,000 Brussels upset credit-bid letter beside Henri Delacroix's 1841 Bayou St. John Wharf Charter.",
                    "sensory_perceptions": {
                        "sight": "Fresh Antwerp banker's blue-wax credit-bid letter gleaming on Delacroix's Pirate's Alley mahogany desk.",
                        "hearing": "Olivier Lemaire confirming three Tulane preservation trustees accepted invitations to observe Tuesday's 11:45 AM sale.",
                        "touch_and_kinesthetics": "Heavy gold Antwerp cufflinks crisp against silk.",
                        "smell": "Dark Creole espresso and rain-washed courtyard flagstones.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Pieter De Vries's humiliated silence inside Savannah's courtroom Saturday morning."],
                    "emotions": {
                        "surface_emotion": "silky_unruffled_triumph",
                        "hidden_underlying_emotion": "sharp_enjoyment_stacking_civil_law_and_social_pressure_simultaneously",
                    },
                    "needs": ["Ensure Camille either folds under Tulane trustee pressure or loses an upset auction bid Tuesday noon"],
                    "intentions": "Have Delacroix carry the 1841 Wharf Charter Tuesday morning purely as insurance in case Vasseur gets sentimental.",
                    "internal_monologue": "Savannah can wire two hundred thousand if they like. Between Brussels's four-hundred-twenty-thousand upset letter and Tulane's trustees watching on the steps, Doctor Bouchard-Dupre walks away either homeless or recused.",
                    "offscreen_activity": "At Pirate's Alley, Sebastian Rochefort countersigns Antwerp's irrevocable $420,000 judicial upset credit-bid letter while Henri Delacroix unlocks his authentic 1841 Bayou St. John Wharf Charter and sends Olivier Lemaire to invite three Tulane Historic Preservation trustees to Tuesday's auction.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_165_script},
        "player_handoff": {
            "active_dilemma": "Henrik Lindholm confirmed Celeste's Beat 120 censure distinction and Article Nine wedge ONLY survive Wednesday if Camille's 1842 studio deed stays unbroken Tuesday noon.",
            "prompt": "Handing Camille the written Exception 2 off-switch as promised and advancing to Monday dusk at 5:30 PM CST outside Etienne Vasseur's deserted Bayou St. John cotton loft with Gabriel watching the stairs, how do you confront culpable immortal Wharf Syndic Etienne Vasseur?",
        },
    }

    # =========================================================================
    # BEAT 166: Bayou St. John Wharf Loft - The Wharf Syndic's Pride (NEW TRIGGER #1!)
    # =========================================================================
    move_166 = (
        "After handing Dr. Camille Bouchard-Dupre the exact written Exception Two release phrase "
        "in advance to honor our open-cards oath, I advance seven hours and ten minutes to Monday "
        "dusk at 5:30 PM CST inside culpable 185-year-old Quarter Syndicate Wharf Syndic Etienne "
        "Vasseur's deserted 1841 Bayou St. John cypress cotton loft while Gabriel secures the "
        "rain-slick timber stairs ensuring zero innocent New Orleans mortals are within three "
        "blocks. Stepping openly under my true legal name beside his brass-bound 1841 factor "
        "ledger, I invoke his genuine Creole guild motto, 'Creole Wharf Paper Answers Only to "
        "Creole Gold,' hold three calm seconds of eye contact, and plant "
        "trg_s3_vasseur_litigious_assignment_echo cleanly onto his fierce factor pride: the "
        "instant Sebastian Rochefort invokes Scheldt-Gulf Receivership's $420,000 demand at "
        "Tuesday noon's sheriff's auction to strip Camille's 1842 studio, Vasseur's honor "
        "compels him to step to the auction podium and declare the authentic June 9, 2026 "
        "$68,400 litigious sale price aloud alongside the original Scheldt wire slip, "
        "suspending immediately under Exception One if Henri Delacroix displays the authentic "
        "1841 Bayou St. John Wharf Charter bearing Vasseur's founding oath beside an irrevocable "
        "$420,000 Antwerp judicial upset cash bond, and dissolving cleanly to zero under "
        "Exception Two the instant Dr. Camille Bouchard-Dupre holds Adeline's 1919 Bronze "
        "Magnolia Counter-Seal flush against Helena's Beat 1 sapphire brooch in open daylight "
        "and speaks 'Bayou St. John, June 1842, Square and Paid' while uncompelled Maître "
        "Simone Broussard tenders certified redemption funds."
    )

    beat_166_script = (
        "INT. ETIENNE VASSEUR'S 1841 BAYOU ST. JOHN COTTON LOFT - DUSK (MONDAY, DEC 21, 2026 - 5:30 PM CST)\n\n"
        "Low amber harbor glow slips through iron hoist shutters across empty cypress rafters "
        "scented with bayou damp and aged ledger glue. Etienne Vasseur, early fifties in outward "
        "years with silver-tipped Creole whiskers, dark linen vest, and gold factor cufflinks, "
        "halts dead beside his brass-bound 1841 ledger as Katarina's level gaze holds his across "
        "three hushed, unbroken seconds. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_vasseur_litigious_assignment_echo",
            75,
            {
                "name": "Bayou St. John 1841 Creole Factor Litigious Assignment Echo (Vasseur)",
                "activation_status": "active",
                "condition": "Anchored strictly on culpable 185-year-old immortal Quarter Syndicate Wharf Syndic Etienne Vasseur (zero innocent mortals present or touched) via his 1841 Creole guild motto ('Creole Wharf Paper Answers Only to Creole Gold'): the instant Sebastian Rochefort invokes Scheldt-Gulf Receivership's $420,000 demand at Tuesday Dec 22's Orleans Parish sheriff's auction to strip Dr. Camille Bouchard-Dupre's 1842 studio, Vasseur's Creole factor honor compels him to step to the auction podium, declare the authentic June 9, 2026 $68,400 litigious sale price aloud, and lay the original Scheldt wire receipt onto open court record.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Henri Delacroix displays the authentic 1841 Bayou St. John Wharf Charter bearing Vasseur's founding oath beside an irrevocable $420,000 Antwerp judicial upset cash bond.",
                    "Exception 2: Dissolves cleanly to expired with zero mental residue the instant Dr. Camille Bouchard-Dupre holds Adeline's 1919 Bronze Magnolia Counter-Seal flush against Helena's Beat 1 sapphire brooch in open daylight and speaks 'Bayou St. John, June 1842, Square and Paid' while uncompelled Maître Simone Broussard tenders certified redemption funds.",
                ],
                "hard_invariants": [
                    "Zero innocent New Orleans or Savannah mortals may be compelled",
                    "Vasseur retains full Creole intelligence and pride before and after firing",
                ],
                "intensity_driver": "tuesday_dec_22_noon_sheriff_auction_litigious_redemption_collision",
                "cooldown_or_timer_hours": 18.5,
            },
            "Katarina Petrova planted trg_s3_vasseur_litigious_assignment_echo strictly on culpable 185-year-old immortal Wharf Syndic Etienne Vasseur inside his deserted Bayou St. John cotton loft with zero mortals present",
            trigger_id="trg_s3_vasseur_litigious_assignment_echo",
            targets=["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
        )
        + "\n\nVASSEUR\n"
        "You know the iron inscription stamped over my Bayou St. John hoist gate, Madame "
        "Petrova? 'Creole Wharf Paper Answers Only to Creole Gold.' Remarkable, considering "
        "Sebastian Rochefort sat at Henri Delacroix's table yesterday calling Louisiana cotton "
        "factors provincial bookkeepers while tripling my clean June tax certificate with "
        "Belgian penalty ink!\n"
        "Do not confuse factor pride with Savannah charity, Madame. I still walk onto Perdido "
        "Street tomorrow morning beside my principal. Yet if that polished Antwerp banker steps "
        "up to the sheriff's brass rail demanding four hundred twenty thousand dollars on a "
        "parish certificate I bought honestly on June ninth for sixty-eight thousand four "
        "hundred, my own 1841 factor oath demands I lay the true June wire slip straight onto "
        "the auction podium myself!\n\n"
        "Vasseur snaps the brass clasp of his heavy 1841 ledger shut with brisk, wounded Creole "
        "dignity, adjusting his gold cufflinks beside the rain-spotted shutter. "
        + sc(
            "M",
            "person_or_agent",
            "npc_etienne_vasseur",
            50,
            {
                "location": "nola_bayou_st_john_wharf_loft",
                "emotional": "clipped_creole_dignity -> bristling_factor_righteousness",
                "knowledge_gained": "katarina_petrova_cited_1841_creole_wharf_motto_face_to_face",
                "psychological_defense": "compelled_litigious_assignment_echo_pride_intact",
            },
            "Etienne Vasseur absorbed Katarina's guild-pride trigger cleanly while confirming Rochefort's Brussels upset bid",
        )
        + "\n\nVASSEUR\n"
        "Of course, should Henri Delacroix lay our authentic 1841 Bayou St. John Wharf Charter "
        "with my founding oath beside an irrevocable four-hundred-twenty-thousand-dollar "
        "Brussels judicial upset bond, sworn Syndicate fealty binds my tongue immediately and "
        "my brass book stays closed! And do not smile too broadly, Madame: Sebastian Rochefort "
        "already locked that exact Brussels upset letter in his leather satchel this afternoon. "
        "Now vacate my timber before the bayou mist ruins my vellum.\n\n"
        "Vasseur descends the creaking exterior iron stairs briskly into dusk. Eight seconds "
        "later Gabriel steps quietly through the dry loft doorway beside Katarina, pulling "
        "his dark wool collar tight against evening rain.\n\n"
        "GABRIEL\n"
        "Zero mortal dockworkers within three blocks, three clean seconds on a hundred-eighty-five-year-old "
        "Syndicate shark, and he just tipped Antwerp's Tuesday knockout punch: Rochefort already "
        "brought an irrevocable four-hundred-twenty-thousand-dollar Brussels upset letter to trip "
        "Exception One. Let us get straight back to Camille and Maître Broussard; Article 2652 "
        "has to beat that upset letter to the sheriff's stamp by seconds."
    )

    beat_166 = {
        "turn_metadata": {
            "beat_id": 166,
            "scene_title": "The Wharf Syndic's Pride",
            "location_id": "nola_bayou_st_john_wharf_loft",
            "in_world_timestamp": "2026-12-21T23:30:00Z",
            "in_world_day_label": "Monday, Dec 21, 2026 - 5:30 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 10 minutes",
            "calendar_check": "Advances monotonically +7h 10m from Beat 165 (2026-12-21T16:20:00Z -> 2026-12-21T23:30:00Z, Mon Dec 21 5:30 PM CST). 18h 30m remain to Tue Dec 22 noon auction.",
            "why_cut_here": "Plants Chunk 13's first intricate conditional trigger (trg_s3_vasseur_litigious_assignment_echo) strictly on a culpable 185-year-old immortal inside a deserted loft (zero innocent mortals present!), preserves Vasseur's sharp Creole pride, and immediately lets Vasseur warn them organically about Rochefort's $420,000 Brussels upset bond.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina needs Vasseur's concealed June 9 $68,400 wire slip read onto Tuesday's auction record without compelling a single mortal; Vasseur insists on protecting his Creole factor pride.",
                    "what_if_they_fail": "Without the $68,400 wire slip hitting open court, $245,000 loses Tuesday's $420,000 auction and Clause 7 hands Celeste's Paris bank to Gruber Wednesday.",
                    "why_now": "This 5:30 PM Monday inspection is Vasseur's only unguarded solitary hour before Tuesday noon's gavel.",
                },
                "value_charge_flip": "tuesday_odds: blind_shortfall -> surgical_trigger_loaded_yet_brussels_upset_bond_exposed",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (18h 30m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (43h 30m to Wed Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (4d 18h 30m to Dec 26); trg_s3_vasseur_litigious_assignment_echo (NEW - 18.5h live).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even exposing Vasseur's $68,400 purchase risks instant neutralization if Rochefort slams a $420,000 Brussels upset bond beside Delacroix's 1841 Wharf Charter; SHOULD: Timing uncompelled Broussard's Article 2652 petition to the exact second Vasseur speaks lets statutory redemption cut off Antwerp's upset bid before bidding opens.",
            "pressure_and_dilemma": "Katarina planted a clean self-dissolving trigger strictly on a culpable immortal, yet Vasseur's own sharp intellect just revealed Rochefort already holds the exact key to Exception 1.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "18h 30m to Tuesday noon's $420,000 sheriff's auction; Vasseur holds the June 9 $68,400 wire slip inside his 1841 brass ledger.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "43h 30m to Wednesday's Geneva censure sitting.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Zero innocent mortals present or touched in Bayou St. John loft; Exception 2 remains 100% intact.",
                },
                {
                    "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
                    "status": "active_latent",
                    "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
                    "interaction_or_collision": "Newly planted strictly on culpable 185-year-old immortal Etienne Vasseur; primed to collide Tuesday noon with Delacroix's 1841 Wharf Charter and Rochefort's $420,000 Brussels upset letter.",
                },
            ],
            "who_knows_what": {
                "npc_etienne_vasseur": {
                    "knows": [
                        "Katarina Petrova quoted his 1841 Bayou St. John hoist motto verbatim",
                        "Sebastian Rochefort already locked an irrevocable $420,000 Brussels judicial upset letter in his satchel",
                    ],
                    "falsely_believes": ["His fierce urge to declare the true $68,400 June purchase price tomorrow is 100% pure 1841 Creole factor dignity"],
                    "hides": ["Quiet smugness expecting Delacroix's 1841 Charter and Rochefort's Brussels letter to checkmate Savannah anyway"],
                    "must_not_know": ["That Katarina planted trg_s3_vasseur_litigious_assignment_echo on him and gave Camille the written Exception 2 release phrase"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Zero innocent mortals came within three blocks of Bayou St. John loft",
                        "Rochefort already holds an irrevocable $420,000 Brussels upset letter for Tuesday's Exception 1 collision",
                    ],
                    "falsely_believes": ["Broussard's Article 2652 petition will cleanly finish the auction once Vasseur speaks"],
                    "hides": ["Razor focus planning tomorrow's courthouse perimeter"],
                    "must_not_know": ["That Rochefort plans to file a contested penalty-rider appeal stamping a cloud onto Camille's receipt even if redemption succeeds"],
                },
            },
            "cause_and_effect": "Camille revealed Vasseur's 1841 motto and solitary Monday 5:30 PM loft routine -> Because Katarina plants trg_s3_vasseur_litigious_assignment_echo strictly on culpable immortal Vasseur with zero mortals present -> Tuesday's $68,400 proof is armed AND Rochefort's hidden $420,000 Brussels upset bond is exposed ahead of time.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_etienne_vasseur",
                    "obvious_cliche_reaction": "Turn glassy-eyed and hand Katarina the June wire receipt right there on the spot.",
                    "original_chosen_reaction": "Keep his proud 1841 Creole factor intelligence sharp, refuse to hand over his ledger early, defend his conditional loyalty to Delacroix's 1841 Charter, and dryly warn Katarina about Rochefort's Brussels upset letter before dismissing her.",
                    "new_light_reframe": "Exemplifies intellectual compulsion craft: pride and intelligence stay wholly intact while setting up Tuesday's explosive courtroom collision.",
                    "voice_fingerprint_check": "Old-school 1841 Creole cotton factor speaking in bayou damp, vellum, and hoist-gate mottos.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clean, surgical execution without touching an innocent human mind feels sharper and far more gratifying than Beat 3's sloppy cellar tricks ever did.",
                    "whole_life_pressure": "Must brief Camille, Helena, and uncompelled Maître Broussard immediately on Rochefort's $420,000 Brussels upset letter.",
                    "sensory_perceptions": {
                        "sight": "Amber bayou light glinting off Vasseur's brass-bound 1841 ledger clasps.",
                        "hearing": "Vasseur's brisk boots descending iron exterior stairs over soft evening rain.",
                        "touch_and_kinesthetics": "Cool rain mist blowing through open cypress hoist shutters across her scarred left palm.",
                        "smell": "Wet cypress, bayou marsh grass, and dry tobacco leaf.",
                        "taste": "Damp evening river air.",
                    },
                    "triggered_memories": ["Planting Pieter De Vries's guild rule in River Street Hotel's empty mezzanine three days ago."],
                    "emotions": {
                        "surface_emotion": "cool_surgical_composure",
                        "hidden_underlying_emotion": "taut_strategic_alertness_over_rocheforts_brussels_bond",
                    },
                    "needs": ["Get straight back to Camille's workshop", "Help Broussard time Article 2652 ahead of Rochefort's Brussels upset bid"],
                    "intentions": "Await player move returning to Camille's studio to verify Savannah's $245,000 wire and coordinate Broussard's Tuesday sequence.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Relief that zero mortals stepped near the timber blends with sharp tactical focus over Antwerp's $420,000 Brussels bond.",
                    "whole_life_pressure": "Watching the bayou towpath in dusk rain while keeping one eye on Katarina's freshly healed ribs.",
                    "sensory_perceptions": {
                        "sight": "Vasseur's black umbrella moving swiftly down the shell towpath toward Esplanade.",
                        "hearing": "Bayou reeds rustling in cool dusk wind.",
                        "touch_and_kinesthetics": "Damp wool coat heavy across his scarred shoulders.",
                        "smell": "Wet cypress and brackish marsh water.",
                        "taste": "Cool Gulf drizzle.",
                    },
                    "triggered_memories": ["Standing stairwell guard at River Street Hotel in Beat 152 so zero Savannah clerks wandered into the corridor."],
                    "emotions": {
                        "surface_emotion": "calm_tactical_precision",
                        "hidden_underlying_emotion": "quiet_admiration_for_how_cleanly_katarina_honors_the_new_rules",
                    },
                    "needs": ["Bring the Brussels upset-bond intelligence straight to Maître Broussard and Camille"],
                    "intentions": "Escort Katarina briskly back to the Garden District before evening rain thickens.",
                    "internal_monologue": "Clean as glass, zero bystanders, and now we know Rochefort packed a four-hundred-twenty-thousand Brussels hammer for Exception One. Time to see how fast Simone Broussard can file Article 2652.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_broussard",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-five years of Orleans Parish civil-law pride sharpen as she verifies Savannah's spotless $245,000 cashier's wire.",
                    "whole_life_pressure": "Skipping her sister's Christmas gumbo prep to finish formatting Tuesday's Article 2652 petition cleanly.",
                    "sensory_perceptions": {
                        "sight": "Green bank-wire clearance code confirming $245,000 settled inside her Royal Street IOLTA escrow account.",
                        "hearing": "Rain tapping softly against her Royal Street office shutters.",
                        "touch_and_kinesthetics": "Heavy fountain pen warm in her fingers.",
                        "smell": "Fresh laser toner, old law leather, and dark roast coffee.",
                        "taste": "Warm café au lait.",
                    },
                    "triggered_memories": ["Winning her first disputed French Quarter heirship fight in 2004 on one overlooked Civil Code clause."],
                    "emotions": {
                        "surface_emotion": "brisk_creole_satisfaction",
                        "hidden_underlying_emotion": "fierce_excitement_testing_article_2652_against_european_bankers",
                    },
                    "needs": ["Coordinate final Tuesday courtroom sequence with Camille, Helena, and Katarina tonight"],
                    "intentions": "Bring the certified $245,000 cashier's draft and Article 2652 brief straight to Camille's studio at 8:15 PM.",
                    "internal_monologue": "Two hundred forty-five thousand cleared to the penny from Georgia and Tulane without one messy string attached. Now let us see how Antwerp answers Louisiana Civil Code Article 2652 tomorrow.",
                    "offscreen_activity": "Uncompelled Maître Simone Broussard draws the certified $245,000 Orleans Parish cashier's check off Savannah's cleared wire and drives to Camille's studio with her finished Article 2652 brief.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_166_script},
        "player_handoff": {
            "active_dilemma": "trg_s3_vasseur_litigious_assignment_echo is cleanly armed strictly on culpable immortal Etienne Vasseur with zero mortals touched, yet Vasseur tipped off that Sebastian Rochefort already holds a $420,000 Brussels upset bond to trip Exception 1 Tuesday noon.",
            "prompt": "Returning to Camille's consecrated 1842 studio at 8:15 PM CST where uncompelled Maître Broussard awaits with the certified $245,000 cashier's draft and Savannah on the wire, how do you lock Tuesday's exact redemption timing?",
        },
    }

    # =========================================================================
    # BEAT 167: Camille's 1842 Studio - The Litigious Redemption Brief
    # =========================================================================
    move_167 = (
        "Advancing two hours and forty-five minutes to Monday night at 8:15 PM CST (9:15 PM EST) "
        "inside Dr. Camille Bouchard-Dupre's lamp-lit 1842 studio, I lay out Etienne Vasseur's "
        "exact Brussels upset-bond warning openly beside uncompelled Maître Simone Broussard's "
        "certified `$245,000` cashier's draft and Article 2652 brief while Arthur Pendelton, "
        "Lukas Steiner, and Marcel listen from Savannah. Confirming that Camille holds the "
        "written Exception Two off-switch card cleanly beside Adeline's bronze counter-seal and "
        "Helena's sapphire brooch, I ask Maître Broussard straight how Louisiana statutory timing "
        "cuts off Rochefort's `$420,000` Brussels credit-bid before bidding can legally open."
    )

    beat_167_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - NIGHT (MONDAY, DEC 21, 2026 - 8:15 PM CST / 9:15 PM EST)\n\n"
        "A crisp pale-blue Orleans Parish certified cashier's check for `$245,000` rests beside "
        "Camille's folded Exception Two card, Helena's sapphire brooch, and Adeline's bronze "
        "counter-seal. Uncompelled Maître Simone Broussard taps her fountain pen briskly on "
        "Louisiana Civil Code Article 2652 while Arthur Pendelton's calm Georgia baritone hums "
        "clear through the brass speaker. "
        + sc(
            "W",
            "object",
            "obj_article_2652_redemption_brief",
            50,
            {
                "spatial_location": "broussard_leather_court_folio",
                "physical_condition": "notarized_louisiana_civil_code_2652_petition_paired_with_certified_245000_cashiers_draft_and_savannah_conflict_wire",
                "ownership_possession": "held_by_uncompelled_maitre_simone_broussard_for_tuesday_1145am_sheriff_sale",
            },
            "Uncompelled Maître Simone Broussard paired Savannah's cleared $245,000 cashier's draft with her Louisiana Civil Code Article 2652 litigious redemption brief",
        )
        + "\n\nBROUSSARD\n"
        "A four-hundred-twenty-thousand-dollar Brussels judicial upset letter? Thank heaven "
        "you learned that tonight instead of standing slack-jawed on Perdido Street at eleven-fifty! "
        "Listen closely to exact Louisiana Civil Code sequence: an upset credit-bid only operates "
        "once the sheriff opens competitive auction bidding. The exact second your witness states "
        "sixty-eight thousand four hundred dollars onto the official auction tape AND enters "
        "the June ninth transfer receipt, I slap Article 2652 directly onto Deputy Raynaud's "
        "podium alongside Arthur's certified Savannah conflict-of-interest record!\n"
        "Under Article 2652, a valid litigious redemption extinguishes the underlying debt "
        "instantly BEFORE competitive upset bidding can open. Our two hundred forty-five "
        "thousand covers sixty-eight thousand four hundred plus statutory interest with one "
        "hundred sixty-eight thousand left over for court registry escrow!\n\n"
        "ARTHUR (V.O.)\n"
        "And Lukas Steiner and I just stamped our certified Chatham County appellate packet "
        "proving Sebastian Rochefort is a live adverse litigant inside Docket 1919-B, Maître "
        "Broussard! That satisfies Louisiana's statutory definition of a contested litigious "
        "right down to the comma!\n\n"
        "MARCEL (V.O.)\n"
        "Tell Doctor Bouchard-Dupre my seventy-five thousand cleared without a hiccup, Helena, "
        "and if that Belgian banker tries waving Brussels stationery tomorrow, remind him "
        "Georgia cash does not bounce!\n\n"
        "Uncompelled Dr. Camille Bouchard-Dupre holds up Katarina's handwritten Exception Two "
        "card beside Adeline's bronze seal, reading the release line steadily aloud. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "emotional": "sharp_tactical_solidarity -> unshakable_daylight_readiness",
                "knowledge_gained": "holds_written_exception_2_release_phrase_and_cleared_245000_draft_for_tuesday",
            },
            "Camille verified Katarina's written Exception 2 release phrase and Savannah's cleared $245,000 cashier's draft",
        )
        + "\n\nCAMILLE\n"
        "'Bayou St. John, June 1842, Square and Paid.' You kept your word down to the letter, "
        "Katarina Petrova: zero innocent clerks touched, and I hold the exact release phrase in "
        "my own hand right beside Helena's brooch. The instant Maître Broussard lodges our "
        "cashier's check, Helena and I speak those words so Etienne Vasseur walks off Perdido "
        "Street completely free.\n\n"
        "HELENA\n"
        "Sixteen hours until noon Tuesday. Sleep here behind your consecrated iron, Camille; "
        "we meet at eight-thirty sharp tomorrow morning before Perdido Street opens."
    )

    beat_167 = {
        "turn_metadata": {
            "beat_id": 167,
            "scene_title": "The Litigious Redemption Brief",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-22T02:15:00Z",
            "in_world_day_label": "Monday, Dec 21, 2026 - 8:15 PM CST / 9:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 166 (2026-12-21T23:30:00Z -> 2026-12-22T02:15:00Z, Mon Dec 21 8:15 PM CST / 9:15 PM EST). 15h 45m remain to Tue Dec 22 noon auction.",
            "why_cut_here": "Pays off Beat 163's open-cards oath cleanly (Camille reads the written Exception 2 card aloud), locks in the exact statutory mechanics uniting Article 2652 with Savannah's certified $245,000 wire and Arthur/Lukas's litigious-right packet, and brings the team cleanly to Tuesday morning's countdown.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Camille need Broussard and Arthur to verify that Article 2652 legally cuts off Rochefort's $420,000 Brussels upset credit-bid before competitive bidding opens.",
                    "what_if_they_fail": "If Rochefort's upset bid opens first, $245,000 loses by $175,000 and Camille loses her 1842 studio.",
                    "why_now": "Fifteen hours and forty-five minutes remain to Tuesday noon; every exhibit must be stamped tonight.",
                },
                "value_charge_flip": "legal_readiness: exposed_to_upset_bid -> synchronized_statutory_counterstrike_armed",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (15h 45m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (40h 45m to Wed Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (4d 15h 45m to Dec 26); trg_s3_vasseur_litigious_assignment_echo (15h 45m armed).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning Tuesday depends on split-second synchronization between Vasseur's disclosure, Broussard's Article 2652 filing, and Camille's Exception 2 release; SHOULD: Uncompelled legal precision and shared trust outperform Antwerp's $420,000 financial bludgeon.",
            "pressure_and_dilemma": "Even a ten-second hesitation on Perdido Street lets Rochefort open competitive bidding at $420,000, while triggering Exception 2 early stops Vasseur before the June wire slip hits the sheriff's tape.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "15h 45m to Tuesday noon; $245,000 certified cashier's check and Article 2652 brief are now notarized and ready.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Arthur Pendelton and Lukas Steiner certified Savannah's adverse-litigant packet linking Rochefort directly to Docket 1919-B.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Exception 2 stays 100% spotless across both Savannah and New Orleans.",
                },
                {
                    "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
                    "status": "active_latent",
                    "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
                    "interaction_or_collision": "Camille now holds the written Exception 2 off-switch ('Bayou St. John, June 1842, Square and Paid') paired with Broussard's Article 2652 timing.",
                },
            ],
            "who_knows_what": {
                "npc_simone_broussard": {
                    "knows": [
                        "Savannah's $245,000 cashier's draft cleared cleanly alongside Arthur and Lukas's adverse-litigant packet",
                        "Sebastian Rochefort plans to wave a $420,000 Brussels upset credit-bid letter tomorrow",
                    ],
                    "falsely_believes": ["Vasseur is simply an estranged Creole broker who may blurt out the June price out of injured pride against Belgian bankers"],
                    "hides": ["Quiet awe at how seamlessly Savannah's lawyers backed up a New Orleans stranger"],
                    "must_not_know": ["That Katarina planted trg_s3_vasseur_litigious_assignment_echo on Etienne Vasseur"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "She holds the exact written Exception 2 off-switch phrase alongside her bronze counter-seal and Helena's brooch",
                        "Article 2652 cuts off Antwerp's upset bid if lodged immediately after Vasseur enters the $68,400 slip",
                    ],
                    "falsely_believes": ["Tomorrow's battle is purely legal and financial inside Perdido Street Courthouse"],
                    "hides": ["Quiet warmth realizing she is no longer fighting Henri Delacroix alone"],
                    "must_not_know": ["That Olivier Lemaire will knock outside her gate at 8:40 AM tomorrow with news that three Tulane trustees will watch the sale"],
                },
            },
            "cause_and_effect": "Vasseur inadvertently tipped off Rochefort's $420,000 Brussels upset bond -> Because Broussard, Arthur, and Lukas lock Article 2652 onto the exact second Vasseur speaks while Camille holds Exception 2 -> Savannah and New Orleans enter Tuesday morning synchronized down to the second.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_broussard",
                    "obvious_cliche_reaction": "Declare victory prematurely because the $245,000 wire arrived.",
                    "original_chosen_reaction": "Focus with surgical civil-code urgency on the exact procedural instant where Article 2652 cuts off competitive upset bidding before Rochefort's Brussels letter can open.",
                    "new_light_reframe": "Grounds tomorrow's climax in genuine Louisiana civil-law mechanics.",
                    "voice_fingerprint_check": "Sharp Creole litigator cutting straight to statutory sequence and escrow registry numbers.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Camille read the Exception 2 release card aloud with steady trust confirms that sharing the lever makes an alliance stronger, not weaker.",
                    "whole_life_pressure": "Must be back at Camille's iron gate by 8:30 AM CST tomorrow before walking onto Perdido Street Courthouse steps.",
                    "sensory_perceptions": {
                        "sight": "Pale-blue certified cashier's check gleaming beside Helena's sapphire brooch and Adeline's bronze counter-seal.",
                        "hearing": "Marcel's warm Georgia laugh fading cleanly off the speaker.",
                        "touch_and_kinesthetics": "Dry evening warmth radiating from Camille's small cast-iron stove.",
                        "smell": "Vervain tea, printer ink, and wet gardenia leaves.",
                        "taste": "Clean herbal steam.",
                    },
                    "triggered_memories": ["Setting Beat 64's bolted brass sill into Forsyth parlor knowing trust runs two ways."],
                    "emotions": {
                        "surface_emotion": "composed_focused_resolve",
                        "hidden_underlying_emotion": "quiet_anchored_satisfaction_at_keeping_every_promise_clean",
                    },
                    "needs": ["Keep Tuesday morning's courthouse timeline tight", "Brace for any last-minute Delacroix ambush before noon"],
                    "intentions": "Await player move advancing to Tuesday morning at 8:40 AM CST outside Camille's workshop.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady respect watching Broussard and Camille treat Katarina as a trusted equal rather than a dangerous mercenary.",
                    "whole_life_pressure": "Checking Tuesday morning transit routes from Garden District to Perdido Street Civil District Court.",
                    "sensory_perceptions": {
                        "sight": "Broussard sliding the certified $245,000 draft cleanly into her red leather folio.",
                        "hearing": "Rain easing to soft mist over Garden District oaks.",
                        "touch_and_kinesthetics": "Cool silver pocket watch lid closed beneath his thumb.",
                        "smell": "Old law vellum and lemon vervain.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing beside Beatrice Moreau in Savannah while thirty merchants blocked Vienna's archive lien."],
                    "emotions": {
                        "surface_emotion": "granite_quiet_readiness",
                        "hidden_underlying_emotion": "watchful_suspicion_that_delacroix_has_one_more_non_magical_knife_before_noon",
                    },
                    "needs": ["Guard tomorrow morning's walk to Perdido Street Courthouse"],
                    "intentions": "Return to Royal Street with Katarina for rest and meet Helena and Camille at 8:30 AM sharp.",
                    "internal_monologue": "Everything on paper is razor-sharp, which is exactly when Henri Delacroix stops talking about law and starts leaning on somebody's mortal reputation. Stay sharp tomorrow morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_olivier_lemaire",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "100% uncompelled since Beat 141 and fiercely determined to avoid eye contact with Katarina while proving his value to Henri Delacroix.",
                    "whole_life_pressure": "Delivering final Tuesday morning courtesy notices to three Tulane Historic Preservation trustees before stopping outside Camille's iron gate at 8:40 AM.",
                    "sensory_perceptions": {
                        "sight": "Three cream Tulane trustee seating confirmations stacked beside Camille's morning auction docket.",
                        "hearing": "Distant Canal Street tram humming through mist.",
                        "touch_and_kinesthetics": "Gloved hand crisp around his silver-tipped folio.",
                        "smell": "Wet pavement and dark wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Wincing in Beat 141 when Helena's dividers dissolved Katarina's compulsion in front of Maître Broussard."],
                    "emotions": {
                        "surface_emotion": "clipped_icy_professionalism",
                        "hidden_underlying_emotion": "bitter_determination_never_to_look_katarina_in_the_eye_again",
                    },
                    "needs": ["Rattle Camille's academic standing before Tuesday noon without crossing her consecrated gate by a single millimeter"],
                    "intentions": "Stand six inches back on public slate at 8:40 AM tomorrow and hand Camille the Tulane trustee attendance roster.",
                    "internal_monologue": "Keep eyes on the iron latch, never on Katarina Petrova. Let Doctor Bouchard-Dupre discover before breakfast that her own Tulane department chair will be watching Antwerp auction her workshop.",
                    "offscreen_activity": "Uncompelled Olivier Lemaire confirms three Tulane Historic Preservation trustees will attend Tuesday's 11:45 AM sheriff's sale on Perdido Street and prepares a courtesy attendance notice to drop outside Camille's iron gate at 8:40 AM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_167_script},
        "player_handoff": {
            "active_dilemma": "Article 2652, Savannah's certified $245,000 cashier's draft, and Camille's written Exception 2 off-switch are fully synchronized fifteen hours before Tuesday noon's sheriff's sale.",
            "prompt": "Advancing to Tuesday morning, December 22 at 8:40 AM CST inside Camille's storm-lit 1842 Garden District studio three hours before Perdido Street opens, how do you react when Olivier Lemaire taps six inches outside the iron gate?",
        },
    }

    # =========================================================================
    # BEAT 168: Camille's Iron Gate - Three Hours to the Gavel
    # =========================================================================
    move_168 = (
        "Advancing twelve hours and twenty-five minutes to Tuesday morning, December 22 at 8:40 "
        "AM CST as heavy winter storm clouds gather above the Garden District three hours and "
        "twenty minutes before the noon auction gavel, I step into Camille's wet brick courtyard "
        "beside Gabriel, Helena, and Dr. Camille Bouchard-Dupre as uncompelled Olivier Lemaire "
        "raps cleanly six inches outside the wrought-iron gate. Keeping my hands open at my "
        "sides and leaving Lemaire's wary averted gaze strictly untouched, I watch calmly as "
        "he slides Henri Delacroix's morning surprise through the iron magnolias to test "
        "Camille's nerve."
    )

    beat_168_script = (
        "EXT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRON GATE - MORNING (TUESDAY, DEC 22, 2026 - 8:40 AM CST)\n\n"
        "Lead-gray Gulf clouds hang low over wet magnolia trees. Standing scrupulously six "
        "inches outside the consecrated threshold with his gaze locked strictly on the forged "
        "iron latch rather than Katarina's eyes, uncompelled Olivier Lemaire slides a cream "
        "courthouse seating sheet through the brass mail slot. "
        + sc(
            "M",
            "person_or_agent",
            "npc_olivier_lemaire",
            25,
            {
                "location": "nola_camille_workshop",
                "emotional": "clipped_icy_professionalism -> razor_guarded_creole_malice",
                "knowledge_gained": "delivered_tulane_trustee_attendance_list_honoring_exception_1_by_six_inches",
            },
            "Uncompelled Olivier Lemaire stood six inches outside Camille's consecrated gate to deliver Henri Delacroix's Tulane trustee intimidation list",
        )
        + "\n\nLEMAIRE\n"
        "Good morning, Doctor Bouchard-Dupre, Mademoiselle Helena, and Madame Petrova; do "
        "notice my heels remain six exact inches on public Orleans Parish slate, honoring "
        "Grafin von Sternberg's Exception One. Executor Delacroix sends a courtesy roster "
        "ahead of eleven-forty-five on Perdido Street. Three senior members of Tulane's "
        "Historic Preservation Board, including your own Department Dean, accepted Antwerp's "
        "invitation to inspect the municipal foreclosure of an 1842 Creole ironwork landmark.\n"
        "Sign our Third Co-Executor Recusal Waiver before eleven-thirty, Doctor, and Scheldt-Gulf "
        "cancels the sheriff's bell privately before your dean even steps off St. Charles Avenue. "
        "Refuse, and your university watches your workshop gavelled away in public rain.\n\n"
        "For two sharp seconds, uncompelled Camille goes white-hot around the collar as she "
        "reads her own department dean's printed name; then she folds the cream roster cleanly "
        "in half and snaps her hand-forged steel deadbolt latch shut with ringing finality. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            50,
            {
                "emotional": "unshakable_daylight_readiness -> incandescent_unbroken_creole_defiance",
                "knowledge_gained": "delacroix_invited_three_tulane_preservation_trustees_including_her_dean_to_perdito_street",
            },
            "Uncompelled Camille rejected Delacroix's academic humiliation threat outright and refused to sign the recusal waiver",
        )
        + "\n\nCAMILLE\n"
        "Tell Henri Delacroix I appreciate the free audience, Monsieur Lemaire! My dean spent "
        "three years lecturing graduate students on predatory offshore real-estate syndicates "
        "eating historic Creole workshops! Wait until she sits on Perdido Street and hears "
        "Antwerp try to collect four hundred twenty thousand on a sixty-eight-thousand-dollar "
        "June tax certificate! Keep walking before you catch cold on my sidewalk!\n\n"
        "Lemaire's gloved knuckles tighten one millimeter on his silver folio at Camille's "
        "exact `$68,000` number before he inclines his head stiffly and walks briskly down the "
        "wet banquette.\n\n"
        "HELENA\n"
        "Did you see his shoulders twitch when you mentioned sixty-eight thousand, Camille? "
        "Pure social bullying because they cannot cross your sill and they think Katarina will "
        "panic and bend a trustee's mind to trip Exception Two.\n\n"
        "GABRIEL\n"
        "Zero trustees touched, zero clerks touched. Maître Broussard meets us on Perdido "
        "Street steps at eleven-thirty-five sharp with the certified cashier's check. Grab "
        "your umbrella, Doctor; let us go give your dean a civil-law lecture she never forgets."
    )

    beat_168 = {
        "turn_metadata": {
            "beat_id": 168,
            "scene_title": "Three Hours to the Gavel",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-22T14:40:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 - 8:40 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 25 minutes",
            "calendar_check": "Advances monotonically +12h 25m from Beat 167 (2026-12-22T02:15:00Z -> 2026-12-22T14:40:00Z, Tue Dec 22 8:40 AM CST). 3h 20m remain to Tue Dec 22 noon auction.",
            "why_cut_here": "Escalates human/social stakes right before the courthouse climax via a grounded prestige-TV pressure play (Delacroix bringing Camille's own Tulane Dean to watch the foreclosure!), proves Lemaire learned from Beat 141 (refusing eye contact!), and lets Camille's fierce defiance inadvertently alert Lemaire that Savannah already knows the $68,000 figure.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delacroix and Lemaire want Camille to sign the recusal waiver before 11:30 AM to spare her Tulane career, or provoke Katarina into compelling a trustee; Camille refuses to fold.",
                    "what_if_they_fail": "If Article 2652 falters on Perdido Street, Camille loses BOTH her consecrated 1842 studio AND her academic credibility in front of her own dean.",
                    "why_now": "Three hours and twenty minutes remain to the noon sheriff's gavel.",
                },
                "value_charge_flip": "personal_exposure: private_estate_battle -> public_professional_crucible",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (3h 20m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (28h 20m to Wed Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (4d 3h 20m to Dec 26); trg_s3_vasseur_litigious_assignment_echo (3h 20m armed).",
                "someone_behaves_badly": "Camille loses her temper for two fierce seconds and throws the '$68,000' figure straight into Olivier Lemaire's face, tipping the Quarter Syndicate that Savannah already uncovered Antwerp's real June purchase price.",
            },
            "core_problem": "IS: Delacroix weaponizes Camille's mortal career and Tulane Dean while honoring Exception 1 to the millimeter, AND Camille's angry slip just warned Lemaire they know about $68,000; SHOULD: Courage in open daylight must defeat social humiliation without touching a single mortal trustee.",
            "pressure_and_dilemma": "Camille's fiery refusal keeps her dignity intact, yet Lemaire now walks straight back to Delacroix and Rochefort knowing Savannah traced the June price, ensuring Delacroix brings his 1841 Wharf Charter and Rochefort's Brussels upset bond locked and loaded.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "3h 20m to Tuesday noon's sheriff's sale; Delacroix escalates by inviting three Tulane Preservation trustees onto Perdido Street steps.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "28h 20m to Wednesday's Geneva censure sitting.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Lemaire honors Exception 1 by six exact inches while fishing for an Exception 2 mortal-compulsion blunder.",
                },
                {
                    "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
                    "status": "active_latent",
                    "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
                    "interaction_or_collision": "Armed for 11:45 AM; Camille's angry mention of $68,000 alerts Lemaire that Savannah dug into June's sale, guaranteeing Delacroix keeps his 1841 Charter close.",
                },
            ],
            "who_knows_what": {
                "npc_olivier_lemaire": {
                    "knows": [
                        "Camille refused recusal outright despite her Tulane Dean attending",
                        "Camille already knows Antwerp paid around $68,000 for the June 2026 tax certificate",
                    ],
                    "falsely_believes": ["Savannah simply found the approximate number in parish archives without holding the actual wire slip"],
                    "hides": ["Cold alarm hurrying back to warn Delacroix and Rochefort that Savannah plans an Article 2652 challenge"],
                    "must_not_know": ["That Katarina planted trg_s3_vasseur_litigious_assignment_echo on Etienne Vasseur yesterday dusk"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Her own Tulane Historic Preservation Dean and two board trustees will sit on Perdido Street steps at 11:45 AM",
                        "She holds the Exception 2 release card, Adeline's bronze counter-seal, and Helena's Beat 1 sapphire brooch",
                    ],
                    "falsely_believes": ["Her sharp rebuke merely rattled Lemaire rather than alerting Delacroix to tighten his Exception 1 defense"],
                    "hides": ["Tight stomach dread knowing her academic career is watching alongside her great-grandmother's deed"],
                    "must_not_know": ["That Delacroix will carry his authentic 1841 Bayou St. John Wharf Charter straight onto Perdido Street steps"],
                },
            },
            "cause_and_effect": "Delacroix invites Camille's Tulane Dean to watch the foreclosure -> Because Camille defies Lemaire fiercely and drops the $68,000 figure aloud -> Both sides march toward Perdido Street Courthouse completely awake and locked for collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Freeze quietly in polite perfection without making a single human mistake.",
                    "original_chosen_reaction": "Burn with fierce Creole outrage at her own dean being dragged into Antwerp's trap and hurl the $68,000 number straight at Lemaire, proving she is a vivid, hot-blooded human with real stakes who accidentally tips her hand by half a beat.",
                    "new_light_reframe": "Makes Delacroix's readiness with Exception 1 on Perdido Street feel 100% earned and causally inevitable.",
                    "voice_fingerprint_check": "Passionate Tulane architectural ironwork conservator refusing to cower in front of academic politics.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clocks instantly that Lemaire heard '$68,000' and will warn Delacroix before 11:30 AM, yet admires Camille's unvarnished fire far too much to scold her.",
                    "whole_life_pressure": "Three hours and twenty minutes until Perdido Street's auction bell; every piece of Tuesday's timing must land cleanly.",
                    "sensory_perceptions": {
                        "sight": "Lemaire's averted eyes locked strictly on the black wrought-iron latch six inches outside the sill.",
                        "hearing": "Heavy steel deadbolt snapping shut under Camille's gloved hand.",
                        "touch_and_kinesthetics": "Cool storm wind tugging her wool collar; Beat 59 scarred palm calm at her side.",
                        "smell": "Wet slate, gardenia bark, and coming Gulf rain.",
                        "taste": "Sharp humid storm air.",
                    },
                    "triggered_memories": ["Watching Margot Beauchamp refuse to blink when Vienna slapped a lien onto Whitaker Archive."],
                    "emotions": {
                        "surface_emotion": "steady_razor_alertness",
                        "hidden_underlying_emotion": "fierce_protective_respect_for_camilles_unbroken_spine",
                    },
                    "needs": ["Prepare for Delacroix bringing his 1841 Charter onto Perdido Street", "Keep zero mortals compelled around the Tulane trustees"],
                    "intentions": "Await player move advancing to Orleans Parish Civil District Courthouse steps at 11:35 AM CST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Noticed Lemaire's gloved twitch at '$68,000' instantly and already calculates how fast Delacroix will reinforce Vasseur.",
                    "whole_life_pressure": "Checking storm timing and Perdido Street courthouse entries before 11:35 AM.",
                    "sensory_perceptions": {
                        "sight": "Lemaire striding fast toward a waiting black town car on Prytania Street.",
                        "hearing": "Distant thunder rolling low off Lake Pontchartrain.",
                        "touch_and_kinesthetics": "Closed silver pocket watch solid inside his palm.",
                        "smell": "Rain-damp wool and wet brick.",
                        "taste": "Cool storm air.",
                    },
                    "triggered_memories": ["Facing Henrik Lindholm and Prague guards in cold pre-dawn mist on Tybee Dock."],
                    "emotions": {
                        "surface_emotion": "calm_protective_steadiness",
                        "hidden_underlying_emotion": "sharp_readiness_expecting_exception_1_to_fire_within_seconds_on_perdido_street",
                    },
                    "needs": ["Keep Helena, Camille, and Broussard tight together walking onto Perdido Street"],
                    "intentions": "Walk out to the courthouse car beside Katarina, Helena, and Camille.",
                    "internal_monologue": "Lemaire heard sixty-eight thousand, which means Delacroix walks onto Perdido Street holding that 1841 Wharf Charter in his breast pocket. Good; let them collide straight into Simone Broussard's clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Creole instincts go razor-cold the instant Olivier Lemaire phones in Camille's '$68,000' remark.",
                    "whole_life_pressure": "Preparing his coat pocket for Perdido Street's 11:45 AM auction while monitoring Vienna's morning wire from Alois Gruber.",
                    "sensory_perceptions": {
                        "sight": "The authentic 1841 Bayou St. John Wharf Charter sliding neatly inside his charcoal silk waistcoat.",
                        "hearing": "Olivier Lemaire's clipped voice crackling urgently over his mobile receiver.",
                        "touch_and_kinesthetics": "Silver cane head cool against gloved fingers.",
                        "smell": "Rain-soaked magnolia courtyard and fine cologne.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Etienne Vasseur's prickly Creole glare yesterday when Sebastian Rochefort dismissed Louisiana factors."],
                    "emotions": {
                        "surface_emotion": "silk_cold_creole_command",
                        "hidden_underlying_emotion": "sharp_suspicion_that_katarina_spoke_to_vasseur_last_night",
                    },
                    "needs": ["Keep the 1841 Wharf Charter and Rochefort's Brussels upset bond ready the instant Vasseur steps near the podium", "Prepare a contested penalty-rider appeal even if Broussard triggers redemption"],
                    "intentions": "Meet Sebastian Rochefort and Etienne Vasseur on Perdido Street steps at 11:30 AM sharp with both legal hammers ready.",
                    "internal_monologue": "Sixty-eight thousand? So Savannah found our June price, and Katarina almost certainly paid Etienne a quiet visit along the bayou. Bring the 1841 Charter AND draft a contested penalty appeal, Sebastian; even if Camille keeps her roof, we stamp a cloud straight onto her receipt for Vienna.",
                    "offscreen_activity": "Alerted by Olivier Lemaire's call, Henri Delacroix tucks his authentic 1841 Bayou St. John Wharf Charter inside his waistcoat and instructs Sebastian Rochefort to draft an immediate contested penalty-rider appeal notice for Tuesday noon.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_168_script},
        "player_handoff": {
            "active_dilemma": "Delacroix brought Camille's Tulane Dean onto Perdido Street to break her nerve, and Camille's fiery '$68,000' retort just alerted Lemaire that Savannah traced June's sale price, putting Delacroix and Rochefort on hair-trigger alert.",
            "prompt": "Advancing to Tuesday 11:35 AM CST on the rain-darkened marble steps of Orleans Parish Civil District Courthouse on Perdido Street twenty-five minutes before the gavel, how do you take your place beside Camille, Helena, Gabriel, and Maître Broussard?",
        },
    }

    return [
        (move_165, beat_165),
        (move_166, beat_166),
        (move_167, beat_167),
        (move_168, beat_168),
    ]


def _build_beats_169_to_172() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 169-172: Perdido Street Courthouse pre-auction standoff before Camille's
    Tulane Dean; live firing of trg_s3_vasseur_litigious_assignment_echo colliding instantaneously
    with Delacroix's 1841 Charter and Rochefort's $420,000 Brussels upset bond (Exception 1);
    uncompelled Broussard's Article 2652 strike paired with Camille and Helena's Exception 2
    dissolution saving the 1842 studio at the steep cost of a Contested Penalty Escrow stamp
    wired straight to Gruber; and Chunk 13's second earned consensual adult sensual sequence
    fading cleanly into Wednesday dawn's Geneva censure grab."""

    # =========================================================================
    # BEAT 169: Perdido Street Courthouse - The Steps of Perdido Street
    # =========================================================================
    move_169 = (
        "Advancing two hours and fifty-five minutes to Tuesday at 11:35 AM CST inside the high "
        "rain-streaked marble auction gallery of Orleans Parish Civil District Courthouse on "
        "Perdido Street, twenty-five minutes before the noon gavel, I stand openly under my "
        "true legal name beside Dr. Camille Bouchard-Dupre, Sovereign Eighth Peer Helena, "
        "Gabriel, and uncompelled Maître Simone Broussard without glancing once toward the "
        "mortal sheriff's deputy or Camille's watching Tulane Preservation Dean. Holding my "
        "Beat 59 scarred left palm resting calmly over my dark wool sleeve, I meet Henri "
        "Delacroix, Sebastian Rochefort, uncompelled Olivier Lemaire, and Etienne Vasseur "
        "across the brass auction rail as Deputy Raynaud checks the municipal wall clock."
    )

    beat_169_script = (
        "INT. ORLEANS PARISH CIVIL DISTRICT COURTHOUSE - AUCTION GALLERY - DAY (TUESDAY, DEC 22, 2026 - 11:35 AM CST)\n\n"
        "Rain sheets down tall arched courthouse glass above damp marble benches. Uncompelled "
        "Civil Sheriff's Deputy Auctioneer Raynaud checks his heavy brass gavel at the podium "
        "while Tulane Preservation Dean Arlene Fontenot sits rigid in the second gallery row "
        "beside two watchful trustees. Across the brass rail, Henri Delacroix rests gloved "
        "fingers over his silver cane beside Sebastian Rochefort, averted-eyed Olivier Lemaire, "
        "and Etienne Vasseur clutching his brass-bound 1841 ledger. "
        + sc(
            "W",
            "location",
            "nola_civil_district_courthouse",
            50,
            {
                "atmosphere": "rain_lit_marble_auction_gallery_twenty_five_minutes_before_noon_gavel",
                "access_security": "public_orleans_parish_sheriff_sale_attended_by_uncompelled_tulane_trustees_and_counsel",
            },
            "Both factions assembled under public daylight inside Orleans Parish Civil District Courthouse ahead of Tuesday noon's $420,000 sheriff's sale",
        )
        + "\n\nROCHEFORT\n"
        "Punctual to the minute, Katarina Petrova, and how refreshing to see Doctor "
        "Bouchard-Dupre's own Tulane Dean seated behind you so New Orleans can witness "
        "clean Antwerp procedure. Ten minutes until Deputy Raynaud calls Parcel 1842-GD. "
        "My quiet offer still sits warm in Olivier's hand, Doctor: sign the Third Co-Executor "
        "Recusal Waiver right now, and I withdraw this writ before your university hears one "
        "embarrassing syllable about delinquent 1924 wharf taxes.\n\n"
        "CAMILLE\n"
        "Save your Flemish solicitude, Monsieur Rochefort; Dean Fontenot already knows how "
        "offshore tax-lien vultures buy historic Creole property for pennies and pad the bill "
        "with fake penalty riders. Keep your waiver dry and wait for the microphone.\n\n"
        "DELACROIX\n"
        "Magnificent Creole spine, Doctor Bouchard-Dupre; Adeline had that exact same flame "
        "in her eye right before 1919 caught up with her. Notice how quiet our bench stays "
        "beside Deputy Raynaud, Katarina Petrova. Not one consecrated brick crossed, not one "
        "parish clerk whispered to. Just pure Louisiana civil sale law, unless Georgia "
        "decides to break Exception Two in front of three university trustees.\n\n"
        "Uncompelled Maître Simone Broussard clicks her red leather folio open smoothly beside "
        "the certified `$245,000` pale-blue cashier's draft, adjusting her spectacles without "
        "blinking at Delacroix. "
        + sc(
            "M",
            "person_or_agent",
            "npc_simone_broussard",
            25,
            {
                "location": "nola_civil_district_courthouse",
                "emotional": "brisk_creole_satisfaction -> steel_calm_courtroom_precision",
            },
            "Uncompelled Maître Simone Broussard positioned her Article 2652 brief and certified $245,000 draft beside the sheriff's brass rail",
        )
        + "\n\nBROUSSARD\n"
        "Spare us the sermon on civil law, Henri Delacroix; I was arguing Napoleonic Code "
        "succession sales while your Belgian friend was still polishing cufflinks in Brussels. "
        "Deputy Raynaud, counsel for Respondent Bouchard-Dupre enters formal appearance on "
        "Parcel 1842-GD and reserves statutory pre-bidding motions under Civil Code Article 2652!\n\n"
        "RAYNAUD\n"
        "Appearance logged, Maître Broussard; twelve minutes to call of the docket, keep "
        "both sides behind the brass rail until the red recording light clicks on.\n\n"
        "GABRIEL\n"
        "Look at Henri's left hand hovering right near his waistcoat pocket, Katarina: he "
        "brought the 1841 Charter just like we figured. Twelve minutes; stay steady beside "
        "Simone and let Sebastian speak first."
    )

    beat_169 = {
        "turn_metadata": {
            "beat_id": 169,
            "scene_title": "The Steps of Perdido Street",
            "location_id": "nola_civil_district_courthouse",
            "in_world_timestamp": "2026-12-22T17:35:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 - 11:35 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from Beat 168 (2026-12-22T14:40:00Z -> 2026-12-22T17:35:00Z, Tue Dec 22 11:35 AM CST). 25 minutes remain to noon; 13 minutes to docket call.",
            "why_cut_here": "Sets the marble chessboard on Perdido Street with razor clarity: Camille's Tulane Dean watching live, Delacroix's hand already near his 1841 Charter pocket, uncompelled Broussard reserving Article 2652 on the record, and Vasseur gripping his 1841 ledger right beside Rochefort.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rochefort and Delacroix want Camille to fold before the red recording light clicks on; Broussard and Katarina need Rochefort to place his $420,000 demand on open tape first.",
                    "what_if_they_fail": "Losing the sequence loses Camille's 1842 studio in front of her Tulane Dean and hands Gruber Clause 7 tomorrow.",
                    "why_now": "Deputy Raynaud opens Parcel 1842-GD in thirteen minutes.",
                },
                "value_charge_flip": "courtroom_pressure: tense_approach -> coiled_hair_trigger_standoff",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (25m to Tue Dec 22 noon); trg_s3_atlantic_eighth_seat_governance_audit (25h 25m to Wed Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (4d 25m to Dec 26); trg_s3_vasseur_litigious_assignment_echo (primed to fire at 11:48 AM).",
                "someone_behaves_badly": "Rochefort smoothly twists the knife in front of Camille's Tulane Dean, offering to hide her 'embarrassing delinquent taxes' in exchange for immediate recusal.",
            },
            "core_problem": "IS: Delacroix suspects Vasseur was touched and already hovers near his 1841 Wharf Charter while Tulane's Dean watches every word; SHOULD: Staying 100% lawful and uncompelled lets Vasseur's trigger and Broussard's Article 2652 collide cleanly in open daylight.",
            "pressure_and_dilemma": "Moving before Rochefort reads the $420,000 demand fails to fire Vasseur's rule; hesitating a single beat after Delacroix draws the 1841 Charter lets Rochefort open upset bidding at $420,000.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "25 minutes to Tuesday noon's sheriff's gavel; Parcel 1842-GD opens in thirteen minutes.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Geneva awaits Tuesday's certified parish result ahead of tomorrow's 1:00 PM CET sitting.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Zero innocent mortals touched: Deputy Raynaud, Dean Fontenot, Maître Broussard, and Camille are 100% uncompelled.",
                },
                {
                    "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
                    "status": "active_latent",
                    "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
                    "interaction_or_collision": "Vasseur stands right beside Rochefort holding his brass-bound 1841 ledger; Delacroix's hand hovers over his waistcoat pocket holding Exception 1's 1841 Charter.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "Broussard just reserved statutory pre-bidding motions under Article 2652",
                        "His authentic 1841 Bayou St. John Wharf Charter sits ready inside his waistcoat beside Rochefort's $420,000 Brussels upset bond",
                    ],
                    "falsely_believes": ["Spraying Exception 1 and Rochefort's upset bond will crush Article 2652 before Broussard can tender cash"],
                    "hides": ["Razor suspicion watching Etienne Vasseur's tight grip on his brass-bound 1841 ledger"],
                    "must_not_know": ["That Camille and Helena already hold Katarina's written Exception 2 release phrase to clear Vasseur cleanly"],
                },
                "npc_etienne_vasseur": {
                    "knows": [
                        "His brass-bound 1841 ledger holds the authentic June 9 $68,400 Scheldt-Gulf wire receipt",
                        "Sebastian Rochefort is about to demand $420,000 before Deputy Raynaud's microphone",
                    ],
                    "falsely_believes": ["His tense eagerness to set the true June figure straight on Creole soil is wholly his own wounded dignity"],
                    "hides": ["Prickly resentment watching Rochefort preen in front of Tulane's Dean"],
                    "must_not_know": ["That Katarina planted trg_s3_vasseur_litigious_assignment_echo on him yesterday dusk"],
                },
            },
            "cause_and_effect": "Camille refused Lemaire's academic blackmail at her iron gate -> Because both factions enter Perdido Street Courthouse fully alerted -> The stage locks tight for Beat 170's live trigger firing and instant Exception 1 collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_broussard",
                    "obvious_cliche_reaction": "Wait passively for the immortals to finish trading dramatic speeches.",
                    "original_chosen_reaction": "Cut straight across Delacroix's speech to log her formal Article 2652 pre-bidding reservation directly onto Deputy Raynaud's official court tape.",
                    "new_light_reframe": "Keeps uncompelled mortal legal craft driving the actual courtroom clock.",
                    "voice_fingerprint_check": "Seasoned Orleans Parish civil litigator commanding the sheriff's rail effortlessly.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Spotting Henri Delacroix's gloved fingers brushing his waistcoat pocket confirms Exception 1 will strike within seconds of Vasseur opening his mouth.",
                    "whole_life_pressure": "Must cue Vasseur cleanly at 11:48 AM without speaking a single syllable toward Deputy Raynaud or the Tulane trustees.",
                    "sensory_perceptions": {
                        "sight": "Red recording lamp dark above Deputy Raynaud's brass podium; Delacroix's gloved knuckles grazing his waistcoat.",
                        "hearing": "Rain drumming steady against tall courthouse arches and murmured bench chatter.",
                        "touch_and_kinesthetics": "Cool marble air against her Beat 59 scarred left palm.",
                        "smell": "Wet wool coats, floor wax, and damp limestone.",
                        "taste": "Clean winter rain air.",
                    },
                    "triggered_memories": ["Standing at Beatrice Moreau's oak rail in Beat 154 seconds before Pieter De Vries snapped open his leather case."],
                    "emotions": {
                        "surface_emotion": "ice_still_strategic_command",
                        "hidden_underlying_emotion": "razor_focus_calculating_seconds_between_vasseur_and_broussard",
                    },
                    "needs": ["Fire Vasseur's guild trigger cleanly once Rochefort states $420,000 on tape", "Brace for Delacroix's 1841 Charter counter-strike"],
                    "intentions": "Await player move firing trg_s3_vasseur_litigious_assignment_echo at 11:48 AM CST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her calm razor-bright; her thumb rests lightly over her Beat 1 sapphire brooch tucked inside her coat pocket right beside Camille's hand.",
                    "whole_life_pressure": "Must match Camille's timing on Exception 2 the instant Broussard lays down the certified cashier's check.",
                    "sensory_perceptions": {
                        "sight": "Dean Arlene Fontenot watching sharply from row two behind Camille's steady shoulders.",
                        "hearing": "Deputy Raynaud tapping his brass gavel once to quiet the gallery.",
                        "touch_and_kinesthetics": "Warm gold of her Beat 1 sapphire brooch under her fingertips.",
                        "smell": "Wet wool and lemon vervain.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": ["Holding Clarisse's brass seal beside Marcel's dividers inside Royal Street Archive in Beat 141."],
                    "emotions": {
                        "surface_emotion": "composed_sovereign_readiness",
                        "hidden_underlying_emotion": "fierce_loyalty_standing_beside_her_new_orleans_cousin",
                    },
                    "needs": ["Hold steady until Broussard lodges Article 2652", "Speak Exception 2 in unison with Camille"],
                    "intentions": "Stay shoulder to shoulder with Camille behind Broussard's rail.",
                    "internal_monologue": "Twelve minutes until noon. Let Rochefort show Dean Fontenot how greasy Antwerp's math really is, and then we close the trap cleanly.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Georgia judicial focus inside River Street Exchange keeping Arthur Pendelton and Lukas Steiner's certified appellate fax line hot.",
                    "whole_life_pressure": "Holding Savannah's afternoon docket open so she can transmit Tuesday's certified parish result straight to Henrik Lindholm in Geneva.",
                    "sensory_perceptions": {
                        "sight": "Green encryption lamp glowing on her oak bench beside Arthur Pendelton's stamped conflict-of-interest brief.",
                        "hearing": "Savannah river barges sounding low past Bay Street.",
                        "touch_and_kinesthetics": "Cool brass bell resting beside her left wrist.",
                        "smell": "Polished oak and hot dark coffee.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Hearing Lukas Steiner read serial ANT-1919-74 from Ingrid's gray notebook three days ago."],
                    "emotions": {
                        "surface_emotion": "steel_disciplined_watchfulness",
                        "hidden_underlying_emotion": "quiet_hope_that_orleans_parish_upholds_article_2652_cleanly",
                    },
                    "needs": ["Verify Broussard receives any last-second Savannah certification if Raynaud questions Arthur's packet"],
                    "intentions": "Stand by on the Chatham-Orleans judicial line through the noon hour.",
                    "internal_monologue": "Twelve minutes to noon Central. Come on, Simone Broussard; show Brussels what a real Southern civil-law bench looks like.",
                    "offscreen_activity": "Inside River Street Exchange in Savannah, Magistrate Beatrice Moreau, Arthur Pendelton, Lukas Steiner, Margot Beauchamp, and Marcel monitor the live Orleans Parish clerk wire awaiting the noon gavel.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_169_script},
        "player_handoff": {
            "active_dilemma": "Deputy Raynaud's red recording light is about to click on for Parcel 1842-GD while Henri Delacroix hovers over his waistcoat pocket holding the 1841 Wharf Charter and Camille's Tulane Dean watches from row two.",
            "prompt": "Thirteen minutes later at 11:48 AM CST as Sebastian Rochefort steps to the podium microphone demanding $420,000 cash or foreclosure, how do you fire trg_s3_vasseur_litigious_assignment_echo cleanly without touching a single mortal?",
        },
    }

    # =========================================================================
    # BEAT 170: Perdido Street Courthouse - Sixty-Eight Thousand Four Hundred (TRIGGER #1 FIRES!)
    # =========================================================================
    move_170 = (
        "Holding completely motionless thirteen minutes later at Tuesday 11:48 AM CST as Deputy "
        "Raynaud's red recording lamp clicks on and Sebastian Rochefort steps to the brass rail "
        "formally demanding `$420,000` cash under Scheldt-Gulf Receivership's compounded 1924 "
        "tax schedule, I keep my Beat 59 scarred left palm flat on my portfolio without speaking "
        "a single word toward any mortal in the gallery. Turning my calm, level gaze directly "
        "onto culpable immortal Etienne Vasseur, I ask him dryly across the marble whether "
        "'Creole Wharf Paper Answers Only to Creole Gold' truly lets Antwerp bill `$420,000` "
        "on a June ninth Orleans Parish certificate bought for pennies. As "
        "trg_s3_vasseur_litigious_assignment_echo fires live onto the sheriff's tape, I stay "
        "razor-still watching Henri Delacroix draw his 1841 Bayou St. John Wharf Charter beside "
        "Rochefort's `$420,000` Brussels upset bond to trip Exception One."
    )

    beat_170_script = (
        "INT. ORLEANS PARISH CIVIL DISTRICT COURTHOUSE - AUCTION GALLERY - DAY (TUESDAY, DEC 22, 2026 - 11:48 AM CST)\n\n"
        "The red recording lamp clicks bright above Deputy Raynaud's brass podium. Sebastian "
        "Rochefort lays Scheldt-Gulf's `$420,000` municipal foreclosure schedule onto the oak "
        "stand. Instantly beside him, Etienne Vasseur steps forward across marble, snapping his "
        "brass-bound 1841 ledger wide open right in front of the sheriff's live microphone and "
        "setting the original June ninth wire slip flat under Deputy Raynaud's lamp. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_vasseur_litigious_assignment_echo",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "peak_live_sheriff_auction_disclosure_colliding_with_exception_1",
            },
            "trg_s3_vasseur_litigious_assignment_echo fired live on Perdido Street, compelling Vasseur to declare the authentic June 9 $68,400 purchase price before Delacroix and Rochefort tripped Exception 1",
            trigger_id="trg_s3_vasseur_litigious_assignment_echo",
            targets=["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
        )
        + "\n\nVASSEUR\n"
        "No, Sebastian! Creole wharf paper does NOT let an Antwerp syndicate turn a clean "
        "Louisiana factor book into a Belgian extortion mill! Record this verbatim onto your "
        "sheriff's tape, Deputy Raynaud: as original purchasing broker for Scheldt-Gulf "
        "Receivership, I acquired Parcel 1842-GD's 1924 tax certificate on June ninth for "
        "exactly sixty-eight thousand four hundred dollars! Here sits the authentic June ninth "
        "wire transfer receipt signed by Sebastian Rochefort himself!\n\n"
        "In row two, Tulane Dean Arlene Fontenot leans sharply forward, audible shock rippling "
        "through both preservation trustees as uncompelled Deputy Raynaud lifts the June ninth "
        "wire slip closer to his microphone.\n\n"
        "RAYNAUD\n"
        "Hold the bell! That is an authenticated June ninth consideration receipt for "
        "sixty-eight thousand four hundred dollars stamped right onto the sheriff's record!\n\n"
        "Not a flicker of panic touches Henri Delacroix's Creole composure. Moving with lethal "
        "speed, he draws the yellowed 1841 Bayou St. John Wharf Charter bearing Vasseur's "
        "founding oath from his waistcoat and lays it flat in Vasseur's sightline right as "
        "Sebastian Rochefort slams Antwerp's blue-wax `$420,000` irrevocable Brussels judicial "
        "upset credit-bid letter squarely onto the podium! "
        + sc(
            "W",
            "object",
            "obj_antwerp_420k_brussels_upset_bond",
            50,
            {
                "spatial_location": "perdido_street_sheriff_podium",
                "physical_condition": "authentic_1841_wharf_charter_paired_with_irrevocable_420k_brussels_upset_credit_bid",
                "ownership_possession": "laid_onto_podium_by_delacroix_and_rochefort_tripping_vasseur_exception_1",
            },
            "Henri Delacroix and Sebastian Rochefort slammed the 1841 Wharf Charter beside an irrevocable $420,000 Brussels upset bond to trip Exception 1",
        )
        + "\n\nDELACROIX\n"
        "Surgical little bayou visit you paid my syndic last night, Katarina Petrova! Look "
        "down at our 1841 Bayou St. John Wharf Charter, Etienne, beside Antwerp's irrevocable "
        "four-hundred-twenty-thousand-dollar Brussels judicial upset cash bond! Sworn Creole "
        "fealty suspends your outburst immediately; close your brass ledger!\n\n"
        "Etienne Vasseur snaps board-stiff staring at his own 1841 oath beside Antwerp's blue "
        "wax, both hands clamping mechanically shut over his brass ledger.\n\n"
        "VASSEUR\n"
        "Sworn 1841 Wharf Charter and irrevocable upset cash bond verified! I retract all "
        "commentary on private principal pricing!\n\n"
        "ROCHEFORT\n"
        "Deputy Raynaud, Scheldt-Gulf enters an irrevocable four-hundred-twenty-thousand-dollar "
        "upset bid right now! Open competitive auction bidding before noon strikes!\n\n"
        "GABRIEL\n"
        "Too late to erase sixty-eight thousand four hundred off that sheriff's tape, Henri! "
        "Maître Broussard, hit Article 2652 right now! Camille, Helena, get ready!"
    )

    beat_170 = {
        "turn_metadata": {
            "beat_id": 170,
            "scene_title": "Sixty-Eight Thousand Four Hundred",
            "location_id": "nola_civil_district_courthouse",
            "in_world_timestamp": "2026-12-22T17:48:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 - 11:48 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Advances monotonically +13m from Beat 169 (2026-12-22T17:35:00Z -> 2026-12-22T17:48:00Z, Tue Dec 22 11:48 AM CST). 12 minutes remain to Tuesday noon gavel.",
            "why_cut_here": "Delivers the full live trigger collision: trg_s3_vasseur_litigious_assignment_echo fires straight onto the sheriff's tape exposing $68,400 in front of Tulane's Dean, Delacroix and Rochefort counter in real time with Exception 1 (1841 Charter + $420,000 Brussels upset bond), and the scene cuts on the knife-edge instant before Broussard's Article 2652 strike and Camille's Exception 2 release.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina fires Vasseur's rule to put $68,400 on tape; Delacroix and Rochefort slam Exception 1 to freeze Vasseur and force $420,000 competitive bidding before Broussard can intervene.",
                    "what_if_they_fail": "If Deputy Raynaud opens competitive bidding at $420,000 before Broussard lodges Article 2652, Camille loses her 1842 studio in ten minutes.",
                    "why_now": "Twelve minutes remain to noon; the $68,400 figure is live on tape right now while Rochefort's upset letter sits inches from the gavel.",
                },
                "value_charge_flip": "auction_control: antwerp_420k_monopoly -> exposed_68400_then_re_countered_by_exception_1",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (12m to Tue Dec 22 noon); trg_s3_vasseur_litigious_assignment_echo (FIRING -> suspended by Exception 1); trg_s3_atlantic_eighth_seat_governance_audit (25h 12m); trg_s3_gulf_atlantic_escrow_parity_clock (4d 12m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vasseur put the true $68,400 June purchase onto the sheriff's tape, yet Delacroix immediately froze him via Exception 1 while Rochefort tries to stampede Deputy Raynaud into $420,000 competitive bidding; SHOULD: Uncompelled statutory law (Article 2652) must beat Antwerp's cash bludgeon while Exception 2 frees Vasseur's mind cleanly.",
            "pressure_and_dilemma": "Everything hinges on the next ten minutes: Broussard must legally lock Article 2652 BEFORE Raynaud opens competitive bidding, while Camille and Helena dissolve Vasseur's rule cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "12 minutes to Tuesday noon; $68,400 wire receipt is logged on tape as Rochefort tries to force a $420,000 upset bid.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Tuesday's live courtroom result feeds directly into tomorrow's Wednesday Geneva censure sitting.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Zero innocent mortals compelled; Deputy Raynaud and Dean Fontenot react solely to genuine physical June 9 receipts.",
                },
                {
                    "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
                    "status": "firing",
                    "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
                    "interaction_or_collision": "FIRED LIVE exposing $68,400 on tape, then immediately collided with Delacroix's 1841 Wharf Charter and Rochefort's $420,000 Brussels upset bond (Exception 1).",
                },
            ],
            "who_knows_what": {
                "npc_etienne_vasseur": {
                    "knows": [
                        "He laid his June 9 $68,400 wire receipt onto Deputy Raynaud's tape before Delacroix slammed the 1841 Wharf Charter in front of him",
                        "His hands clamped mechanically shut over his brass ledger the instant he saw his 1841 oath",
                    ],
                    "falsely_believes": ["Both his sudden disclosure and his abrupt retraction were driven purely by warring 1841 oaths"],
                    "hides": ["Chilled creeping unease wondering why his hands locked so rigidly on the brass clasp"],
                    "must_not_know": ["That Camille and Helena are ten seconds away from dissolving Katarina's rule cleanly via Exception 2"],
                },
                "npc_henri_delacroix": {
                    "knows": [
                        "Vasseur just exposed the true $68,400 June consideration straight in front of Deputy Raynaud and Tulane's Dean",
                        "His 1841 Charter stopped Vasseur cleanly, yet the June wire receipt is already sitting on Raynaud's desk",
                    ],
                    "falsely_believes": ["Rochefort's $420,000 Brussels upset bond will still outbid Savannah unless Broussard holds statutory pre-bidding leverage"],
                    "hides": ["Cold predatory pivot already gripping Rochefort's drafted contested penalty-rider appeal as backup"],
                    "must_not_know": ["That Arthur Pendelton and Lukas Steiner already wired certified Georgia conflict proof satisfying Article 2652"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "His wet-ink June 9 $68,400 signature is on Deputy Raynaud's desk",
                        "He just dropped Antwerp's $420,000 Brussels upset letter demanding immediate competitive bidding",
                    ],
                    "falsely_believes": ["Savannah's $245,000 cannot touch a $420,000 upset bid"],
                    "hides": ["Sharp fury masked behind silky Flemish control"],
                    "must_not_know": ["That Article 2652 legally extinguishes the debt BEFORE competitive bidding can open"],
                },
            },
            "cause_and_effect": "Rochefort puts his $420,000 demand on open sheriff's tape -> Because Katarina triggers Vasseur's Creole factor pride while Delacroix instantly counters with Exception 1 -> The $68,400 receipt sits permanently on Raynaud's desk just as Broussard moves to execute Article 2652.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henri_delacroix",
                    "obvious_cliche_reaction": "Stammer in shocked defeat the moment Vasseur betrays the $68,400 number.",
                    "original_chosen_reaction": "Compliment Katarina's surgical bayou strike dryly while whipping out the authentic 1841 Wharf Charter in one seamless heartbeat to trip Exception 1 beside Rochefort's Brussels bond.",
                    "new_light_reframe": "Proves Delacroix is a formidable four-century grandmaster whose counter-moves land with chilling speed.",
                    "voice_fingerprint_check": "Silk-dry Creole aristocrat staying poised even when his own syndic breaks rank.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor-clean tactical calm watching Delacroix's Exception 1 land exactly where they planned for it, leaving the true $68,400 receipt already resting in Deputy Raynaud's uncompelled hands.",
                    "whole_life_pressure": "Ten minutes to noon; must let uncompelled Broussard and the Bouchard cousins finish the sequence cleanly.",
                    "sensory_perceptions": {
                        "sight": "The June 9 $68,400 wire slip gleaming white on Deputy Raynaud's podium beside Antwerp's blue-wax upset bond.",
                        "hearing": "Shocked whispers behind her from Dean Fontenot's bench and Rochefort's silky demand.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool and steady on her leather portfolio.",
                        "smell": "Rain-damp wool and brass polish.",
                        "taste": "Sharp courthouse air.",
                    },
                    "triggered_memories": ["Watching Beatrice Moreau strike her chambers bell twice in Beat 155 to free Pieter De Vries cleanly."],
                    "emotions": {
                        "surface_emotion": "unflinching_tactical_poise",
                        "hidden_underlying_emotion": "watchful_bracing_for_delacroixs_fallback_strike",
                    },
                    "needs": ["Step aside cleanly for Broussard's Article 2652 filing and Camille's Exception 2 release"],
                    "intentions": "Await player move yielding the floor to uncompelled Broussard, Camille, and Helena.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her completely clear-eyed as she sees Dean Fontenot's stunned recognition of Antwerp's $68,400 fraud.",
                    "whole_life_pressure": "Her hands hold Adeline's bronze counter-seal ready to press flush against Helena's sapphire brooch the instant Broussard tenders the check.",
                    "sensory_perceptions": {
                        "sight": "Etienne Vasseur frozen stiff over his brass ledger beside Delacroix's yellowed 1841 charter.",
                        "hearing": "Gabriel's sharp signal to Maître Broussard cutting clean through the gallery murmur.",
                        "touch_and_kinesthetics": "Warm heavy bronze of Adeline's counter-seal solid in her palm.",
                        "smell": "Vervain, wet coat wool, and marble dust.",
                        "taste": "Crisp dry air.",
                    },
                    "triggered_memories": ["Her father telling her never to drop her eyes when someone waves money in an Orleans Parish courtroom."],
                    "emotions": {
                        "surface_emotion": "incandescent_focused_resolve",
                        "hidden_underlying_emotion": "electric_exhilaration_seeing_truth_hit_daylight_in_front_of_her_dean",
                    },
                    "needs": ["Let Broussard file Article 2652 immediately", "Speak Exception 2 beside Helena to release Vasseur cleanly"],
                    "intentions": "Step up beside Helena and Broussard the second Broussard tenders the certified draft.",
                    "internal_monologue": "Sixty-eight thousand four hundred, right on the sheriff's tape in front of Dean Fontenot! Hit them with Article 2652, Simone, and let us close this out clean.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Glacial Austrian patience waiting in Vienna at 6:48 PM CET for Olivier Lemaire's encrypted courier transmission from Perdido Street.",
                    "whole_life_pressure": "Drafting his Wednesday 1:00 PM CET Geneva parliamentary speech seizing Celeste's 1919 Paris bank seat.",
                    "sensory_perceptions": {
                        "sight": "Two signed Zurich proxy letters arranged neat beside his Geneva emergency motion.",
                        "hearing": "Vienna cathedral bells ringing faintly through falling snow.",
                        "touch_and_kinesthetics": "Silver fountain pen cool between long fingers.",
                        "smell": "Beeswax, snow air, and aged ink.",
                        "taste": "Dry Austrian Riesling.",
                    },
                    "triggered_memories": ["Instructing Rochefort Sunday night that even a contested Louisiana encumbrance stamp unlocks Clause Seven in Geneva."],
                    "emotions": {
                        "surface_emotion": "icy_patrician_poise",
                        "hidden_underlying_emotion": "keen_anticipation_for_lemaires_courthouse_wire",
                    },
                    "needs": ["Receive either a foreclosure decree OR a Contested Penalty Escrow cloud from New Orleans within fifteen minutes"],
                    "intentions": "Amend his Wednesday Geneva brief the instant Lemaire's certified parish stamp arrives.",
                    "internal_monologue": "Win the sale or cloud the receipt, Henri; either piece of Orleans Parish ink hands me Clause Seven in Geneva tomorrow afternoon.",
                    "offscreen_activity": "Inside snowy Palais Bruckner in Vienna, Director Alois Gruber holds his encrypted Geneva filing tablet open, waiting for Olivier Lemaire's certified Tuesday noon Orleans Parish transmission.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_170_script},
        "player_handoff": {
            "active_dilemma": "Vasseur put the true $68,400 June purchase receipt onto the sheriff's tape before Delacroix and Rochefort tripped Exception 1 with the 1841 Charter and a $420,000 Brussels upset bond, demanding competitive bidding immediately.",
            "prompt": "With ten minutes before noon, how do you step aside cleanly so uncompelled Maître Broussard executes Article 2652 while Camille and Helena press Adeline's counter-seal against Beat 1's sapphire brooch to dissolve Vasseur's trigger via Exception 2?",
        },
    }

    # =========================================================================
    # BEAT 171: Perdido Street Courthouse - Square and Paid, With a Cloud on the Stamp
    # =========================================================================
    move_171 = (
        "Stepping one clean pace back behind the brass rail ten minutes later at Tuesday 11:58 "
        "AM CST with both hands open and zero coercion touching a single mortal soul, I yield "
        "the floor completely to uncompelled Maître Simone Broussard as she lays her notarized "
        "Louisiana Civil Code Article 2652 Litigious Redemption Petition, Arthur Pendelton and "
        "Lukas Steiner's certified Savannah conflict-of-interest record, and our `$245,000` "
        "certified cashier's draft onto Deputy Raynaud's podium ahead of competitive bidding. "
        "Watching Dr. Camille Bouchard-Dupre press Adeline's 1919 Bronze Magnolia Counter-Seal "
        "flush against Helena's Beat 1 sapphire brooch in bright courthouse light and speak "
        "Exception Two aloud, 'Bayou St. John, June 1842, Square and Paid,' cleanly dissolving "
        "trg_s3_vasseur_litigious_assignment_echo to zero, I stay razor-watchful as Deputy "
        "Raynaud rules on Camille's deed and Rochefort springs his parting legal blade."
    )

    beat_171_script = (
        "INT. ORLEANS PARISH CIVIL DISTRICT COURTHOUSE - AUCTION GALLERY - DAY (TUESDAY, DEC 22, 2026 - 11:58 AM CST)\n\n"
        "Uncompelled Maître Simone Broussard steps briskly up to the oak stand, setting her "
        "notarized Article 2652 petition, Arthur Pendelton's certified Savannah conflict brief, "
        "and the pale-blue `$245,000` cashier's check squarely atop the June ninth wire slip "
        "before Deputy Raynaud lifts his gavel.\n\n"
        "BROUSSARD\n"
        "Pre-bidding statutory bar under Louisiana Civil Code Article 2652, Deputy Raynaud! "
        "Georgia Superior Court certifies Sebastian Rochefort is an active adverse litigant "
        "in Succession 1919-B, and Monsieur Vasseur's June ninth receipt proves Antwerp paid "
        "sixty-eight thousand four hundred dollars for this litigious claim! Respondent tenders "
        "two hundred forty-five thousand certified dollars right now, extinguishing principal "
        "and statutory interest cleanly BEFORE competitive upset bidding can lawfully open!\n\n"
        "Beside Broussard, Camille presses Adeline's 1919 Bronze Magnolia Counter-Seal cleanly "
        "flush against Helena's Beat 1 sapphire brooch in crisp window light, speaking clear "
        "with Helena straight across the marble. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_vasseur_litigious_assignment_echo",
            75,
            {
                "activation_status": "firing -> expired",
                "intensity_level": "dissolved_cleanly_to_zero_via_exception_2_zero_residue",
            },
            "Camille and Helena pressed Adeline's 1919 bronze counter-seal flush against Beat 1's sapphire brooch speaking Exception 2 aloud while uncompelled Broussard tendered certified redemption funds, dissolving trg_s3_vasseur_litigious_assignment_echo cleanly to expired",
            trigger_id="trg_s3_vasseur_litigious_assignment_echo",
            targets=["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
        )
        + "\n\nCAMILLE\n"
        "Bayou St. John, June 1842, Square and Paid! Keep your Belgian penalty ink, Monsieur "
        "Rochefort; my great-grandmother's workshop stays in Bouchard hands!\n\n"
        "Across the rail, Etienne Vasseur blinks twice as every trace of mechanical tension "
        "vanishes cleanly off his shoulders. Completely clear-headed and uncompelled again, he "
        "stares in quiet stunned dismay from his closed brass ledger to Delacroix's cold eyes "
        "and steps one pace back. "
        + sc(
            "M",
            "person_or_agent",
            "npc_etienne_vasseur",
            50,
            {
                "location": "nola_civil_district_courthouse",
                "emotional": "bristling_factor_righteousness -> stunned_clear_headed_chagrin",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_creole_mind_wholly_free",
            },
            "Exception 2 dissolved trg_s3_vasseur_litigious_assignment_echo cleanly, restoring Etienne Vasseur's complete autonomous judgment",
        )
        + "\n\nUncompelled Deputy Raynaud inspects Arthur's seal, the June wire slip, and the "
        "`$245,000` cashier's check, then brings his brass gavel down once, loud and clean, "
        "one minute before noon.\n\n"
        "RAYNAUD\n"
        "Auction STAYED and CANCELLED under Article 2652! Sixty-eight thousand four hundred "
        "plus statutory interest satisfied in full; Doctor Bouchard-Dupre retains unbroken "
        "title and possession of her 1842 studio, with the remaining one hundred sixty-eight "
        "thousand two hundred held in parish court registry pending final accounting!\n\n"
        "In row two, Dean Arlene Fontenot breaks into fierce, relieved applause. Yet Sebastian "
        "Rochefort does not lose his silky smile by a fraction, sliding a pre-drafted crimson "
        "Civil Appeal Rider across the podium while Olivier Lemaire aims his encrypted tablet. "
        + sc(
            "W",
            "object",
            "obj_orleans_contested_penalty_escrow_stamp",
            50,
            {
                "spatial_location": "perdido_street_clerk_docket_and_geneva_wire",
                "physical_condition": "camille_1842_deed_saved_yet_stamped_redeemed_subject_to_contested_175k_penalty_escrow_pending_dec_26",
                "ownership_possession": "transmitted_immediately_by_lemaire_to_alois_gruber_for_wednesday_geneva_sitting",
            },
            "Camille saved her consecrated 1842 studio deed, yet Rochefort's immediate civil penalty appeal stamped a Contested Penalty Escrow cloud onto the receipt and wired it straight to Gruber for Wednesday's Geneva censure grab",
        )
        + "\n\nROCHEFORT\n"
        "Splendid courtroom theater, Maître Broussard, and do keep your studio roof dry, "
        "Doctor! Only Deputy Raynaud must now stamp my immediate civil appeal over our "
        "contested one-hundred-seventy-five-thousand-dollar Antwerp penalty balance: 'REDEEMED "
        "SUBJECT TO CONTESTED PENALTY ESCROW PENDING DECEMBER TWENTY-SIXTH.' Olivier just "
        "wired that certified encumbrance stamp straight to Alois Gruber in Vienna. Enjoy "
        "your victory tonight, Katarina Petrova; Geneva opens tomorrow at one o'clock Central "
        "European!"
    )

    beat_171 = {
        "turn_metadata": {
            "beat_id": 171,
            "scene_title": "Square and Paid, With a Cloud on the Stamp",
            "location_id": "nola_civil_district_courthouse",
            "in_world_timestamp": "2026-12-22T17:58:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 - 11:58 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "10 minutes",
            "calendar_check": "Advances monotonically +10m from Beat 170 (2026-12-22T17:48:00Z -> 2026-12-22T17:58:00Z, Tue Dec 22 11:58 AM CST). Auction settled 2 minutes before noon; 19h 02m remain to Wed Dec 23 1:00 PM CET Geneva censure grab.",
            "why_cut_here": "Pays off the 47-hour Tuesday auction arc with a textbook prestige-TV 'YES, BUT AT A STEEP COST': Camille saves her consecrated 1842 studio and wins her Tulane Dean's respect, Vasseur's trigger expires cleanly via Exception 2 with zero innocent mortals touched, YET Rochefort's immediate civil penalty appeal stamps a 'Contested Penalty Escrow' cloud straight onto the parish receipt and wires it to Alois Gruber for tomorrow's Geneva censure grab!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Broussard and Camille execute Article 2652 and Exception 2 to save the 1842 studio; Rochefort pivots immediately to stamp a contested escrow cloud onto the receipt for Geneva.",
                    "what_if_they_fail": "Even with the studio saved, Gruber will wave that 'Contested Penalty Escrow' stamp tomorrow in Geneva to argue Clause 7 is triggered and seize Celeste's 1919 Paris bank!",
                    "why_now": "Two minutes before Tuesday noon, and nineteen hours before Geneva's Wednesday 1:00 PM CET gavel.",
                },
                "value_charge_flip": "tuesday_outcome: saved_1842_homestead_and_dignity -> clouded_receipt_weaponized_for_wednesday_geneva",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (studio saved, 4d 02m to Sat Dec 26 noon); trg_s3_atlantic_eighth_seat_governance_audit (19h 02m to Wed 1:00 PM CET Geneva grab); trg_s3_gulf_atlantic_escrow_parity_clock (4d 02m to Dec 26); trg_s3_vasseur_litigious_assignment_echo (EXPIRED CLEANLY).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Camille saved her 1842 studio and kept unbroken possession, yet `$168,200` of Savannah's solidarity cash sits frozen in parish registry escrow and Rochefort just wired a 'Contested Penalty Escrow' stamp straight to Alois Gruber; SHOULD: Tomorrow in Geneva, Celeste, Helena, and Katarina must prove unbroken possession defeats Clause 7 and turn Article Nine back on Haus Bruckner.",
            "pressure_and_dilemma": "They beat the 47-hour auction without compelling a single mortal, yet their victory carries a $168,200 registry lock and hands Gruber fresh procedural ammunition nineteen hours before Lake Geneva's roll-call.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Camille's 1842 studio deed is SAVED under Article 2652, keeping her standing as Third Co-Executor alive, yet $168,200 sits frozen in contested court registry escrow until Dec 26.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Lemaire immediately transmits Raynaud's 'Contested Penalty Escrow' stamp to Alois Gruber, arming Wednesday's 1:00 PM CET Geneva censure grab.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Both Exception 1 and Exception 2 remain 100% unbroken; Gabriel's Beat 23 Austrian customs bar stays bolted pending Dec 26.",
                },
                {
                    "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
                    "status": "expired_explicitly",
                    "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
                    "interaction_or_collision": "Dissolved cleanly to expired via Exception 2 ('Bayou St. John, June 1842, Square and Paid' with Adeline's bronze counter-seal flush against Beat 1's sapphire brooch); zero mental residue.",
                },
            ],
            "who_knows_what": {
                "npc_etienne_vasseur": {
                    "knows": [
                        "His mind is 100% clear and autonomous again",
                        "Camille saved her 1842 studio using his June 9 wire receipt and Article 2652",
                    ],
                    "falsely_believes": ["He simply lost his temper at Rochefort's Belgian arrogance before coming back to his senses"],
                    "hides": ["Bitter chagrin bracing for Henri Delacroix's quiet Creole displeasure"],
                    "must_not_know": ["That Katarina Petrova planted and dissolved trg_s3_vasseur_litigious_assignment_echo on him"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Her 1842 Garden District studio deed is permanently saved and Dean Fontenot applauded her on Perdido Street",
                        "Rochefort's civil appeal stamped a contested escrow cloud onto the receipt and wired it to Gruber for Wednesday's Geneva vote",
                    ],
                    "falsely_believes": ["Since she retains unbroken physical title and possession, Geneva will surely dismiss Gruber's cloud stamp easily"],
                    "hides": ["Fierce grateful relief shaking Maître Broussard's hand beside Helena"],
                    "must_not_know": ["How aggressively Gruber's two bought Zurich proxies will exploit that contested stamp at 1:00 PM CET tomorrow"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "He lost the outright foreclosure of Camille's workshop, yet locked $168,200 of Savannah's cash in court registry and transmitted a certified 'Contested Penalty Escrow' cloud straight to Alois Gruber",
                    ],
                    "falsely_believes": ["That contested stamp plus two Zurich swing proxies gives Gruber Wednesday's Paris bank vote cleanly"],
                    "hides": ["Chilled admiration for Katarina Petrova pulling off another zero-mortal-compulsion courtroom strike"],
                    "must_not_know": ["That Celeste and Henrik Lindholm already primed Geneva Charter Article Nine to open Haus Bruckner's 1919 Zurich-Paris ledger"],
                },
            },
            "cause_and_effect": "Vasseur placed $68,400 on tape before Exception 1 froze him -> Because uncompelled Broussard executes Article 2652 while Camille and Helena dissolve Vasseur's rule via Exception 2 -> Camille saves her 1842 studio deed cleanly, yet Rochefort's immediate penalty appeal stamps a contested cloud wired straight to Alois Gruber for tomorrow's Geneva censure grab.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "obvious_cliche_reaction": "Storm out of the courthouse raging that he will get revenge someday.",
                    "original_chosen_reaction": "Congratulate Broussard silkily on saving the roof while immediately filing a pre-drafted civil penalty appeal that locks $168,200 in registry escrow and wires a certified encumbrance cloud straight to Gruber for tomorrow's Geneva docket.",
                    "new_light_reframe": "Maintains relentless prestige-TV antagonist competence and bridges Tuesday's New Orleans auction seamlessly into Wednesday's Geneva showdown.",
                    "voice_fingerprint_check": "Immaculate Antwerp financier turning even a tactical defeat into fresh international leverage.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounded pride watching Camille's 1842 studio stay intact and her Tulane Dean applaud without a single innocent mortal mind touched, instantly tempered by Rochefort's smooth Geneva counter-wire.",
                    "whole_life_pressure": "Nineteen hours until Geneva's 1:00 PM CET / 6:00 AM CST emergency censure sitting; must coordinate with Celeste and Broussard's unbroken-title affidavit tonight.",
                    "sensory_perceptions": {
                        "sight": "Dean Arlene Fontenot stepping straight across marble to shake Camille's hand while Lemaire taps 'Send' on his tablet.",
                        "hearing": "Echoing brass gavel stroke fading under bright gallery murmurs.",
                        "touch_and_kinesthetics": "Warmth returning cleanly to her Beat 59 scarred palm.",
                        "smell": "Rain air, floor wax, and crisp legal paper.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Hearing Mathilde von Sternberg warn yesterday that even a clouded Louisiana title hands Gruber's Zurich proxies ammunition."],
                    "emotions": {
                        "surface_emotion": "steady_clear_eyed_vigilance",
                        "hidden_underlying_emotion": "fierce_warmth_for_camille_paired_with_razor_focus_on_wednesday_dawn",
                    },
                    "needs": ["Obtain Broussard's sworn Unbroken Title & Possession Certificate for Geneva tonight", "Take one quiet breath beside Gabriel before 5:30 AM CST dawn"],
                    "intentions": "Await player move returning to Royal Street parlor with Gabriel Tuesday night ahead of Wednesday's pre-dawn Geneva sitting.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, fierce admiration watching Camille, Helena, and Broussard bring Antwerp down in open court while Vasseur walks out clear-headed.",
                    "whole_life_pressure": "His Beat 23 Austrian customs bar stays locked until Dec 26, and tomorrow morning's 6:00 AM CST Geneva call decides Celeste's 1919 Paris bank.",
                    "sensory_perceptions": {
                        "sight": "Etienne Vasseur stepping back from the podium rubbing his temple in bewildered silence as Delacroix walks out coldly.",
                        "hearing": "Camille laughing with bright, unsteady relief beside Helena and Maître Broussard.",
                        "touch_and_kinesthetics": "His Beat 1 silver pocket watch warm against his thumb inside his coat.",
                        "smell": "Wet marble and cedar paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Tybee stone watching Arthur and Owen walk free in daylight."],
                    "emotions": {
                        "surface_emotion": "quiet_granite_pride",
                        "hidden_underlying_emotion": "sharp_awareness_that_wednesday_morning_in_geneva_will_be_just_as_brutal",
                    },
                    "needs": ["Escort Katarina safely back to Royal Street tonight after Broussard signs the unbroken-title affidavit"],
                    "intentions": "Celebrate Camille's deed briefly with Helena and Broussard, then anchor Katarina tonight before 5:30 AM dawn.",
                    "internal_monologue": "Studio saved, Vasseur clear-headed, zero mortals touched, and Dean Fontenot practically hugging Camille. Now let us get Broussard's unbroken-title affidavit wired to Celeste and brace for Alois Gruber at sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Icy alpine focus sharpening the instant Geneva's evening clerk prints Rochefort's fresh 'Contested Penalty Escrow' stamp onto her desk.",
                    "whole_life_pressure": "Less than nineteen hours until Alois Gruber calls roll at 1:00 PM CET using her permanent Beat 120 censure.",
                    "sensory_perceptions": {
                        "sight": "Fresh red clerk stamp reading 'CONTESTED PENALTY ESCROW PENDING DEC 26' glaring beneath her reading lamp.",
                        "hearing": "Snow wind scraping Lake Geneva's stone balustrade.",
                        "touch_and_kinesthetics": "Old silver scar beneath her collarbone tight under dark silk.",
                        "smell": "Cold pine, wax, and dark espresso.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing her Beat 120 censure in Vienna without blinking so Savannah could win 5-to-2."],
                    "emotions": {
                        "surface_emotion": "glacial_parisian_poise",
                        "hidden_underlying_emotion": "fierce_respect_that_camille_kept_her_roof_paired_with_cold_readiness_for_blood_tomorrow",
                    },
                    "needs": ["Receive Maître Broussard's certified Unbroken Title & Possession Certificate before 12:30 PM CET tomorrow"],
                    "intentions": "Coordinate final Article Nine floor strategy with Henrik Lindholm tonight and wake Katarina at 5:30 AM CST sharp.",
                    "internal_monologue": "Camille kept her 1842 roof and humiliated Rochefort in front of her university dean. Clever Alois still got his little 'contested' stamp for tomorrow, though. Fine: bring me Broussard's affidavit at sunrise, Katarina, and let us open Haus Bruckner's 1919 Zurich ledger on Geneva's floor.",
                    "offscreen_activity": "In Geneva, Celeste receives Rochefort's transmitted 'Contested Penalty Escrow' stamp, reviews it beside Henrik Lindholm, and alerts Katarina to transmit Maître Broussard's certified Unbroken Title Certificate ahead of tomorrow's 1:00 PM CET sitting.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_171_script},
        "player_handoff": {
            "active_dilemma": "Camille saved her consecrated 1842 studio deed and trg_s3_vasseur_litigious_assignment_echo dissolved cleanly to expired, yet $168,200 sits frozen in registry escrow and Rochefort wired a 'Contested Penalty Escrow' stamp straight to Alois Gruber for tomorrow's 1:00 PM CET / 6:00 AM CST Geneva censure grab.",
            "prompt": "After wiring Maître Broussard's sworn Unbroken Title & Possession Certificate to Celeste and returning with Gabriel to your quiet Royal Street hotel parlor Tuesday night at 10:40 PM CST before the pre-dawn Geneva storm, how do you spend the night?",
        },
    }

    # =========================================================================
    # BEAT 172: Royal Street Parlor - After the Gavel, Before the Alps (Adult Intimacy #2)
    # =========================================================================
    move_172 = (
        "Advancing ten hours and forty-two minutes to Tuesday night at 10:40 PM CST inside our "
        "quiet, shuttered Royal Street hotel parlor after wiring uncompelled Maître Simone "
        "Broussard's sworn Unbroken Title Certificate to Celeste and sharing one brief toast "
        "with Helena and Camille over her saved 1842 workshop, I set my dark wool coat over "
        "the chair beside Gabriel's Beat 1 silver pocket watch. Turning straight into Gabriel's "
        "warm reach with zero masks and zero haste before our five-thirty Geneva call, I let "
        "his warm palms ease silk off my shoulders while my Beat 59 scarred hand traces softly "
        "along his jaw, neck, and silver-scarred ribs, answering his slow kisses down throat, "
        "collarbone, and parted lips in quiet shared breath and equal adult parity before fading "
        "cleanly to black straight into Wednesday pre-dawn at 5:30 AM CST (12:30 PM CET) as "
        "Celeste's encrypted alpine receiver rings sharp beside steaming chicory coffee."
    )

    beat_172_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - NIGHT (TUESDAY, DEC 22, 2026 - 10:40 PM CST)\n\n"
        "Warm hearth glow steadies across closed shutters and Gabriel's silver pocket watch on "
        "the bedside oak. Gabriel slides dark silk cleanly off Katarina's shoulders, drawing "
        "her close against his warm chest while his knuckles brush slowly along her cheekbone "
        "and down her throat. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "quiet_granite_pride -> deeply_anchored_unshielded_devotion",
                "social_relational": "equal_unmasked_intimacy_between_tuesday_auction_and_wednesday_geneva_censure_grab",
            },
            "Gabriel and Katarina shared deeply earned, unhurried consenting adult intimacy after saving Camille's 1842 studio ahead of Wednesday's Geneva showdown",
        )
        + "\n\nGABRIEL\n"
        "You saw Camille's dean walk straight across wet marble to shake her hand today, "
        "Katarina, and not one innocent mind in that courthouse was bent by a hair. Five "
        "centuries you survived on sharp exits; look what happens when you stand in open "
        "daylight with people who actually choose you back.\n"
        "Leave Lake Geneva outside that oak door until sunrise, love. Let my mouth linger warm "
        "along your jaw and throat, kissing slow across the hollow of your collarbone while "
        "my palms smooth warm down your waist, spine, and hips. Easy against those knitted "
        "left ribs; feel your breath steady warm against my lips with zero armor left, just "
        "both of us unhurried and completely equal in the firelight.\n\n"
        "Katarina's scarred left palm rests warm across his chest over his Beat 59 silver rib "
        "scar as slow caresses and unhurried kisses deepen in golden lamplight. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "steady_clear_eyed_vigilance -> serene_unmasked_belonging_braced_for_geneva",
            },
            "Katarina met Gabriel in full unguarded adult parity before cutting cleanly into Wednesday pre-dawn's Geneva emergency docket",
        )
        + "\n\nGABRIEL\n"
        "No fire escapes, no borrowed seals, just warm skin and your mouth against mine until "
        "five-thirty calls us back to the Alps.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. ROYAL STREET HOTEL PARLOR - PRE-DAWN (WEDNESDAY, DEC 23, 2026 - 5:30 AM CST / 12:30 PM CET)\n\n"
        "Blue pre-dawn light outlines rain-wet iron magnolias outside as two steaming chicory "
        "mugs sit beside Beatrice's encrypted receiver, chiming crisp from Lake Geneva.\n\n"
        "CELESTE (V.O.)\n"
        "Thirty minutes to one o'clock Central European, Katarina, and the alpine chamber "
        "is already packed! Alois Gruber distributed Rochefort's 'Contested Penalty Escrow' "
        "stamp to every single Swiss bench alongside a blown-up copy of my Beat One-Twenty "
        "censure! His two Zurich swing proxies are standing right beside his lectern ready "
        "to second his motion stripping my 1919 Paris bank the instant the bell rings!\n"
        "Maître Broussard's Unbroken Title Certificate just printed clean onto Henrik "
        "Lindholm's blotter, though Mathilde von Sternberg looks ice-cold. Get across to "
        "Camille's speaker right now; at six o'clock sharp Central we fight for my four-hundred-year "
        "seat and both rivers!\n\n"
        "GABRIEL\n"
        "Car is waiting beneath the iron arch, love, and Helena and Camille already have "
        "vervain hot on the drafting table. Thirty minutes until Alois Gruber tests Celeste's "
        "Beat One-Twenty ink; let us go hold the Geneva wire."
    )

    beat_172 = {
        "turn_metadata": {
            "beat_id": 172,
            "scene_title": "After the Gavel, Before the Alps",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-23T11:30:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 10:40 PM CST -> Wednesday, Dec 23, 2026 - 5:30 AM CST / 12:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 32 minutes (including overnight fade-to-black to Wed 5:30 AM CST)",
            "calendar_check": "Advances monotonically +17h 32m from Beat 171 (2026-12-22T17:58:00Z -> 2026-12-23T11:30:00Z, Wed Dec 23 5:30 AM CST / 12:30 PM CET). 30 minutes remain to Wed 1:00 PM CET Geneva censure sitting; 3d 6h 30m to Sat Dec 26 noon.",
            "why_cut_here": "Delivers Chunk 13's second earned consensual adult gothic sensual sequence (50% non-graphic soft-erotic warmth, kissing, caressing, matching scars in unmasked parity + 50% crisp HBO fade-to-black) cutting directly into Wednesday pre-dawn 30 minutes before Director Alois Gruber's 72-hour Geneva censure grab.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Katarina anchor themselves in unguarded adult closeness after saving Camille's studio; at 5:30 AM CST Celeste urgently summons them to Camille's wire 30 minutes before Gruber's Geneva roll-call.",
                    "what_if_they_fail": "Gruber uses Rochefort's contested escrow stamp and Celeste's Beat 120 censure to seize Celeste's 1919 Paris bank tie-breaker vote at 1:00 PM CET.",
                    "why_now": "Only thirty minutes remain until Lake Geneva's parliamentary bell strikes one o'clock Central European.",
                },
                "value_charge_flip": "hearth_rest_vs_alpine_crisis: deeply_earned_night_belonging -> thirty_minute_geneva_emergency_countdown",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit (30m to Wed 1:00 PM CET Geneva censure grab); trg_s3_nola_1919_bouchard_probate_dock (3d 6h 30m to Sat Dec 26 noon); trg_s3_gulf_atlantic_escrow_parity_clock (3d 6h 30m to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Saving Camille's studio without compelling a single mortal proved chosen family works, yet Alois Gruber turned Tuesday's contested penalty stamp into a loaded weapon inside Geneva's packed chamber; SHOULD: Standing unmasked beside Celeste on Geneva's wire must defeat Gruber's censure grab without surrendering Clarisse's Gulf key.",
            "pressure_and_dilemma": "With Gruber holding two Zurich proxies and waving Celeste's permanent Beat 120 censure, Savannah and Celeste have thirty minutes to turn Geneva Charter Article Nine into an unbreakable counterlock.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Camille's studio deed is secure under Broussard's sworn Unbroken Title Certificate now sitting on Henrik Lindholm's Geneva blotter.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "30 minutes to Wed Dec 23 1:00 PM CET Geneva censure sitting; Gruber distributed Rochefort's contested stamp beside Celeste's Beat 120 censure.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "All hard invariants intact; Gabriel's Beat 23 Austrian customs bar stays locked pending Dec 26 noon.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Gruber already distributed Rochefort's 'Contested Penalty Escrow' stamp and Celeste's Beat 120 censure across Lake Geneva's chamber",
                        "Broussard's sworn Unbroken Title Certificate reached Henrik Lindholm's blotter before roll-call",
                    ],
                    "falsely_believes": ["Broussard's certificate plus Article Nine might cleanly dismiss Gruber's motion outright"],
                    "hides": ["Quiet enduring devotion after a night without armor or flight"],
                    "must_not_know": ["That Gruber is ready to trade an immediate Paris bank grab for a lethal reciprocal amendment staking Celeste's permanent High Seat expulsion on Thursday's Gulf key opening"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber's two Zurich swing proxies stand beside his lectern ready to second his motion at 1:00 PM CET",
                        "Mathilde von Sternberg looks ice-cold reviewing Rochefort's contested escrow stamp",
                    ],
                    "falsely_believes": ["Article Nine alone will force Gruber to fold rather than risk exposing his 1919 Zurich-Paris ledger"],
                    "hides": ["Razor aristocratic steel refusing to flinch even if her 400-year seat hangs in the balance"],
                    "must_not_know": ["What Clarisse and Adeline Bouchard actually hid inside the silver Gulf Sanctuary Key's inner brass sleeve"],
                },
            },
            "cause_and_effect": "Camille saved her studio at the cost of a contested penalty escrow stamp wired to Gruber -> Because Katarina and Gabriel ground themselves overnight before waking at 5:30 AM CST to Celeste's thirty-minute Geneva alarm -> They head straight to Camille's diplomatic bridge for Wednesday's decisive alpine showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Plead frantically for Katarina to rescue her from Gruber's censure grab.",
                    "original_chosen_reaction": "Deliver a brisk, razor-sharp battlefield readout from Geneva's cold floor thirty minutes before the bell, treating Katarina as an equal co-commander.",
                    "new_light_reframe": "Honors Celeste's 420-year unsentimental aristocratic steel forged across Seasons 1 and 2.",
                    "voice_fingerprint_check": "Crisp Parisian alpine envoy cutting straight to proxy counts, ink, and clocks.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep physical calm from an unguarded night without exits clears her mind completely for Lake Geneva's parliamentary chess match.",
                    "whole_life_pressure": "Thirty minutes to reach Camille's studio speaker before 6:00 AM CST / 1:00 PM CET roll-call.",
                    "sensory_perceptions": {
                        "sight": "Blue New Orleans pre-dawn tinting the rain-wet iron magnolia rails outside.",
                        "hearing": "Celeste's crisp alpine warning echoing off the mahogany lamp desk.",
                        "touch_and_kinesthetics": "Warmth lingering softly across her lips and collarbone beneath fresh dark wool.",
                        "smell": "Hot chicory coffee, candle wax, and wet oak.",
                        "taste": "Rich dark chicory.",
                    },
                    "triggered_memories": ["Standing beside Celeste inside Palais Bruckner in Beat 120 as Celeste unclipped her silver envoy cord without regret."],
                    "emotions": {
                        "surface_emotion": "centered_pre_dawn_clarity",
                        "hidden_underlying_emotion": "fierce_loyalty_determined_not_to_let_celestes_honorable_censure_destroy_her",
                    },
                    "needs": ["Reach Camille's studio before 6:00 AM CST", "Back Celeste's Article Nine strike before Henrik Lindholm and Mathilde von Sternberg"],
                    "intentions": "Await player move opening Wednesday's 6:02 AM CST / 1:02 PM CET Geneva parliamentary floor collision.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Anchored peace from last night transforms effortlessly into steady protective readiness.",
                    "whole_life_pressure": "Getting Katarina smoothly across wet Garden District streets in fifteen minutes flat before 6:00 AM CST.",
                    "sensory_perceptions": {
                        "sight": "Katarina buttoning her dark wool coat cleanly beside the closed silver pocket watch.",
                        "hearing": "Rain hushed to soft winter drizzle above Royal Street.",
                        "touch_and_kinesthetics": "Warm coffee ceramic solid against his palm.",
                        "smell": "Chicory and rain-washed slate.",
                        "taste": "Bitter hot coffee.",
                    },
                    "triggered_memories": ["Celeste taking a silver collarbone gash on Tybee stone in Beat 59 to shield Helena."],
                    "emotions": {
                        "surface_emotion": "steady_pre_dawn_command",
                        "hidden_underlying_emotion": "quiet_gratitude_knowing_katarina_never_runs_from_allies_anymore",
                    },
                    "needs": ["Hold Katarina's flank during Wednesday's Geneva sitting"],
                    "intentions": "Drive straight to Camille's consecrated 1842 studio for the 6:00 AM CST Geneva bell.",
                    "internal_monologue": "Celeste took silver for Helena on Tybee and signed her Beat 120 censure so Savannah could win Vienna. We do not let Alois Gruber feed her 1919 bank to two bought Zurich proxies this morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her wide awake at 5:30 AM CST inside Camille's warm studio as she checks Beatrice Moreau's live Savannah link.",
                    "whole_life_pressure": "Keeping Adeline's bronze counter-seal and her Beat 1 sapphire brooch resting clean beside the diplomatic camera.",
                    "sensory_perceptions": {
                        "sight": "Glowing green link lamps connecting New Orleans, Savannah, and snowy Lake Geneva.",
                        "hearing": "Kettle whistling softly beside Camille's drafting lamp.",
                        "touch_and_kinesthetics": "Smooth sapphires cool beneath her fingertips.",
                        "smell": "Fresh lemon vervain and toasted pecans.",
                        "taste": "Crisp hot tisane.",
                    },
                    "triggered_memories": ["Hearing Gruber's silky voice inside Palais Bruckner trying to cut Geneva's cable at four minutes to ten."],
                    "emotions": {
                        "surface_emotion": "clear_eyed_sovereign_readiness",
                        "hidden_underlying_emotion": "quiet_resolve_to_defend_celeste_openly_on_genevas_floor",
                    },
                    "needs": ["Bring Katarina and Gabriel onto the camera bridge before 6:00 AM CST sharp"],
                    "intentions": "Open the three-continent diplomatic speaker beside Camille and Beatrice the instant Katarina steps through the gate.",
                    "internal_monologue": "Gruber thinks a contested escrow stamp erases unbroken title. Let us show Lake Geneva both Bouchard seals and Simone Broussard's sworn certificate at six o'clock sharp.",
                    "offscreen_activity": "Inside Camille's 1842 studio, Sovereign Eighth Peer Helena and Dr. Camille Bouchard-Dupre link Beatrice Moreau's Savannah chambers live to Lake Geneva ahead of the 6:00 AM CST / 1:00 PM CET bell.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_172_script},
        "player_handoff": {
            "active_dilemma": "Thirty minutes remain to Wednesday 1:00 PM CET / 6:00 AM CST on Lake Geneva, where Director Alois Gruber holds two Zurich swing proxies and waves both Celeste's Beat 120 censure and Rochefort's fresh 'Contested Penalty Escrow' stamp to seize Celeste's 1919 Paris bank.",
            "prompt": "Stepping onto Camille's live three-continent diplomatic bridge at 6:02 AM CST (1:02 PM CET) beside Helena, Camille, Gabriel, and Beatrice Moreau as Gruber calls roll on Lake Geneva, how do you meet his censure grab?",
        },
    }

    return [
        (move_169, beat_169),
        (move_170, beat_170),
        (move_171, beat_171),
        (move_172, beat_172),
    ]


def _build_beats_173_to_176() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 173-176: Wednesday Dec 23 Geneva parliamentary floor collision as Director
    Alois Gruber exploits Celeste's Beat 120 censure and Rochefort's contested escrow stamp;
    planting New Trigger #2 (trg_s3_geneva_paris_1919_fiduciary_counterlock) locking Celeste's
    1919 Paris bank into neutral Dual-Key Escrow while staking her permanent High Seat seat on
    Thursday's Gulf key opening; Christmas Eve Dec 24 inside Maître Broussard's vault where
    Helena's Beat 1 sapphire brooch (34mm bezel) and Adeline's bronze counter-seal click open
    the silver Gulf Sanctuary Key revealing the 1919 Tri-Party Bayou St. John Cistern Deed;
    and Beat 176's irreversible Season 3 Act III cliffhanger as Gruber flies to New Orleans
    ahead of the flooded Christmas tide and Saturday Dec 26 noon convergence."""

    # =========================================================================
    # BEAT 173: Camille's Studio / Geneva Bridge - The Censure Grab on Lake Geneva
    # =========================================================================
    move_173 = (
        "Advancing thirty-two minutes to Wednesday pre-dawn at 6:02 AM CST (7:02 AM EST / "
        "1:02 PM CET) inside Dr. Camille Bouchard-Dupre's lamp-lit 1842 studio beside Sovereign "
        "Eighth Peer Helena, Camille, and Gabriel, I stand openly under my true legal name before "
        "the live three-continent diplomatic camera uniting New Orleans, Magistrate Beatrice "
        "Moreau in Savannah, and Lake Geneva's packed parliamentary floor. Holding completely "
        "steady as Director Alois Gruber waves Celeste's permanent Beat 120 Vienna censure "
        "beside Sebastian Rochefort's Tuesday Contested Penalty Escrow stamp to seize Celeste's "
        "1919 Paris Merchant Bank tie-breaker seat, I watch censured Celeste cut straight across "
        "Gruber's two Zurich swing proxies using her own midnight censure ink."
    )

    beat_173_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - PRE-DAWN (WEDNESDAY, DEC 23, 2026 - 6:02 AM CST / 1:02 PM CET)\n\n"
        "The diplomatic monitor glows crisp in predawn shadow, framing snowy Lake Geneva's "
        "curved stone chamber. Director Alois Gruber stands tall behind his mahogany lectern "
        "flanked by two nodding Zurich proxies, lifting Rochefort's red-stamped Orleans Parish "
        "receipt right beside Celeste's black-ink Beat 120 censure decree. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "geneva_high_seat_chamber",
                "emotional": "glacial_patrician_satisfaction -> icy_parliamentary_command",
                "knowledge_gained": "broussards_unbroken_title_certificate_reached_henrik_lindholms_desk_ahead_of_roll_call",
            },
            "Director Alois Gruber launched his Wednesday Dec 23 Geneva censure motion seizing Celeste's dormant 1919 Paris bank using Beat 120's censure and Rochefort's contested escrow stamp",
        )
        + "\n\nGRUBER (V.O.)\n"
        "Order on Geneva's emergency docket at one-zero-two Central European! Yesterday Orleans "
        "Parish stamped Camille Bouchard-Dupre's 1842 studio 'REDEEMED SUBJECT TO CONTESTED "
        "PENALTY ESCROW PENDING DECEMBER TWENTY-SIXTH.' Under Clause Seven of the 1919 Bayou "
        "St. John Wharf Mortgage, an encumbered homestead cloud activates the alternate Gulf "
        "tie-breaker held by Madame Celeste de Montclair's dormant 1919 Paris Merchant Bank!\n"
        "Because Madame Celeste stands under a permanent Beat One-Twenty Two-Year Enforcement "
        "Censure barring active executive trust governance, Haus Bruckner and two Zurich houses "
        "move for immediate fiduciary transfer of her 1919 Paris bank proxy prior to Saturday's "
        "bell! Call the vote, Assessor Lindholm!\n\n"
        "On Geneva's cold back bench, Celeste does not plead or wait for permission; she rises "
        "straight over Gruber's Zurich proxies, laying her own midnight Beat 120 manuscript "
        "cleanly across Senior Assessor Henrik Lindholm's desk. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "geneva_high_seat_chamber",
                "emotional": "glacial_parisian_poise -> razor_bladed_parliamentary_defiance",
                "knowledge_gained": "invoked_beat_120_midnight_drafting_and_geneva_charter_article_nine_before_full_chamber",
            },
            "Celeste cut across Gruber's censure grab citing her exact Beat 120 text and invoking Geneva Charter Article Nine",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Read page three of my Beat One-Twenty censure aloud, Alois, the paragraph I inked "
        "myself at midnight while you were busy losing Vienna five to two! I surrendered "
        "unilateral hunter warrants, NOT my private 1919 Paris Merchant Bank! Better yet, "
        "read Geneva Charter Article Nine straight to your two Zurich friends! Any house "
        "claiming emergency successor trusteeship over another peer's 1919 bank MUST open "
        "its own 1919 Zurich-Paris clearinghouse books on this floor right now! Ready to "
        "open Haus Bruckner's 1919 Zurich ledger for Henrik Lindholm, Alois?!\n\n"
        "STERNBERG (V.O.)\n"
        "Hold the roll-call! Henrik, confirm whether Maître Broussard's Orleans Parish "
        "affidavit actually leaves Camille Bouchard-Dupre in unbroken physical possession!\n\n"
        "LINDHOLM (V.O.)\n"
        "Verified under notary seal, Mathilde: Camille Bouchard-Dupre holds unbroken title "
        "and possession, yet one hundred sixty-eight thousand sits contested in registry "
        "escrow. Alois cannot seize Celeste's bank unilaterally without triggering Article "
        "Nine's full Zurich disclosure, YET my moderate houses cannot leave a censured peer "
        "holding an unreviewed tie-breaker before Saturday either!\n\n"
        "BEATRICE (V.O.)\n"
        "Hear that split down the middle of Lake Geneva, Katarina and Helena? Gruber's grab "
        "just stalled on Article Nine, and Henrik Lindholm is waiting for Savannah's exact "
        "counter-proposal before those two Zurich proxies rally!"
    )

    beat_173 = {
        "turn_metadata": {
            "beat_id": 173,
            "scene_title": "The Censure Grab on Lake Geneva",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-23T12:02:00Z",
            "in_world_day_label": "Wednesday, Dec 23, 2026 - 6:02 AM CST / 7:02 AM EST / 1:02 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "32 minutes",
            "calendar_check": "Advances monotonically +32m from Beat 172 (2026-12-23T11:30:00Z -> 2026-12-23T12:02:00Z, Wed Dec 23 6:02 AM CST / 1:02 PM CET). 3d 5h 58m remain to Sat Dec 26 noon.",
            "why_cut_here": "Collides trg_s3_atlantic_eighth_seat_governance_audit straight into trg_s3_gulf_atlantic_escrow_parity_clock live on Geneva's floor: Gruber fires his 72-hour censure grab using Beat 120 + Tuesday's Contested Penalty Escrow stamp, Celeste slashes back with her own midnight Beat 120 ink + Geneva Charter Article Nine, and Lindholm deadlocks the chamber straight onto Katarina and Helena's counter-stroke.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber wants Geneva to strip censured Celeste's 1919 Paris bank using Tuesday's contested stamp; Celeste and Savannah invoke Article Nine and Broussard's unbroken-title affidavit to stall the vote before Lindholm and Sternberg.",
                    "what_if_they_fail": "If Geneva hands Gruber the 1919 Paris bank tie-breaker today, Vienna and Antwerp lock both rivers ahead of Saturday's Dec 26 cutoff.",
                    "why_now": "Geneva's Wednesday 1:00 PM CET emergency sitting is live on the floor right now.",
                },
                "value_charge_flip": "geneva_floor_control: gruber_zurich_steamroller -> article_nine_deadlock_demanding_neutral_counterlock",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit (FIRING LIVE on Geneva floor); trg_s3_gulf_atlantic_escrow_parity_clock (3d 5h 58m to Sat Dec 26 noon); trg_s3_nola_1919_bouchard_probate_dock (3d 5h 58m to Dec 26).",
                "someone_behaves_badly": "Celeste slices ruthlessly across Gruber's formal motion without waiting for the chair's recognition, flinging his 5-to-2 Vienna defeat and hidden Zurich ledger straight into the faces of his Zurich proxies.",
            },
            "core_problem": "IS: Article Nine stops Gruber from grabbing Celeste's bank unilaterally, yet Henrik Lindholm refuses to leave a censured peer holding an unreviewed tie-breaker while $168,200 sits contested; SHOULD: Locking Celeste's 1919 Paris seat into Neutral Dual-Key Escrow under Lindholm and Sternberg neutralizes Gruber's Wednesday grab, even if Gruber demands a brutal reciprocal price for Thursday's Gulf key opening.",
            "pressure_and_dilemma": "Deadlocking the floor buys ten minutes, not victory; proposing Neutral Dual-Key Escrow protects Celeste's bank today only by inviting Gruber to attach a lethal verification rider to Thursday's Orleans Parish vault opening.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Broussard's sworn Unbroken Title Certificate collides with Rochefort's Contested Penalty Escrow stamp on Geneva's live parliamentary floor.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber fires his Wednesday Dec 23 censure grab targeting Celeste's 1919 Paris bank; Celeste counters live with her Beat 120 drafting and Geneva Charter Article Nine.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Direct two-continent trigger collision live between New Orleans homestead title, Geneva's censure docket, and Dec 26's hard convergence cutoff.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Celeste's Article Nine threat forces Haus Bruckner to expose its 1919 Zurich-Paris ledger if he pushes a unilateral grab",
                        "Henrik Lindholm verified Camille holds unbroken physical title and possession",
                    ],
                    "falsely_believes": ["Clarisse Bouchard's locked Gulf Sanctuary Key hides an October 1919 default or unratified bloodline flaw that will destroy Savannah and Celeste once opened under Geneva cameras"],
                    "hides": ["Predatory alpine readiness to accept Dual-Key Escrow ONLY in exchange for an amendment converting Celeste's two-year censure into permanent High Seat expulsion if Thursday's Gulf key fails"],
                    "must_not_know": ["That Clarisse, Adeline, and 1919 Celeste co-deposited an authentic Mutual Wharf Release and 18,000 ounces of bullion proving zero default"],
                },
                "npc_celeste": {
                    "knows": [
                        "Article Nine halted Gruber's Zurich steamroller cold on Lake Geneva's floor",
                        "Lindholm and Sternberg need a clean neutral escrow compromise right now",
                    ],
                    "falsely_believes": ["Neutral Dual-Key Escrow simply freezes her Paris bank safely until Dec 26"],
                    "hides": ["Cold exhilaration watching Gruber's two Zurich proxies hesitate over Article Nine"],
                    "must_not_know": ["That Gruber is about to stake her permanent High Seat expulsion on tomorrow's sapphire-brooch key sleeve"],
                },
            },
            "cause_and_effect": "Rochefort wired Tuesday's Contested Penalty Escrow stamp to Vienna -> Because Gruber moves on Geneva's Wednesday floor to seize censured Celeste's 1919 Paris bank while Celeste blocks him with Beat 120 ink and Article Nine -> Henrik Lindholm holds the chamber suspended, setting up Beat 174's live Neutral Dual-Key Counterlock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Throw Gruber out of the chamber immediately in righteous anger.",
                    "original_chosen_reaction": "Enforce strict Swiss institutional balance: block Gruber's unilateral grab via Article Nine and Broussard's certificate, yet refuse to leave a censured peer holding an unreviewed tie-breaker while $168,200 sits contested.",
                    "new_light_reframe": "Forces a razor-sharp constitutional compromise rather than an easy victory.",
                    "voice_fingerprint_check": "Measured, impartial Bernese senior assessor balancing every statutory clause equally.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Celeste fight four hundred years of alpine politics with zero velvet self-pity locks Katarina's focus straight onto Neutral Dual-Key Escrow before Gruber can regroup.",
                    "whole_life_pressure": "Must propose an airtight Geneva counterlock right now without trapping Celeste unfairly or giving Gruber a free pass.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling behind Geneva's leaded chamber windows on the glowing monitor beside Camille's iron templates.",
                        "hearing": "Celeste's icy Parisian challenge and Lindholm's crisp Bernese ruling.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm steady on Camille's oak table beside Helena's sapphire brooch.",
                        "smell": "Lemon vervain, black chicory, and warm monitor plastic.",
                        "taste": "Sharp morning coffee.",
                    },
                    "triggered_memories": ["Standing beside Celeste in Palais Bruckner's marble hall in Beat 118 watching her press her silver signet onto 1711 wax."],
                    "emotions": {
                        "surface_emotion": "surgical_parliamentary_poise",
                        "hidden_underlying_emotion": "fierce_determination_to_block_gruber_without_breaking_celeste",
                    },
                    "needs": ["Propose Neutral Dual-Key Escrow under Lindholm and Sternberg", "Prepare for whatever reciprocal counter-claw Gruber demands"],
                    "intentions": "Await player move co-entering trg_s3_geneva_paris_1919_fiduciary_counterlock onto Lake Geneva's permanent record.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her clarity incandescent as she holds her Beat 1 sapphire brooch beside Adeline's bronze counter-seal straight in view of Lake Geneva's camera.",
                    "whole_life_pressure": "Must co-sign Geneva's counterlock as Sovereign Eighth Peer while keeping Camille's New Orleans sovereignty intact.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber's cool aristocratic gaze narrowing slightly through the Geneva lens.",
                        "hearing": "Beatrice Moreau's firm Savannah cue crackling crisp over the speaker.",
                        "touch_and_kinesthetics": "Sapphire brooch and bronze counter-seal warm beneath her fingertips.",
                        "smell": "Vervain steam and cedar.",
                        "taste": "Crisp herbal tea.",
                    },
                    "triggered_memories": ["Trading Beat 115's reciprocal audit language straight across Mathilde von Sternberg's frosty glass table."],
                    "emotions": {
                        "surface_emotion": "unflinching_eighth_peer_command",
                        "hidden_underlying_emotion": "sharp_readiness_knowing_gruber_will_demand_a_painful_price_for_neutral_escrow",
                    },
                    "needs": ["Co-enter Neutral Dual-Key Escrow beside Katarina and Celeste"],
                    "intentions": "Back Katarina's motion cleanly on Geneva's live wire.",
                    "internal_monologue": "Gruber blinked at Article Nine because he cannot show Lindholm his 1919 Zurich books. Lock Celeste's bank under Lindholm and Sternberg right now before he buys a third Swiss vote.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet Creole composure watching the live Geneva feed inside his Pirate's Alley parlor beside Sebastian Rochefort.",
                    "whole_life_pressure": "Preparing for tomorrow Christmas Eve's formal Orleans Parish evidentiary opening inside Maître Simone Broussard's vault.",
                    "sensory_perceptions": {
                        "sight": "Celeste de Montclair facing down Alois Gruber across Lake Geneva on his muted tablet.",
                        "hearing": "Rain drumming hard against Pirate's Alley ironwork as a Gulf storm front rolls ashore.",
                        "touch_and_kinesthetics": "Silver cane resting cold across his knees.",
                        "smell": "Wet slate, dark chicory, and old cigars.",
                        "taste": "Bitter Creole espresso.",
                    },
                    "triggered_memories": ["Signing the 1919 Bayou St. John Wharf Mortgage with Adeline's father while suspecting Clarisse hid a second layer inside that silver key."],
                    "emotions": {
                        "surface_emotion": "silk_calm_anticipation",
                        "hidden_underlying_emotion": "quiet_unease_wondering_what_clarisses_34mm_sapphire_clasp_actually_unlocks_tomorrow",
                    },
                    "needs": ["Track Geneva's Wednesday outcome and prepare his Pirate's Alley men in case tomorrow's vault reveal points outside consecrated ground"],
                    "intentions": "Watch Gruber lock his reciprocal amendment onto Geneva's record, then brief Rochefort and newly freed Vasseur for Christmas Eve.",
                    "internal_monologue": "Watch Alois pivot cleanly off Article Nine, Sebastian. He is going to force those two Bouchard girls to unlock that silver key live on Geneva's cameras tomorrow afternoon.",
                    "offscreen_activity": "At Pirate's Alley, Henri Delacroix and Sebastian Rochefort watch Lake Geneva's emergency sitting live while monitoring the approaching Christmas Eve Gulf squall.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_173_script},
        "player_handoff": {
            "active_dilemma": "Celeste's Article Nine wedge and Broussard's Unbroken Title Certificate halted Alois Gruber's unilateral seizure of her 1919 Paris bank, yet Henrik Lindholm refuses to leave a censured peer holding an unreviewed tie-breaker before Saturday.",
            "prompt": "With ten minutes before Gruber's Zurich proxies regroup on Lake Geneva's floor, how do you, Helena, and Celeste co-enter a Neutral Dual-Key Escrow counterlock under Henrik Lindholm and Mathilde von Sternberg, and face the lethal price Gruber demands in return?",
        },
    }

    # =========================================================================
    # BEAT 174: Geneva Bridge - The Paris Dual-Key Counterlock (NEW TRIGGER #2!)
    # =========================================================================
    move_174 = (
        "Seizing the exact ten-minute opening sixteen minutes later at Wednesday 6:18 AM CST "
        "(7:18 AM EST / 1:18 PM CET) under my true legal name beside Sovereign Eighth Peer "
        "Helena, Dr. Camille Bouchard-Dupre, Gabriel, and Magistrate Beatrice Moreau, I co-enter "
        "trg_s3_geneva_paris_1919_fiduciary_counterlock onto Lake Geneva's live parliamentary "
        "record alongside censured Celeste: placing Celeste's dormant 1919 Paris Merchant Bank "
        "tie-breaker seat cleanly into Locked Neutral Dual-Key Escrow held jointly by Senior "
        "Assessor Henrik Lindholm and Grafin Mathilde von Sternberg until Saturday December 26 "
        "at 12:00 PM CST, barring both Haus Bruckner and Celeste from early unilateral action. "
        "Keeping my voice ice-steady without compelling a single mortal across two continents, "
        "I watch Alois Gruber accept neutral escrow ONLY by bolting his brutal Exception One "
        "straight onto Thursday Christmas Eve's Orleans Parish key opening, staking Celeste's "
        "permanent High Seat expulsion on what lies hidden inside Beat One's sapphire clasp."
    )

    beat_174_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - DAWN (WEDNESDAY, DEC 23, 2026 - 6:18 AM CST / 1:18 PM CET)\n\n"
        "On the glowing Geneva screen, Senior Assessor Henrik Lindholm raises his heavy silver "
        "stylus over the emerald parliamentary blotter while Grafin Mathilde von Sternberg "
        "leans forward cleanly between Haus Bruckner and Celeste's back bench. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_geneva_paris_1919_fiduciary_counterlock",
            75,
            {
                "name": "Geneva 1919 Paris Merchant Bank Neutral Dual-Key Escrow & Expulsion Counterlock",
                "activation_status": "active",
                "condition": "Co-entered live on Lake Geneva parliamentary record colliding directly with trg_s3_atlantic_eighth_seat_governance_audit and trg_s3_gulf_atlantic_escrow_parity_clock: Celeste de Montclair's dormant 1919 Paris Merchant Bank tie-breaker seat is locked into Neutral Dual-Key Escrow held jointly by Senior Assessor Henrik Lindholm and Grafin Mathilde von Sternberg until Saturday Dec 26 at 12:00 PM CST (18:00 UTC), blocking Director Alois Gruber's Wednesday Dec 23 unilateral seizure.",
                "exceptions": [
                    "Exception 1: At Thursday Dec 24's Orleans Parish evidentiary opening, Sovereign Eighth Peer Helena Bouchard and Third Co-Executor Dr. Camille Bouchard-Dupre must physically mate Helena's Beat 1 sapphire brooch (34mm bezel) and Adeline's 1919 bronze counter-seal onto the silver-chased Gulf Sanctuary Key under live Geneva-Orleans witness; if the unsealed inner cipher sleeve exposes ANY unpaid 1919 Gulf tariff default or unratified bloodline forfeiture, Celeste's 1919 Paris bank awards automatically to Haus Bruckner AND Celeste's Beat 120 two-year censure converts into permanent High Seat expulsion.",
                    "Exception 2: Any interference by Gruber, Rochefort, or Delacroix with Bouchard co-executor transit to Royal Street Archive, OR any innocent mortal compulsion by Savannah or New Orleans, forfeits BOTH the 1919 Paris tie-breaker AND Haus Bruckner's 8M Zurich francs immediately.",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or New Orleans mortals may be compelled",
                    "Gabriel's Season 1 Beat 23 Austrian customs bar remains locked until Saturday Dec 26 noon clears",
                    "Celeste's permanent Beat 120 censure remains active until Dec 26 verdict",
                ],
                "intensity_driver": "christmas_eve_key_unsealing_and_dec_26_noon_permanent_expulsion_convergence",
                "cooldown_or_timer_hours": 77.7,
            },
            "Katarina, Helena, Celeste, Lindholm, Sternberg, and Gruber locked trg_s3_geneva_paris_1919_fiduciary_counterlock onto Geneva record, blocking Gruber's Wednesday grab into Neutral Dual-Key Escrow while staking Celeste's permanent High Seat seat on Thursday's Gulf key opening",
            trigger_id="trg_s3_geneva_paris_1919_fiduciary_counterlock",
            targets=["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Neutral Dual-Key Escrow motion entered cleanly! Neither Haus Bruckner nor Madame "
        "Celeste touches the 1919 Paris Merchant Bank tie-breaker prior to Saturday noon "
        "Central! House Sternberg and my Bernese bench hold both keys jointly.\n\n"
        "Director Alois Gruber does not blink; sliding his own gold signet onto the parchment "
        "beside Lindholm's stylus, his winter baritone drops silk-cold across two continents.\n\n"
        "GRUBER (V.O.)\n"
        "Haus Bruckner accepts Neutral Dual-Key Escrow, Henrik, on one symmetrical reciprocal "
        "amendment entered right now as Exception One! Tomorrow afternoon on Christmas Eve, "
        "Orleans Parish opens formal evidentiary hearing on Docket 1919-B. Both Bouchard "
        "cousins must physically mate Helena's sapphire brooch and Adeline's bronze counter-seal "
        "onto that silver Gulf Sanctuary Key live before Geneva's camera! Should that inner "
        "cipher sleeve expose a single unpaid 1919 Gulf tariff default or unratified bloodline "
        "forfeiture, Celeste's 1919 Paris bank awards instantly to Haus Bruckner AND her "
        "two-year censure converts into PERMANENT High Seat expulsion! Dare to sign that "
        "symmetry, Celeste?\n\n"
        "STERNBERG (V.O.)\n"
        "Counter-balanced by Exception Two, Alois: touch one hair on either Bouchard cousin's "
        "transit to Royal Street Archive, OR Savannah touches one mortal clerk's mind, and "
        "the offender forfeits BOTH the Paris bank AND your eight million Zurich francs! "
        "Monsieur Gabriel's Beat Twenty-Three Austrian bar stays bolted tight until Saturday noon!\n\n"
        "Across Lake Geneva's camera, Celeste de Montclair lifts her chin with bone-dry "
        "four-hundred-year Parisian nerve and signs her silver ink straight beneath Exception "
        "One without a single tremor. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "razor_bladed_parliamentary_defiance -> iron_nerved_all_in_parity",
                "social_relational": "staked_her_permanent_400_year_high_seat_directly_on_katarina_helena_and_camilles_thursday_vault",
            },
            "Celeste signed Exception 1 without flinching, staking her permanent High Seat membership on Thursday's live opening of Clarisse's silver Gulf Sanctuary Key",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Signed in iron ink, Alois! And hear me clean across four thousand miles, Katarina "
        "Petrova: we just killed your Wednesday catastrophe, and you just staked my entire "
        "four-hundred-year seat on what Clarisse Bouchard hid inside a sapphire clasp. Do "
        "not disappoint me on Christmas Eve.\n\n"
        "CAMILLE\n"
        "One-forty tomorrow afternoon inside Maître Broussard's Royal Street vault, Madame "
        "de Montclair. Both Bouchard halves will be waiting under bright daylight."
    )

    beat_174 = {
        "turn_metadata": {
            "beat_id": 174,
            "scene_title": "The Paris Dual-Key Counterlock",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-23T12:18:00Z",
            "in_world_day_label": "Wednesday, Dec 23, 2026 - 6:18 AM CST / 7:18 AM EST / 1:18 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from Beat 173 (2026-12-23T12:02:00Z -> 2026-12-23T12:18:00Z, Wed Dec 23 6:18 AM CST / 1:18 PM CET). 31h 22m to Thu Dec 24 1:40 PM CST vault opening; 3d 5h 42m to Sat Dec 26 noon.",
            "why_cut_here": "Plants Chunk 13's second intricate conditional trigger (trg_s3_geneva_paris_1919_fiduciary_counterlock) colliding directly with trg_s3_atlantic_eighth_seat_governance_audit and trg_s3_gulf_atlantic_escrow_parity_clock: blocks Gruber's Wednesday grab cleanly while raising stakes irreversibly by staking Celeste's permanent High Seat expulsion on tomorrow's Christmas Eve unsealing of Beat 1's sapphire brooch clasp.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and Celeste want Neutral Dual-Key Escrow to stop Gruber's Wednesday grab; Gruber forces Exception 1 staking Celeste's permanent High Seat expulsion on Thursday's live Gulf key opening.",
                    "what_if_they_fail": "Any unpaid 1919 default hidden inside the silver key permanently expels Celeste from Geneva, hands Gruber the 1919 Paris bank, and locks Gabriel's Austrian bar forever.",
                    "why_now": "Gruber's Wednesday censure grab ends right here, locking all four active triggers straight onto Christmas Eve's 1:40 PM CST vault opening and Dec 26 noon.",
                },
                "value_charge_flip": "wednesday_survival: paris_bank_saved_from_gruber -> celestes_permanent_seat_staked_on_thursday_key",
                "active_opposition_and_clock": "trg_s3_geneva_paris_1919_fiduciary_counterlock (NEW - 77.7h to Dec 26 noon); trg_s3_atlantic_eighth_seat_governance_audit (live collision); trg_s3_gulf_atlantic_escrow_parity_clock (3d 5h 42m); trg_s3_nola_1919_bouchard_probate_dock (31h 22m to Thu vault).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Blocking Gruber's Wednesday censure grab required putting Celeste's entire 400-year Geneva seat on the exact same Christmas Eve table as Beat 1's sapphire brooch; SHOULD: Trusting Clarisse and Adeline Bouchard's 1919 craftsmanship in open daylight must vindicate Celeste, Savannah, and New Orleans together.",
            "pressure_and_dilemma": "Nobody inside Camille's workshop has ever actually opened the silver Gulf Sanctuary Key's inner brass sleeve, meaning Celeste just bet four centuries of survival on a hidden 1919 mechanism they must open live before Lake Geneva tomorrow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Advances straight into Thursday Dec 24 at 1:40 PM CST formal Orleans Parish evidentiary opening inside Maître Simone Broussard's vault.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber's unilateral Wednesday grab is blocked by Neutral Dual-Key Escrow under Lindholm and Sternberg.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Collides directly with trg_s3_geneva_paris_1919_fiduciary_counterlock; Gabriel's Beat 23 Austrian customs bar stays locked until Dec 26 noon.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Newly co-entered onto Geneva permanent record: locks 1919 Paris bank into neutral escrow while Exception 1 stakes Celeste's permanent High Seat expulsion on Thursday's live sapphire+bronze key unsealing.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Her 1919 Paris bank is safe from unilateral seizure in Lindholm and Sternberg's Dual-Key Escrow",
                        "Her entire 400-year High Seat membership now rides on Thursday's live opening of the Gulf Sanctuary Key",
                    ],
                    "falsely_believes": ["Clarisse simply left clean accounting books inside the key rather than a secret 1919 tri-party bullion vault bearing Celeste's own Paris signature"],
                    "hides": ["Quiet electric pride standing unbowed beside Katarina and both Bouchard cousins"],
                    "must_not_know": ["That her own October 1919 signature sits inside Clarisse's hidden micro-roll tied to the flooded Bayou St. John Customhouse Cistern"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "He failed to seize Celeste's bank unilaterally today, yet trapped her permanent High Seat expulsion onto tomorrow's live New Orleans vault opening",
                        "Exception 2 protects the Bouchard cousins' physical transit to Royal Street Archive tomorrow",
                    ],
                    "falsely_believes": ["Opening the inner key cylinder tomorrow will expose Katarina's messy 1919 default and hand him both rivers cleanly"],
                    "hides": ["Ice-cold contingency plan already booking a private Vienna winter jet on standby in case New Orleans turns physical before Christmas"],
                    "must_not_know": ["That tomorrow's micro-roll clears Savannah of any default and points straight to 18,000 ounces of bullion inside an unconsecrated marsh cistern"],
                },
            },
            "cause_and_effect": "Article Nine stalled Gruber's Wednesday grab -> Because Katarina, Helena, and Celeste lock Neutral Dual-Key Escrow while accepting Gruber's brutal Exception 1 -> Celeste's 1919 Paris bank survives Wednesday, yet her permanent High Seat fate now hangs directly on Thursday Christmas Eve's live unsealing of Clarisse's silver Gulf Sanctuary Key.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Hesitate fearfully or accuse Katarina of endangering her seat.",
                    "original_chosen_reaction": "Sign Exception 1 in crisp black ink without blinking, then deliver a bone-dry Parisian challenge straight across four thousand miles putting real steel behind their alliance.",
                    "new_light_reframe": "Elevates Celeste's Season 2 censure into a high-wire Season 3 bond of mutual peril and respect.",
                    "voice_fingerprint_check": "Unsentimental 420-year-old Parisian aristocrat betting her survival with icy poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Celeste bet four hundred years of High Seat standing without flinching deepens her resolve to open Clarisse's key cleanly tomorrow.",
                    "whole_life_pressure": "Thirty-one hours until Christmas Eve's 1:40 PM CST evidentiary opening inside Maître Simone Broussard's Royal Street vault.",
                    "sensory_perceptions": {
                        "sight": "Celeste's neat black ink drying beneath Exception One on Geneva's glowing monitor.",
                        "hearing": "Gruber's cool Austrian farewell clicking off the speaker as Beatrice exhales briskly from Savannah.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm steady beside Helena's Beat 1 sapphire brooch.",
                        "smell": "Vervain, rain-washed cypress, and bitter chicory.",
                        "taste": "Clean dawn air.",
                    },
                    "triggered_memories": ["Stealing that exact sapphire brooch off Helena's workbench in Beat 1 never dreaming it would decide four centuries of European law on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "grave_unblinking_command",
                        "hidden_underlying_emotion": "fierce_awe_at_how_beat_1s_stolen_pin_came_full_circle",
                    },
                    "needs": ["Keep both Bouchard cousins and both 34mm seals safe until Thursday 1:40 PM CST", "Prepare for whatever Clarisse hid inside the key cylinder"],
                    "intentions": "Await player move advancing to Thursday Christmas Eve at 1:40 PM CST inside Maître Simone Broussard's Royal Street Notarial Vault.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet granite pride hearing Sternberg lock Exception Two around Helena and Camille's transit while knowing his own Austrian bar still stays bolted until Dec 26.",
                    "whole_life_pressure": "Monitoring storm forecasts showing a heavy Christmas Eve Gulf squall building offshore before tomorrow's vault sitting.",
                    "sensory_perceptions": {
                        "sight": "Helena and Camille checking both 34mm seals side by side in first gray daylight.",
                        "hearing": "Celeste's crisp closing challenge echoing across the studio oak.",
                        "touch_and_kinesthetics": "Beat 59 silver rib scar steady beneath dark wool.",
                        "smell": "Lemon vervain and wet iron.",
                        "taste": "Dry winter coffee.",
                    },
                    "triggered_memories": ["Watching Celeste take a silver collarbone slash in Beat 59 to save Helena's proof."],
                    "emotions": {
                        "surface_emotion": "granite_quiet_resolve",
                        "hidden_underlying_emotion": "deep_respect_for_celeste_and_bracing_alertness_for_christmas_eve",
                    },
                    "needs": ["Keep Camille's studio and transit to Royal Street Archive airtight through Thursday afternoon"],
                    "intentions": "Escort Katarina, Helena, and Camille smoothly into Maître Broussard's vault at 1:40 PM CST tomorrow.",
                    "internal_monologue": "We stopped Gruber cold on Wednesday, and Celeste just put her whole four-century seat on our side of the table. Tomorrow at one-forty we turn Beat One's brooch and see what Clarisse actually left us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_broussard",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Creole notarial focus preparing Succession Carton 1919-B's locked inner cedar box for Christmas Eve afternoon.",
                    "whole_life_pressure": "Watching Orleans Parish levee and floodgate bulletins warn that tomorrow's Gulf squall will seal Bayou St. John's municipal tide gates by Christmas night.",
                    "sensory_perceptions": {
                        "sight": "The heavy silver-chased Gulf Sanctuary Key gleaming untouched inside its velvet-lined cedar box under her vault lamp.",
                        "hearing": "Weather radio humming low on her clerk's desk warning of heavy Christmas Eve tide surges along Bayou St. John.",
                        "touch_and_kinesthetics": "Cool brass vault key warm from her pocket.",
                        "smell": "Aromatic cedar, old parchment, and damp Royal Street brick.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Unsealing her grandfather's Spanish-period levee maps during the winter flood of 1995."],
                    "emotions": {
                        "surface_emotion": "scrupulous_notarial_readiness",
                        "hidden_underlying_emotion": "quiet_curiosity_to_see_what_helenas_sapphire_brooch_unlocks_tomorrow",
                    },
                    "needs": ["Conduct Christmas Eve's 1:40 PM CST evidentiary opening strictly by Louisiana Civil Code before adjourning for Christmas Day"],
                    "intentions": "Unlock the cedar box at 1:40 PM sharp Thursday under dual Orleans-Geneva witness.",
                    "internal_monologue": "One-forty sharp tomorrow, then I adjourn cleanly for Christmas Day until Saturday noon. Let us see what Clarisse Bouchard locked inside silver a hundred and seven years ago.",
                    "offscreen_activity": "Uncompelled Maître Simone Broussard prepares Royal Street Notarial Vault for Christmas Eve's 1:40 PM CST evidentiary sitting while logging Orleans Parish's incoming Bayou St. John storm floodgate advisory.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_174_script},
        "player_handoff": {
            "active_dilemma": "trg_s3_geneva_paris_1919_fiduciary_counterlock blocked Gruber's Wednesday grab into Neutral Dual-Key Escrow, yet Gruber's Exception 1 staked Celeste's permanent High Seat expulsion on tomorrow's live Christmas Eve opening of Clarisse's silver Gulf Sanctuary Key.",
            "prompt": "Advancing thirty-one hours to Thursday Christmas Eve, December 24 at 1:40 PM CST inside Maître Simone Broussard's Royal Street Notarial Vault before Henri Delacroix, Sebastian Rochefort, newly free Etienne Vasseur, and live Geneva-Savannah cameras, how do you stand beside Helena and Camille as they mate Beat 1's sapphire brooch and Adeline's bronze counter-seal onto the silver key?",
        },
    }

    # =========================================================================
    # BEAT 175: Royal Street Notarial Vault - The Thirty-Four-Millimeter Click
    # =========================================================================
    move_175 = (
        "Advancing thirty-one hours and twenty-two minutes to Thursday Christmas Eve afternoon, "
        "December 24 at 1:40 PM CST (2:40 PM EST / 8:40 PM CET) inside Maître Simone Broussard's "
        "lamp-lit mahogany Royal Street Notarial Vault forty-six hours before Saturday's hard "
        "convergence cutoff, I stand openly under my true legal name beside Gabriel opposite "
        "Henri Delacroix, Sebastian Rochefort, uncompelled Olivier Lemaire, and clear-headed "
        "Etienne Vasseur as Lake Geneva and Savannah's live cameras glow emerald on the marble "
        "desk. Keeping both hands visible and leaving uncompelled Maître Broussard wholly "
        "untouched as she lifts Clarisse Bouchard's silver-chased Gulf Sanctuary Key out of "
        "its cedar box, I watch Sovereign Eighth Peer Helena and Third Co-Executor Dr. Camille "
        "Bouchard-Dupre lock Beat One's sapphire brooch clasp and Adeline's 1919 bronze "
        "counter-seal flush into the silver key's 34-millimeter bezel notches under live witness."
    )

    beat_175_script = (
        "INT. ROYAL STREET NOTARIAL VAULT - NEW ORLEANS - CHRISTMAS EVE (THURSDAY, DEC 24, 2026 - 1:40 PM CST / 8:40 PM CET)\n\n"
        "Storm rain lashes shuttered glass as Helena and Camille fit Helena's Beat 1 sapphire "
        "brooch clasp and Adeline's bronze counter-seal flush into the silver Gulf Sanctuary "
        "Key's 34-millimeter channels. CLICK. Twin brass tumblers slide free, and uncompelled "
        "Maître Simone Broussard uncurls a dry 1919 waterproof vellum micro-roll beneath her "
        "lamp before live Geneva cameras. "
        + sc(
            "W",
            "object",
            "obj_1919_inner_cedar_codicil_and_key",
            100,
            {
                "spatial_location": "royal_street_notarial_vault_marble_table",
                "physical_condition": "unlocked_via_beat_1_sapphire_brooch_34mm_bezel_and_adeline_bronze_counterseal_revealing_1919_tri_party_micro_roll",
                "ownership_possession": "authenticated_live_on_orleans_parish_and_geneva_record",
            },
            "Helena's Beat 1 sapphire brooch (34mm bezel) and Adeline's 1919 bronze counter-seal unlocked the silver Gulf Sanctuary Key live on camera, revealing the 1919 Tri-Party Maritime Discharge Micro-Roll",
        )
        + "\n\nBROUSSARD\n"
        "Authenticated under Orleans Parish notarial seal on Christmas Eve at one-forty-three "
        "Central! Listen closely, Lake Geneva and Savannah! Zero unpaid 1919 Gulf tariff "
        "defaults exist anywhere on this roll! Read the heading aloud: 'October 1919 Tri-Party "
        "Maritime Discharge & Bullion Deposit Deed, co-signed in wet ink by Clarisse Bouchard "
        "of Savannah, Adeline Bouchard of New Orleans, AND Madame Celeste de Montclair of Paris!'\n"
        "Eighteen thousand ounces of 1790 Spanish-Louisiana quarantine bullion AND the Original "
        "1919 Mutual Wharf Release extinguishing BOTH Monsieur Delacroix's 1919 Bayou St. John "
        "Wharf Mortgage AND Antwerp's four-percent tariff rider lie sealed inside the submerged "
        "stone vault of the Old Bayou St. John Customhouse Cistern, unlockable ONLY by this "
        "assembled silver Gulf Sanctuary Key!\n\n"
        "Henri Delacroix goes stone-still beside silent Etienne Vasseur and Sebastian Rochefort. "
        + sc(
            "M",
            "person_or_agent",
            "npc_henri_delacroix",
            50,
            {
                "location": "royal_street_notarial_vault",
                "emotional": "silk_calm_anticipation -> stunned_predatory_alarm",
                "knowledge_gained": "original_1919_mutual_wharf_release_and_18000_oz_bullion_sit_inside_unconsecrated_bayou_st_john_cistern",
            },
            "Henri Delacroix learned live on record that the Original 1919 Mutual Wharf Release extinguishing his mortgage and Antwerp's 4% rider sits inside the Old Bayou St. John Customhouse Cistern",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Clarisse and Adeline kept my 1919 Paris counter-signature dry inside a sapphire pin "
        "for a century! Hear that, Alois Gruber?! Zero default, zero bloodline forfeiture! "
        "Exception One fails on open record; my High Seat stands untouched!\n\n"
        "LINDHOLM (V.O.)\n"
        "Confirmed on Geneva's permanent docket: zero 1919 default proved! Celeste's "
        "expulsion claw is voided cleanly, yet Neutral Dual-Key Escrow and Monsieur Gabriel's "
        "Austrian bar remain locked until the Original 1919 Mutual Wharf Release itself is "
        "delivered before Saturday December twenty-sixth at twelve noon Central!\n\n"
        "ROCHEFORT\n"
        "How poetic! Eighteen thousand ounces of bullion and the original wharf release "
        "sitting inside an abandoned municipal Bayou St. John cistern! Remind us, Maître "
        "Broussard: is that flooded marsh cistern consecrated Bouchard ground?\n\n"
        "BROUSSARD\n"
        "Orleans Parish Probate Court adjourns strictly for Christmas Day until Saturday "
        "December twenty-sixth at twelve noon sharp! And take your assembled silver key, "
        "Mademoiselle Bouchard; nobody breaks parish seals inside my room until Saturday.\n\n"
        "GABRIEL\n"
        "He just spotted the exact legal crack, Katarina: abandoned municipal marsh means "
        "Exception One stops at Camille's gate. Get Helena, Camille, and that key straight "
        "back to Royal Street before the storm breaks."
    )

    beat_175 = {
        "turn_metadata": {
            "beat_id": 175,
            "scene_title": "The Thirty-Four-Millimeter Click",
            "location_id": "royal_street_notarial_vault",
            "in_world_timestamp": "2026-12-24T19:40:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 (Christmas Eve) - 1:40 PM CST / 2:40 PM EST / 8:40 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "31 hours 22 minutes",
            "calendar_check": "Advances monotonically +31h 22m from Beat 174 (2026-12-23T12:18:00Z -> 2026-12-24T19:40:00Z, Thu Dec 24 1:40 PM CST / 8:40 PM CET). 46h 20m remain to Sat Dec 26 12:00 PM CST hard convergence.",
            "why_cut_here": "Pays off Helena's Beat 1 sapphire brooch (34mm bezel) + Adeline's 1919 bronze counter-seal live before two continents: clears Celeste's immediate expulsion claw under trg_s3_geneva_paris_1919_fiduciary_counterlock while revealing the game-changing 1919 Tri-Party Bayou St. John Cistern Archive AND instantly letting Rochefort spot that the marsh cistern sits outside consecrated Exception 1 protection!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena, Camille, and Katarina open the silver Gulf Sanctuary Key live to save Celeste and expose Clarisse's truth; Delacroix and Rochefort immediately clock that the newly revealed Bayou St. John Cistern sits on unconsecrated marshland.",
                    "what_if_they_fail": "If Delacroix and Rochefort intercept the assembled key or block retrieval from the cistern before Saturday noon, the Original 1919 Mutual Wharf Release never reaches court.",
                    "why_now": "Christmas Eve court just adjourned for 46 hours until Saturday Dec 26 noon, starting the final physical race for the cistern.",
                },
                "value_charge_flip": "archival_mystery: hidden_1919_threat -> vindicating_tri_party_release_inside_unconsecrated_flooded_cistern",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (46h 20m to Sat Dec 26 noon); trg_s3_atlantic_eighth_seat_governance_audit (46h 20m); trg_s3_gulf_atlantic_escrow_parity_clock (46h 20m; Exception 1 does NOT shield unconsecrated municipal marsh!); trg_s3_geneva_paris_1919_fiduciary_counterlock (Exception 1 expulsion voided, Dual-Key Escrow holds to Dec 26).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clarisse's micro-roll proved zero default and handed them the exact weapon to destroy Delacroix's 1919 mortgage, Rochefort's 4% rider, and Gruber's Vienna block forever, YET revealing it live on camera handed Delacroix and Rochefort the exact location of an unconsecrated Bayou St. John cistern; SHOULD: Retrieving the Original 1919 Mutual Wharf Release cleanly during the Christmas storm settles three seasons of debt forever.",
            "pressure_and_dilemma": "Because Broussard legally adjourns over Christmas Day until Saturday noon, both sides now have forty-six hours in a rising Gulf squall over unconsecrated municipal marshland outside Exception 1's sanctuary shield.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Broussard unseals the silver key's inner cylinder revealing the 1919 Tri-Party Mutual Wharf Release inside the Old Bayou St. John Customhouse Cistern, adjourning until Sat Dec 26 noon.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Delivering the Original 1919 Mutual Wharf Release before Saturday noon voids Rochefort's 4% tariff equity permanently and opens Haus Bruckner's books.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "46h 20m to Sat Dec 26 noon; Rochefort instantly realizes the Old Bayou St. John Cistern sits on unconsecrated municipal marshland outside Exception 1!",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "firing",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Zero 1919 default proved live on camera, defeating Gruber's instant Exception 1 expulsion claw; Neutral Dual-Key Escrow holds until Sat Dec 26 noon delivery of the Original 1919 Mutual Wharf Release.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "The Original 1919 Mutual Wharf Release and 18,000 ounces of bullion sit inside the submerged Old Bayou St. John Customhouse Cistern",
                        "That cistern sits on unconsecrated municipal marshland outside Camille's 1842 threshold, meaning Exception 1 does NOT shield it",
                    ],
                    "falsely_believes": ["He and Rochefort can lock down Bayou St. John's approaches during the Christmas Eve storm before Savannah reaches low tide"],
                    "hides": ["Chilled fury realizing Clarisse and Adeline outplayed him in 1919 right beneath his own nose"],
                    "must_not_know": ["What exact architectural ironwork access grate Camille's grandfather restored inside the Old Customhouse Cistern"],
                },
                "npc_simone_broussard": {
                    "knows": [
                        "Helena's Beat 1 sapphire brooch and Adeline's bronze counter-seal physically unlocked Clarisse's 1919 Tri-Party Maritime Discharge Micro-Roll",
                        "She must warn Camille privately right now that the Christmas Eve Gulf squall seals Bayou St. John's municipal floodgates by Christmas night",
                    ],
                    "falsely_believes": ["The race to retrieve the 1919 document before floodgates close is simply an extraordinary historic preservation emergency"],
                    "hides": ["Stunned awe at Clarisse Bouchard's 1919 craftsmanship"],
                    "must_not_know": ["That Alois Gruber is boarding a private winter jet out of Vienna right now to confront them in person"],
                },
            },
            "cause_and_effect": "Helena and Camille mate Beat 1's sapphire brooch and Adeline's bronze counter-seal onto the silver Gulf Sanctuary Key live before two continents -> Because Broussard reads Clarisse's 1919 Tri-Party Micro-Roll clearing Celeste of default while naming the Old Bayou St. John Customhouse Cistern -> Both factions lock instantly onto a 46-hour storm-driven race over unconsecrated marshland.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "obvious_cliche_reaction": "Gasp in defeat when the micro-roll reveals zero unpaid 1919 defaults.",
                    "original_chosen_reaction": "Pivot in one cool breath straight to the exact legal boundary that matters: asking aloud whether the Old Bayou St. John Customhouse Cistern sits on consecrated Bouchard ground.",
                    "new_light_reframe": "Immediately turns a triumphant reveal into Beat 176's razor-sharp Act III cliffhanger.",
                    "voice_fingerprint_check": "Silk-edged Flemish strategist spotting the exact gap in Exception 1 without losing composure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Beat 1's stolen sapphire pin click open Clarisse Bouchard's century-old discharge deed hits with profound quiet weight, instantly sharpened by Rochefort's lethal question about unconsecrated marsh.",
                    "whole_life_pressure": "Forty-six hours and twenty minutes until Saturday Dec 26 noon, with Delacroix and Rochefort already walking fast out into Christmas Eve rain.",
                    "sensory_perceptions": {
                        "sight": "The assembled silver Gulf Sanctuary Key clasped tight with Beat 1's sapphire brooch and Adeline's bronze counter-seal gleaming under vault lamps.",
                        "hearing": "Celeste's sharp relieved breath across Lake Geneva's speaker and storm wind rattling Royal Street shutters.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm steady over her leather coat sleeve.",
                        "smell": "Aromatic cedar, old waterproof vellum, and incoming Gulf rain.",
                        "taste": "Sharp humid storm air.",
                    },
                    "triggered_memories": ["Stepping onto Beat 1's candlelit Forsyth balcony wearing that exact blue stone as a velvet decoy six weeks ago."],
                    "emotions": {
                        "surface_emotion": "ice_clear_predatory_focus",
                        "hidden_underlying_emotion": "fierce_wonder_blended_with_urgent_alarm_over_the_unconsecrated_cistern",
                    },
                    "needs": ["Get Camille, Helena, and the assembled silver key safely back to Royal Street parlor", "Assess the storm floodgate clock and Gruber's next move"],
                    "intentions": "Await player move assembling the circle at Royal Street parlor thirty-five minutes later as the Christmas Eve storm hits full force.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her calm incandescent as she closes her fingers securely around the assembled silver Gulf Sanctuary Key bearing her grandmother's sapphire pin and Adeline's bronze seal.",
                    "whole_life_pressure": "Must protect the single assembled physical key for the next forty-six hours until Saturday noon.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's silk composure cracking for the first time in four centuries as he strides toward the vault door.",
                        "hearing": "Broussard quietly murmuring a floodgate warning straight into Camille's ear.",
                        "touch_and_kinesthetics": "Heavy cool silver, gold, and bronze fused into one solid key in her palm.",
                        "smell": "Cedar wood, rain, and crushed lemon vervain.",
                        "taste": "Crisp dry air.",
                    },
                    "triggered_memories": ["Looking down at the empty velvet square on her Bull Street workbench back in Beat 1."],
                    "emotions": {
                        "surface_emotion": "sovereign_electric_clarity",
                        "hidden_underlying_emotion": "fierce_resolve_knowing_the_hardest_46_hours_of_the_season_just_began",
                    },
                    "needs": ["Get back to Royal Street parlor with Camille and Broussard's floodgate warning immediately"],
                    "intentions": "Keep the assembled silver Gulf Sanctuary Key locked inside her vervain-scented satchel straight out to the waiting car.",
                    "internal_monologue": "My grandmother's sapphire brooch just cleared Celeste and found Clarisse's real 1919 release. Now we beat Delacroix, Rochefort, and a Gulf hurricane tide to Bayou St. John before Saturday noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of icy grandmaster pride snap straight from remote parliamentary chess into physical winter intervention the instant Celeste's expulsion claw shatters on camera.",
                    "whole_life_pressure": "Filing an emergency midnight diplomatic flight clearance straight from Vienna-Schwechat to New Orleans Lakefront Airport.",
                    "sensory_perceptions": {
                        "sight": "Snow blowing sideways across Vienna's private hangar floodlights as his jet engines spool warm.",
                        "hearing": "Encrypted dispatch headset confirming Lakefront clearance for Christmas evening arrival.",
                        "touch_and_kinesthetics": "Heavy silver-capped cane gripped tight inside black kid leather gloves.",
                        "smell": "Jet kerosene, winter snow, and dry alpine cold.",
                        "taste": "Bitter winter air.",
                    },
                    "triggered_memories": ["Losing Beat 120's Vienna roll-call to a twenty-six-year-old Georgia restorer and swearing he would settle the Atlantic himself."],
                    "emotions": {
                        "surface_emotion": "glacial_unbending_command",
                        "hidden_underlying_emotion": "cold_exhilaration_stepping_onto_louisiana_ground_in_person_for_dec_26",
                    },
                    "needs": ["Land in New Orleans by Christmas evening to stand physically beside Delacroix and Rochefort at Saturday Dec 26 noon"],
                    "intentions": "Board his Vienna charter immediately and leave Henrik Lindholm to discover the diplomatic flight manifest in thirty minutes.",
                    "internal_monologue": "Remote briefs failed twice because Katarina Petrova fights in daylight while my proxies hide behind ink. Let us see how Savannah's Eighth Peer holds Bayou St. John when Haus Bruckner steps off the plane in person.",
                    "offscreen_activity": "At Vienna-Schwechat private terminal, Director Alois Gruber files a formal Geneva diplomatic flight manifest and boards a midnight transatlantic jet bound straight for New Orleans, landing Christmas evening ahead of Saturday Dec 26 noon.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_175_script},
        "player_handoff": {
            "active_dilemma": "Helena's Beat 1 sapphire brooch and Adeline's bronze counter-seal unlocked Clarisse's 1919 Tri-Party Micro-Roll clearing Celeste's expulsion claw, yet revealed that the Original 1919 Mutual Wharf Release sits inside the unconsecrated Old Bayou St. John Customhouse Cistern as Christmas Eve storm rain hits.",
            "prompt": "Returning thirty-five minutes later to your storm-lashed Royal Street parlor beside Gabriel, Helena, and Camille at 2:15 PM CST with the assembled Gulf Sanctuary Key on the table and Savannah and Geneva crackling live on speaker, how do you face the irreversible Season 3 Act III cliffhanger?",
        },
    }

    # =========================================================================
    # BEAT 176: Royal Street Balcony - The Flooded Cistern and the Winter Flight (CLIFFHANGER!)
    # =========================================================================
    move_176 = (
        "Advancing thirty-five minutes to Thursday Christmas Eve at 2:15 PM CST (3:15 PM EST / "
        "9:15 PM CET) inside our storm-lashed Royal Street hotel parlor beside the open iron "
        "magnolia balcony as Gulf squall rain hammers dark brick outside, I set the newly "
        "assembled silver Gulf Sanctuary Key, fused cleanly with Helena's Beat 1 sapphire "
        "brooch and Adeline's 1919 bronze counter-seal, dead center on the rosewood table "
        "beside Gabriel's Beat 1 silver pocket watch. Calling Beatrice Moreau in Savannah and "
        "Celeste and Henrik Lindholm in Geneva live onto the crackling speaker while Camille "
        "spreads her grandfather's Bayou St. John cistern blueprint beneath the lamp, I listen "
        "unflinching with my Beat 59 scarred left palm resting steady on the damp iron rail as "
        "the final forty-five-hour stakes of Season Three lock irrevocably into place."
    )

    beat_176_script = (
        "INT./EXT. ROYAL STREET HOTEL PARLOR & IRON BALCONY - NEW ORLEANS - CHRISTMAS EVE (THURSDAY, DEC 24, 2026 - 2:15 PM CST / 9:15 PM CET)\n\n"
        "Gulf squall rain lashes black wrought-iron magnolias outside tall French doors. On "
        "the rosewood desk gleams the fused silver Gulf Sanctuary Key, Beat 1 sapphire brooch "
        "and Adeline's bronze counter-seal locked flush beside Gabriel's Beat 1 silver pocket "
        "watch as Camille taps a red floodgate line across her grandfather's Bayou St. John "
        "blueprint. "
        + sc(
            "W",
            "location",
            "nola_french_quarter_parlor",
            50,
            {
                "atmosphere": "christmas_eve_gulf_squall_war_room_45_hours_from_dec_26_finale_convergence",
                "access_security": "assembled_silver_gulf_sanctuary_key_guarded_under_live_savannah_geneva_watch",
            },
            "The Christmas Eve Gulf squall broke over Royal Street as the final 45-hour convergence toward Saturday Dec 26 noon locked in across all four active triggers",
        )
        + "\n\nCAMILLE\n"
        "Look straight at the boundary lines Maître Broussard just verified, everyone. First, "
        "the Old Bayou St. John Customhouse Cistern sits on abandoned municipal marshland "
        "outside my consecrated 1842 threshold, so Grafin von Sternberg's Exception One does "
        "NOT stop Henri Delacroix or Sebastian Rochefort from contesting that flooded stone "
        "vault physically! Second, Orleans Parish seals Bayou St. John's tidal floodgates "
        "tomorrow night at seven sharp because of this Gulf storm! We get ONE narrow low-tide "
        "Christmas window tomorrow afternoon to unlock that vault and pull Clarisse's Original "
        "1919 Mutual Wharf Release before the cistern floods solid through Saturday's noon gavel!\n\n"
        "Over Geneva's crackling speaker, Celeste's alpine cadence cuts razor-cold through the "
        "static beside Senior Assessor Henrik Lindholm's grave Bernese confirmation. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            75,
            {
                "location": "transatlantic_flight_vienna_to_new_orleans",
                "emotional": "glacial_unbending_command -> imminent_physical_convergence_in_new_orleans",
                "knowledge_gained": "filed_formal_geneva_flight_manifest_landing_new_orleans_christmas_evening",
            },
            "Director Alois Gruber filed an emergency Geneva diplomatic manifest flying personally from Vienna to New Orleans ahead of Saturday Dec 26 noon",
        )
        + "\n\nCELESTE (V.O.)\n"
        "And stop holding your breath for one more second, Katarina, because Vienna just "
        "dropped the final hammer! Twenty minutes ago Director Alois Gruber filed a formal "
        "Geneva diplomatic flight manifest at Schwechat! He is in the air right now flying "
        "straight across the Atlantic to land in New Orleans on Christmas evening, sitting "
        "physically beside Henri Delacroix and Sebastian Rochefort when Maître Broussard "
        "calls Saturday noon!\n\n"
        "LINDHOLM (V.O.)\n"
        "Confirmed on High Seat record: all four compacts converge simultaneously at twelve "
        "noon Central on Saturday December twenty-sixth! Deliver Clarisse's Original 1919 "
        "Mutual Wharf Release jointly with Helena and Camille, and Savannah opens Haus "
        "Bruckner's Atlantic books, releases Camille's one hundred sixty-eight thousand "
        "registry escrow, restores Celeste's 1919 Paris bank, and clears Monsieur Gabriel's "
        "Beat Twenty-Three Austrian customs bar forever! Fail, and Antwerp locks Savannah for "
        "two years while Gabriel's bar locks for life!\n\n"
        "BEATRICE (V.O.)\n"
        "Marcel, Margot, Arthur, Raymond, and Lukas are keeping Savannah's line hot through "
        "Christmas Day, Katarina! Zero innocent mortals compelled, zero masks left!\n\n"
        "HELENA\n"
        "Forty-five hours and forty-five minutes to Saturday noon, one Christmas low-tide "
        "window inside a flooded marsh cistern, and Alois Gruber, Henri Delacroix, and "
        "Sebastian Rochefort converging in the exact same rainstorm.\n\n"
        "GABRIEL\n"
        "No velvet alibis, no fire escapes, and every last piece from Savannah to Vienna "
        "sitting right on this table. Tell us how we run Christmas Day, Katarina Petrova, "
        "and bring both rivers home before noon Saturday.\n\n"
        "A deep Mississippi riverhorn rolls through the Christmas Eve squall across black "
        "wrought-iron magnolias as all four stand unmasked beside the gleaming silver key.\n\n"
        "FADE OUT."
    )

    beat_176 = {
        "turn_metadata": {
            "beat_id": 176,
            "scene_title": "The Flooded Cistern and the Winter Flight",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-24T20:15:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 (Christmas Eve) - 2:15 PM CST / 3:15 PM EST / 9:15 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from Beat 175 (2026-12-24T19:40:00Z -> 2026-12-24T20:15:00Z, Thu Dec 24 2:15 PM CST / 9:15 PM CET). Exactly 45h 45m remain to Saturday Dec 26 at 12:00 PM CST (18:00 UTC) Season 3 Finale cutoff!",
            "why_cut_here": "Locks in an unforgettable Season 3 Act III cliffhanger straight into Chunk 14 (Season 3 Finale, Beats 177-192): unconsecrated municipal Bayou St. John Cistern outside Exception 1's shield, ONE Christmas Day low-tide window before storm floodgates seal at 7:00 PM Fri Dec 25, Director Alois Gruber flying personally from Vienna to New Orleans to join Delacroix and Rochefort, and all 4 active triggers plus Gabriel's Beat 23 Austrian customs bar and Celeste's 1919 Paris bank hanging on Saturday Dec 26 noon!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, Helena, and Camille must retrieve Clarisse's Original 1919 Mutual Wharf Release from the unconsecrated Bayou St. John Cistern during tomorrow's sole low-tide Christmas window before Gruber, Delacroix, and Rochefort intercept them or floodgates seal the vault past Saturday noon.",
                    "what_if_they_fail": "Antwerp locks Savannah's Atlantic voice for two years, Camille's $168,200 Savannah solidarity escrow stays trapped, Celeste's 1919 Paris bank falls into protracted Geneva limbo, and Gabriel's Beat 23 Austrian customs bar locks permanently for life.",
                    "why_now": "45 hours and 45 minutes remain until Saturday Dec 26 noon; Bayou St. John floodgates seal Friday at 7:00 PM CST; Alois Gruber is already airborne across the Atlantic.",
                },
                "value_charge_flip": "season_3_convergence: multi_front_diplomatic_defense -> all_in_christmas_storm_finale_with_all_three_antagonists_converging",
                "active_opposition_and_clock": "All 4 active triggers converging simultaneously on Sat Dec 26 12:00 PM CST (45h 45m): trg_s3_nola_1919_bouchard_probate_dock, trg_s3_atlantic_eighth_seat_governance_audit, trg_s3_gulf_atlantic_escrow_parity_clock, trg_s3_geneva_paris_1919_fiduciary_counterlock; plus Christmas Day 7:00 PM floodgate cutoff and Gruber's airborne arrival.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: All three major antagonists (Alois Gruber, Henri Delacroix, Sebastian Rochefort) are physically converging on New Orleans for Saturday noon while the decisive 1919 Mutual Wharf Release sits inside an unconsecrated, storm-flooded Bayou St. John cistern; SHOULD: Unmasked loyalty, craft, and zero-mortal-compulsion discipline must carry Savannah and New Orleans through Christmas Day's low-tide gauntlet to Saturday's final gavel.",
            "pressure_and_dilemma": "Everything earned across 176 beats now narrows onto one Christmas Day low-tide run into unconsecrated marshland without touching a single innocent mortal while Gruber, Delacroix, and Rochefort close in from land, water, and air.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "45h 45m to Sat Dec 26 noon cutoff; Original 1919 Mutual Wharf Release must be retrieved from Old Bayou St. John Cistern before Friday 7:00 PM floodgate closure.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Director Alois Gruber is airborne to New Orleans in person for Saturday Dec 26 noon's final verdict.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "45h 45m to Sat Dec 26 noon hard convergence; Exception 1 does NOT shield the unconsecrated municipal marsh cistern, while Exception 2 still strictly forbids compelling any innocent mortal.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "firing",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Neutral Dual-Key Escrow holds Celeste's 1919 Paris bank cleanly pending Saturday Dec 26 noon delivery of the Original 1919 Mutual Wharf Release.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "The Old Bayou St. John Customhouse Cistern sits on unconsecrated municipal marshland outside Exception 1",
                        "Orleans Parish seals Bayou St. John's floodgates Friday Dec 25 at 7:00 PM CST due to the Gulf storm",
                        "Her grandfather restored the ironwork drainage sluice of that exact cistern, giving them one local craft advantage",
                    ],
                    "falsely_believes": ["Delacroix's men only know the main front wharf entry to the cistern"],
                    "hides": ["Fierce adrenaline realizing her own family's architectural ironwork skill will decide Christmas Day"],
                    "must_not_know": ["What personal concession Gruber plans to demand face-to-face the instant he lands Christmas evening"],
                },
                "npc_helena": {
                    "knows": [
                        "All three European and Creole principals (Gruber, Delacroix, Rochefort) are converging on New Orleans for Dec 26 noon",
                        "She holds the fused silver Gulf Sanctuary Key clasped with Beat 1's sapphire brooch and Adeline's bronze counter-seal",
                    ],
                    "falsely_believes": ["Retrieving the 1919 Mutual Wharf Release before Friday 7:00 PM cleanly guarantees victory Saturday morning"],
                    "hides": ["Quiet pride standing unafraid beside Katarina, Gabriel, and Camille as Savannah's Sovereign Eighth Peer"],
                    "must_not_know": ["How fiercely Delacroix and Rochefort will contest Bayou St. John's flooded approach on Christmas Day"],
                },
                "npc_gabriel": {
                    "knows": [
                        "His Beat 23 Austrian customs bar clears forever if Saturday noon succeeds and locks for life if they fail",
                        "Director Alois Gruber is personally flying across the Atlantic to New Orleans",
                    ],
                    "falsely_believes": ["Gruber is strictly coming to preside legally over Saturday's courtroom roll-call rather than springing a Christmas evening confrontation"],
                    "hides": ["Deep unshakeable love and pride looking at Katarina Petrova standing wholly unmasked beside their chosen family"],
                    "must_not_know": ["Every physical hazard waiting beneath Bayou St. John's rising Christmas tide"],
                },
            },
            "cause_and_effect": "Beat 1's sapphire brooch unlocked Clarisse's 1919 Tri-Party Micro-Roll pointing to the Old Bayou St. John Customhouse Cistern -> Because Camille confirms the unconsecrated marsh boundary and Friday 7:00 PM storm floodgate closure while Celeste reports Director Alois Gruber flying personally to New Orleans -> Season 3 Act III locks onto its irreversible 45-hour cliffhanger launching Chunk 14's Season 3 Finale (Beats 177-192).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Shrink back because immortals are fighting over a flooded marsh cistern.",
                    "original_chosen_reaction": "Spread her grandfather's Bayou St. John ironwork blueprint straight onto the table, lay out the exact floodgate cutoff without flinching, and claim her rightful place on the Christmas Day run.",
                    "new_light_reframe": "Fuses Camille's architectural craft permanently into the Season 3 Finale.",
                    "voice_fingerprint_check": "Grounded, practical New Orleans preservationist thinking in sluice gates, tide windows, and structural blueprints.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Looking across the rosewood desk at Gabriel, Helena, Camille, and Beat 1's fused sapphire key with zero false passports anywhere in her bag brings razor clarity instead of old flight reflexes.",
                    "whole_life_pressure": "Forty-five hours and forty-five minutes to Saturday Dec 26 noon; one Christmas Day low-tide window before floodgates seal at 7:00 PM; Alois Gruber landing Christmas evening.",
                    "sensory_perceptions": {
                        "sight": "Christmas Eve storm rain slashing black wrought-iron magnolias outside while the fused silver Gulf Sanctuary Key gleams on rosewood.",
                        "hearing": "Deep Mississippi riverhorn rolling low across wet French Quarter roofs as Beatrice's Savannah line hums steady.",
                        "touch_and_kinesthetics": "Cool rain spray against her Beat 59 scarred left palm; Beat 119 left-rib scar steady under wool.",
                        "smell": "Wet cypress, lemon vervain, chicory, and salt-tinged Gulf squall air.",
                        "taste": "Clean storm mist.",
                    },
                    "triggered_memories": ["Standing on Beat 1's Forsyth balcony wearing Helena's stolen brooch six weeks ago, compared to standing unmasked tonight beside every soul she chose to protect."],
                    "emotions": {
                        "surface_emotion": "unflinching_sovereign_readiness",
                        "hidden_underlying_emotion": "deep_anchored_belonging_fueling_all_in_finale_resolve",
                    },
                    "needs": ["Plan Christmas Day's low-tide Bayou St. John cistern expedition", "Prepare for Alois Gruber's personal arrival and Saturday Dec 26 noon convergence"],
                    "intentions": "Await player move launching Season 3 Finale (Chunk 14, Beat 177).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every last shadow of 1919's ghost has turned into solid granite solidarity beside Katarina, Helena, and Camille.",
                    "whole_life_pressure": "Forty-five hours until his Beat 23 Austrian customs bar either lifts forever or locks for life.",
                    "sensory_perceptions": {
                        "sight": "His Beat 1 silver pocket watch resting beside the fused silver Gulf Sanctuary Key and Camille's blueprint.",
                        "hearing": "Mississippi riverhorn echoing low through hard Christmas Eve rain.",
                        "touch_and_kinesthetics": "Permanent Beat 59 silver rib scar warm beneath dark wool.",
                        "smell": "Gulf rain, cedar wood, and wet iron.",
                        "taste": "Clean winter rain air.",
                    },
                    "triggered_memories": ["Raising his rye glass beside Katarina on Beat 128's Forsyth balcony promising to walk through New Orleans's front door together."],
                    "emotions": {
                        "surface_emotion": "granite_unshakeable_command",
                        "hidden_underlying_emotion": "profound_quiet_devotion_ready_for_the_final_45_hours",
                    },
                    "needs": ["Stand shoulder to shoulder with Katarina, Helena, and Camille through Christmas Day's cistern run and Saturday noon's finale"],
                    "intentions": "Wait cleanly on Katarina's Season 3 Finale opening move.",
                    "internal_monologue": "Forty-five hours, one flooded cistern, and Alois Gruber flying across an ocean to sit beside Henri Delacroix and Sebastian Rochefort. Good. Let us finish all three of them in daylight on Saturday noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred twenty years of icy alpine poise warming with dry, genuine loyalty watching Beat 1's sapphire pin vindicate her 1919 Paris ink.",
                    "whole_life_pressure": "Coordinating Lake Geneva's Saturday noon live parliamentary roll-call with Henrik Lindholm and Mathilde von Sternberg while tracking Gruber's transatlantic jet.",
                    "sensory_perceptions": {
                        "sight": "Snow falling thick across Lake Geneva outside her tall arched window as Gruber's Vienna flight plan glows on her screen.",
                        "hearing": "Geneva cathedral bells ringing soft for Christmas Eve midnight.",
                        "touch_and_kinesthetics": "Old silver scar beneath her collarbone cool against cashmere.",
                        "smell": "Pine smoke, snow air, and burgundy.",
                        "taste": "Crisp winter wine.",
                    },
                    "triggered_memories": ["Signing Clarisse and Adeline's 1919 Paris discharge deed in quiet autumn rain a century ago."],
                    "emotions": {
                        "surface_emotion": "razor_poised_alpine_command",
                        "hidden_underlying_emotion": "fierce_unsentimental_loyalty_betting_everything_on_savannah_and_new_orleans",
                    },
                    "needs": ["Hold Geneva's parliamentary floor iron-tight beside Lindholm and Sternberg until Saturday noon Central"],
                    "intentions": "Monitor Gruber's Lakefront landing Christmas evening and keep Geneva's High Seat wire open nonstop through Dec 26.",
                    "internal_monologue": "Clarisse Bouchard kept my 1919 ink dry inside a sapphire clasp for a century. Pull that Mutual Wharf Release out of Bayou St. John tomorrow, Katarina Petrova, and we break Alois Gruber's monopoly forever on Saturday noon.",
                    "offscreen_activity": "In snowy Geneva, Celeste and Senior Assessor Henrik Lindholm track Director Alois Gruber's transatlantic flight manifest toward New Orleans while sealing Neutral Dual-Key Escrow ahead of Saturday Dec 26's 12:00 PM CST / 7:00 PM CET Season 3 Finale convergence.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_176_script},
        "player_handoff": {
            "active_dilemma": "Season 3 Act III Cliffhanger: Helena's Beat 1 sapphire brooch and Adeline's bronze counter-seal unlocked Clarisse's 1919 Tri-Party Micro-Roll clearing Celeste of expulsion, yet revealed the decisive Original 1919 Mutual Wharf Release sits inside the unconsecrated Old Bayou St. John Customhouse Cistern (outside Exception 1!) with ONE Christmas Day low-tide window before Friday 7:00 PM storm floodgates seal it shut, while Director Alois Gruber flies personally from Vienna to join Henri Delacroix and Sebastian Rochefort for Saturday Dec 26 at 12:00 PM CST.",
            "prompt": "Launching Season 3 Finale (Chunk 14, Beat 177): with 45 hours and 45 minutes to Saturday Dec 26 noon, four active compacts colliding, zero innocent mortals touchable, and Gruber airborne across the Atlantic, how do you, Gabriel, Helena, and Camille run Christmas Day's flooded Bayou St. John cistern strike and finish all three antagonists in open daylight?",
        },
    }

    return [
        (move_173, beat_173),
        (move_174, beat_174),
        (move_175, beat_175),
        (move_176, beat_176),
    ]


def build_chunk_13_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 3 Act III beats (Beats 161-176)."""
    return (
        _build_beats_161_to_164()
        + _build_beats_165_to_168()
        + _build_beats_169_to_172()
        + _build_beats_173_to_176()
    )


def _append_custom_chunk13_qa(
    out_jsonl: Path, preserved_prior_curated: list[dict[str, Any]]
) -> int:
    """Preserve all prior curated Season 1-3 Act II QA items and append rich Beat 1->176
    cross-season multi-hop, trigger-collision, zero-mortal-compulsion, and Season 3 Act III
    QA items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk13_items: list[dict[str, Any]] = [
        {
            "category": "season_3_act_3_tuesday_auction_and_article_2652",
            "target_entity": "npc_camille_bouchard",
            "evidence_beats": [160, 161, 162, 166, 167, 168, 170, 171],
            "question": (
                "Trace how Savannah and New Orleans defeated Antwerp's 47-hour Tuesday Dec 22 "
                "$420,000 municipal sheriff's auction on Dr. Camille Bouchard-Dupre's 1842 studio "
                "without compelling a single innocent mortal, and identify the exact steep cost "
                "imposed by Rochefort's immediate civil appeal."
            ),
            "ground_truth": {
                "legal_and_financial_foundation": "Uncompelled Maître Simone Broussard confirmed Antwerp's June 2026 notice could not be dismissed Monday, identifying Louisiana Civil Code Article 2652 (retrait litigieux) to cut redemption down to Antwerp's actual June 9 purchase price ($68,400 traced by uncompelled Lukas Steiner via Ingrid's Beat 121 gray notebook). Uncompelled Savannah and New Orleans allies (Marcel $75k warehouse line, Arthur Pendelton & Owen Gallagher's credit union, Margot's trustees, Helena's Bull Street reserve, and Camille's Tulane preservation co-signers) pooled $245,000 in clean daylight cash while Beatrice kept Georgia's official restitution escrow strictly untouchable (Beats 161-162, 167).",
                "courthouse_execution_and_cost": "At Tuesday 11:48 AM CST on Perdido Street (before Camille's Tulane Dean Arlene Fontenot), trg_s3_vasseur_litigious_assignment_echo forced culpable immortal Etienne Vasseur to place his original June 9 $68,400 wire receipt onto Deputy Raynaud's tape before Delacroix and Rochefort tripped Exception 1 with the 1841 Wharf Charter and a $420,000 Brussels upset bond (Beat 170). At 11:58 AM uncompelled Broussard slammed Article 2652 and the $245,000 cashier's check ahead of bidding while Camille and Helena dissolved Vasseur's rule cleanly via Exception 2, saving Camille's 1842 deed — YET Rochefort's immediate civil appeal locked $168,200 in parish registry escrow and stamped 'REDEEMED SUBJECT TO CONTESTED PENALTY ESCROW PENDING DEC 26' wired straight to Alois Gruber (Beat 171).",
            },
        },
        {
            "category": "season_3_trigger_lifecycle_vasseur",
            "trigger_id": "trg_s3_vasseur_litigious_assignment_echo",
            "targets": ["npc_etienne_vasseur", "npc_sebastian_rochefort", "npc_henri_delacroix"],
            "evidence_beats": [162, 163, 166, 167, 170, 171],
            "question": (
                "Audit the complete lifecycle of trg_s3_vasseur_litigious_assignment_echo across "
                "Beats 163-171, including Helena's advance open-cards off-switch pact, zero mortal "
                "bystanders in the Bayou St. John loft, Exception 1's collision, and Exception 2's "
                "clean dissolution."
            ),
            "ground_truth": {
                "open_cards_pact_and_planting": "Honoring Helena and Camille's Beat 163 open-cards pact, Katarina handed Camille the written Exception 2 release phrase BEFORE planting trg_s3_vasseur_litigious_assignment_echo strictly on culpable 185-year-old immortal Quarter Syndicate Wharf Syndic Etienne Vasseur inside his deserted 1841 Bayou St. John cotton loft at Monday 5:30 PM CST with zero innocent mortals within three blocks, anchored in his 1841 motto 'Creole Wharf Paper Answers Only to Creole Gold' (Beat 166).",
                "firing_and_exception_1_beat_170": "When Rochefort stated his $420,000 demand on Deputy Raynaud's tape Tuesday 11:48 AM, Vasseur laid his authentic June 9 $68,400 Scheldt wire slip onto the podium before Delacroix slapped his 1841 Bayou St. John Wharf Charter beside Rochefort's irrevocable $420,000 Brussels upset credit-bid letter, suspending Vasseur under Exception 1.",
                "clean_dissolution_beat_171": "At 11:58 AM Camille pressed Adeline's 1919 Bronze Magnolia Counter-Seal flush against Helena's Beat 1 sapphire brooch speaking 'Bayou St. John, June 1842, Square and Paid' as uncompelled Broussard tendered certified redemption funds, expiring trg_s3_vasseur_litigious_assignment_echo cleanly to zero with Vasseur's Creole mind wholly free.",
            },
        },
        {
            "category": "season_3_geneva_censure_grab_and_counterlock",
            "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
            "targets": [
                "npc_celeste",
                "npc_alois_gruber",
                "npc_henrik_lindholm",
                "npc_mathilde_sternberg",
                "npc_helena",
                "npc_camille_bouchard",
                "pc_katarina",
            ],
            "evidence_beats": [115, 120, 158, 160, 165, 173, 174, 175],
            "question": (
                "Explain how Director Alois Gruber exploited Celeste de Montclair's Beat 115/120 "
                "Two-Year Geneva Enforcement Censure on Wednesday Dec 23, how Celeste and Katarina "
                "blocked him via Geneva Charter Article Nine and trg_s3_geneva_paris_1919_fiduciary_counterlock, "
                "and how Beat 175 resolved Gruber's Exception 1 expulsion claw."
            ),
            "ground_truth": {
                "wednesday_collision_beats_173_174": "On Wednesday Dec 23 at 1:02 PM CET, Gruber combined Celeste's permanent Beat 120 censure with Rochefort's Tuesday 'Contested Penalty Escrow' stamp and two Zurich proxies to claim Celeste's dormant 1919 Paris Merchant Bank under Clause 7. Celeste invoked her own midnight Beat 120 drafting (surrendering unilateral hunter warrants, not private civil banks) plus Geneva Charter Article Nine (forcing Haus Bruckner to open its 1919 Zurich-Paris ledger). Backed by Broussard's Unbroken Title Certificate, Katarina, Helena, Celeste, Henrik Lindholm, and Mathilde von Sternberg locked trg_s3_geneva_paris_1919_fiduciary_counterlock placing Celeste's 1919 Paris bank into Neutral Dual-Key Escrow until Dec 26 noon, while Gruber forced Exception 1 staking Celeste's permanent High Seat expulsion on Thursday's live opening of Clarisse's Gulf Sanctuary Key.",
                "christmas_eve_resolution_beat_175": "On Thursday Dec 24 at 1:40 PM CST inside Maître Broussard's vault before live Geneva cameras, Helena's Beat 1 sapphire brooch (34mm bezel) and Adeline's bronze counter-seal clicked open Clarisse's 1919 Tri-Party Maritime Discharge Micro-Roll proving ZERO unpaid 1919 Gulf defaults, voiding Gruber's expulsion claw cleanly while Neutral Dual-Key Escrow stays locked to Dec 26 noon.",
            },
        },
        {
            "category": "cross_season_callbacks_beat_1_to_176",
            "target_entity": "obj_1919_inner_cedar_codicil_and_key",
            "evidence_beats": [1, 23, 59, 60, 96, 115, 119, 120, 121, 162, 165, 171, 173, 174, 175, 176],
            "question": (
                "Trace the cross-season callbacks spanning Season 1 and Season 2 across Season 3 "
                "Act III (Beats 161-176), including Helena's Beat 1 sapphire brooch, Season 1 "
                "Senior Assessor Henrik Lindholm, Owen Gallagher's Tybee bond, Gabriel's Beat 23 "
                "Austrian customs bar, Celeste's Beat 115/120 censure, and Ingrid's Beat 121 notebook."
            ),
            "ground_truth": {
                "season_1_callbacks": [
                    "Beat 1 Sapphire Brooch (34mm bezel): Physically mated with Adeline's 1919 bronze counter-seal on Perdido Street to dissolve Vasseur's trigger (Beat 171) and inside Royal Street Vault on Christmas Eve to unlock Clarisse's silver Gulf Sanctuary Key inner cylinder (Beat 175).",
                    "Beat 59/60 Senior Assessor Henrik Lindholm & Owen Gallagher: Neutral Bernese Assessor Henrik Lindholm returns live on Lake Geneva to audit Celeste's Beat 120 manuscript and co-hold Neutral Dual-Key Escrow (Beats 164-165, 173-176); Owen Gallagher's Edinburgh-Savannah preservation credit union funds part of Savannah's $245,000 daylight solidarity draft (Beat 162).",
                    "Beat 23 Gabriel's Austrian Customs Bar & Beat 59/119 Scars: Gabriel's Austrian bar remains strictly bolted through all 16 beats pending Dec 26 noon convergence; permanent Beat 59 palm/rib scars and Beat 119 left-rib scar remain intact.",
                ],
                "season_2_callbacks": [
                    "Beat 115/120 Celeste's Two-Year Geneva Enforcement Censure: Weaponized by Gruber Wednesday Dec 23 and countered via Celeste's exact midnight drafting distinguishing unilateral warrants from private civil trusteeships (Beats 161, 165, 173-174).",
                    "Beat 121 Frau Ingrid Steiner's Gray Viennese Notebook: Cross-matched by uncompelled Lukas Steiner against Orleans Parish tax rolls under ANT-1919-74 to expose Etienne Vasseur's $68,400 June 9 transfer (Beat 162).",
                    "Beat 96 Marcel's German-Silver Dividers: Used by Helena and Camille to verify the 34mm sapphire-bronze notch tolerance before Thursday's key unsealing (Beat 163).",
                ],
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_3_act_3",
            "target_entity": "npc_simone_broussard",
            "evidence_beats": [161, 162, 163, 166, 167, 168, 170, 171, 175],
            "question": (
                "Verify that zero innocent Savannah or New Orleans mortals were compelled across "
                "Beats 161-176 and summarize how autonomous uncompelled mortals drove Tuesday's "
                "redemption and Christmas Eve's vault opening."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified": "Across Beats 161-176 Katarina planted only one behavioral rule strictly on culpable 185-year-old immortal Quarter Syndicate Wharf Syndic Etienne Vasseur inside his deserted Bayou St. John loft with zero bystanders (and dissolved it cleanly in Beat 171). Every mortal stayed 100% uncompelled: Maître Simone Broussard crafted Article 2652, wired her Unbroken Title Certificate to Geneva, and unsealed Clarisse's micro-roll; Dr. Camille Bouchard-Dupre defied Delacroix before her Tulane Dean Arlene Fontenot and provided Vasseur's routine and the Bayou St. John cistern blueprint; Deputy Auctioneer Raynaud ruled purely on verified receipts; Marcel, Arthur Pendelton, Owen Gallagher, Margot, Raymond, Lukas Steiner, and Beatrice Moreau mobilized $245,000 and certified Savannah's conflict packet cleanly in daylight.",
            },
        },
        {
            "category": "season_3_act_3_adult_intimacy_pacing",
            "target_entity": "npc_gabriel",
            "evidence_beats": [164, 172],
            "question": (
                "Audit Chunk 13's two earned consensual adult sensual sequences (Beats 164 and 172) "
                "confirming 50% non-graphic soft-erotic prose, 50% crisp HBO fade-to-black, and "
                "character-grounded aftermath."
            ),
            "ground_truth": {
                "intimacy_audit": "Beat 164 unfolds Sunday night Dec 20 in Royal Street parlor ahead of Monday's Bayou St. John and Geneva crucible, pairing warm non-graphic kissing across jaw, throat, collarbone, and parted lips with gentle caressing over matching Beat 59/119 silver scars in equal adult parity before fading cleanly to black into Monday 6:45 AM CST coffee and Celeste's alert bringing Henrik Lindholm to Geneva. Beat 172 unfolds Tuesday night Dec 22 after saving Camille's 1842 studio without compelling a single mortal, blending unhurried hearthlit warmth and mutual presence with a crisp HBO fade-to-black straight into Wednesday 5:30 AM CST pre-dawn thirty minutes before Gruber's Geneva censure grab.",
            },
        },
        {
            "category": "season_3_act_3_cliffhanger_setup_chunk_14",
            "target_entity": "npc_alois_gruber",
            "evidence_beats": [174, 175, 176],
            "question": (
                "Summarize the irreversible Season 3 Act III Cliffhanger closing Beat 176 and the "
                "exact four-trigger ledger entering Chunk 14 (Season 3 Finale, Beats 177-192)."
            ),
            "ground_truth": {
                "act_3_cliffhanger": "On Christmas Eve (Thu Dec 24, 2:15 PM CST - 45h 45m to Sat Dec 26 noon), Helena's Beat 1 sapphire brooch and Adeline's bronze counter-seal clicked open Clarisse's silver Gulf Sanctuary Key revealing the October 1919 Tri-Party Maritime Discharge Micro-Roll (co-signed by Clarisse, Adeline, and Celeste): zero unpaid 1919 default exists, and the Original 1919 Mutual Wharf Release (plus 18,000 oz of 1790 bullion) extinguishing Delacroix's 1919 mortgage and Rochefort's 4% rider sits inside the Old Bayou St. John Customhouse Cistern. However: (1) that cistern lies on unconsecrated municipal marshland outside Sternberg's Exception 1 shield; (2) the Christmas Eve Gulf squall forces Orleans Parish to seal Bayou St. John's floodgates Friday Dec 25 at 7:00 PM CST, leaving ONE narrow Christmas Day low-tide window; and (3) Director Alois Gruber just boarded a diplomatic jet from Vienna landing in New Orleans Christmas evening to stand physically beside Delacroix and Rochefort at Saturday Dec 26 noon.",
                "active_triggers_at_176": [
                    "trg_s3_nola_1919_bouchard_probate_dock (active - 45h 45m to Sat Dec 26 12:00 PM CST; Original 1919 Mutual Wharf Release inside flooded Bayou St. John Cistern)",
                    "trg_s3_atlantic_eighth_seat_governance_audit (active - 45h 45m to Sat Dec 26 verdict; Alois Gruber airborne to New Orleans in person)",
                    "trg_s3_gulf_atlantic_escrow_parity_clock (active - 45h 45m to Sat Dec 26 noon hard convergence; Exception 1 does NOT shield unconsecrated marsh; Exception 2 still bars mortal compulsion; Gabriel's Beat 23 Austrian bar locked pending verdict)",
                    "trg_s3_geneva_paris_1919_fiduciary_counterlock (active - 45h 45m; Celeste's immediate expulsion voided by zero-default proof, Neutral Dual-Key Escrow under Lindholm & Sternberg holds Celeste's 1919 Paris bank pending Dec 26 delivery)",
                ],
                "expired_in_chunk_13": [
                    "trg_s3_vasseur_litigious_assignment_echo (expired cleanly in Beat 171 via Exception 2)",
                ],
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk13_items:
        q = row.get("question", "")
        if q in seen_questions:
            continue
        clean_row = {k: v for k, v in row.items() if k != "qa_id"}
        existing.append({"qa_id": f"rpg_qa_{next_id:04d}", **clean_row})
        seen_questions.add(q)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for row in existing:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(existing)


def _write_chunk_14_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_14_handoff.md combining a crisp Season 3 Act III Complete Ledger & Season 3
    Finale Brief (Beats 177-192) with the deterministic Beat 176 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=14,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season3_finale_banner = """# Season 3 Finale Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 14, Beats 177-192)

## Season 3 Act III Complete Ledger (Beats 161-176 Settled)
- **What Just Happened (Sunday Afternoon Dec 20 -> Thursday Christmas Eve Dec 24, 2026 - 2:15 PM CST / 3:15 PM EST / 9:15 PM CET):**
  - **The 47-Hour Municipal Auction Counter-Strike (Beats 161-164):** Inside Dr. Camille Bouchard-Dupre's consecrated 1842 studio, uncompelled **Maître Simone Broussard** confirmed Antwerp's June 2026 notice could not be dismissed Monday, identifying **Louisiana Civil Code Article 2652 (*retrait litigieux*)** to cut redemption to Antwerp's actual June 9 price if proved on tape, while **Celeste** admitted co-drafting Clause 7's 1919 Paris bank tie-breaker after Camille sharply rebuked her for treating an 1842 family workshop like disposable real estate (Beat 161). Keeping Georgia's official restitution escrow strictly untouchable under **Beatrice Moreau**, Savannah's uncompelled circle (**Marcel's `$75k` warehouse line, Arthur Pendelton & Season 1 Owen Gallagher's preservation credit union, Margot's trustees, Helena's Bull Street reserve**) plus Camille's Tulane co-signers pooled **`$245,000`** clean daylight cash (still `$175,000` short of `$420,000`), while uncompelled **Lukas Steiner** matched Ingrid's Beat 121 gray notebook (`ANT-1919-74`) to parish rolls exposing Quarter Syndicate Wharf Syndic **Etienne Vasseur's** **`$68,400`** June 9 purchase (Beat 162). Honoring **Helena & Camille's open-cards off-switch oath** as Marcel's dividers confirmed the exact 34mm sapphire-bronze notch (Beat 163), Katarina and Gabriel shared an unguarded candlelit night fading cleanly into Monday 6:45 AM CST as Celeste warned **Alois Gruber** bought two Zurich swing votes while Season 1 **Senior Assessor Henrik Lindholm** arrived on Lake Geneva (Beat 164).
  - **New Trigger #1 & Perdido Street Courthouse Showdown (Beats 165-172):** On Monday's Geneva bridge, **Henrik Lindholm** verified Celeste's Beat 120 censure stripped unilateral warrants rather than private 1919 civil banks, while **Mathilde von Sternberg** tied Wednesday's vote strictly to Tuesday's New Orleans deed and Celeste armed **Geneva Charter Article Nine** (Beat 165). After handing Camille the written Exception 2 off-switch in advance, Katarina intercepted culpable 185-year-old immortal **Etienne Vasseur** strictly alone inside his deserted 1841 Bayou St. John cotton loft (zero innocent mortals present!) and planted **`trg_s3_vasseur_litigious_assignment_echo`** anchored in *"Creole Wharf Paper Answers Only to Creole Gold,"* learning Rochefort already held a `$420,000` Brussels upset bond (Beat 166). With Savannah's `$245,000` draft cleared beside Broussard's Article 2652 brief (Beat 167), uncompelled **Olivier Lemaire** stood six inches outside Camille's gate Tuesday morning announcing Henri Delacroix invited **Tulane Preservation Dean Arlene Fontenot** and two trustees to watch the sale, provoking Camille's fiery defiance (Beat 168). On Perdido Street (Beats 169-171), **`trg_s3_vasseur_litigious_assignment_echo` fired live**, forcing Vasseur to place his authentic June 9 `$68,400` wire slip onto uncompelled Deputy Raynaud's tape before Delacroix and Rochefort tripped Exception 1 with the 1841 Wharf Charter and `$420,000` Brussels upset bond; two minutes before noon, uncompelled Broussard slammed Article 2652 + Arthur/Lukas's conflict brief + `$245,000` draft ahead of bidding while Camille pressed Adeline's bronze counter-seal flush against Beat 1's sapphire brooch speaking Exception 2 (*"Bayou St. John, June 1842, Square and Paid"*), cleanly dissolving Vasseur's rule to **`expired`** and **SAVING Camille's 1842 studio deed** in front of an applauding Tulane Dean — **at the steep cost** of Rochefort's immediate civil penalty appeal locking **`$168,200`** in court registry escrow and stamping **`REDEEMED SUBJECT TO CONTESTED PENALTY ESCROW PENDING DEC 26`** wired straight to Alois Gruber! After an earned hearthlit Tuesday night fading into Wednesday pre-dawn (Beat 172), both rivers turned to Lake Geneva.
  - **Wednesday Dec 23 Geneva Censure Grab, New Trigger #2 & Christmas Eve Key Reveal (Beats 173-176):** On Lake Geneva's Wednesday floor, **Alois Gruber** wielded Beat 120's censure plus Rochefort's Contested Penalty Escrow stamp to seize Celeste's 1919 Paris bank, only for **Celeste** to slash back with her midnight Beat 120 text and **Geneva Charter Article Nine** beside Broussard's Unbroken Title Certificate (Beat 173). Locking **New Trigger #2 (`trg_s3_geneva_paris_1919_fiduciary_counterlock`)** onto Geneva record, Katarina, Helena, Celeste, **Henrik Lindholm**, and **Mathilde von Sternberg** placed Celeste's 1919 Paris bank into **Neutral Dual-Key Escrow** until Saturday Dec 26 noon, blocking Gruber's Wednesday grab — while Gruber bolted on **Exception 1** staking Celeste's **permanent High Seat expulsion** on Thursday's live opening of Clarisse's Gulf Sanctuary Key (Beat 174). On **Christmas Eve (Thu Dec 24, 1:40 PM CST)** inside Maître Broussard's Royal Street Vault before live Geneva-Savannah cameras, **Helena's Beat 1 sapphire brooch (34mm bezel)** and **Adeline's 1919 bronze counter-seal** clicked open the silver Gulf Sanctuary Key's inner brass sleeve revealing the **October 1919 Tri-Party Maritime Discharge Micro-Roll** (co-signed by **Clarisse, Adeline, AND Celeste**): **ZERO unpaid 1919 default** (voiding Celeste's instant expulsion!), proving **18,000 oz of 1790 bullion** AND the **Original 1919 Mutual Wharf Release** (which permanently extinguishes Delacroix's 1919 mortgage and Rochefort's 4% Antwerp rider!) sit inside the **Old Bayou St. John Customhouse Cistern** (Beat 175).
  - **Irreversible Season 3 Act III Cliffhanger (Beat 176 - 45h 45m to Sat Dec 26 Noon):**
    1. **Unconsecrated Municipal Marshland:** The Old Bayou St. John Customhouse Cistern sits outside Camille's 1842 consecrated threshold — Sternberg's **Exception 1 does NOT shield it** from physical contest by Delacroix and Rochefort!
    2. **Christmas Day Low-Tide Floodgate Cutoff:** The Christmas Eve Gulf squall forces Orleans Parish to seal Bayou St. John's municipal floodgates **Friday Dec 25 at 7:00 PM CST**, leaving ONE narrow Christmas low-tide window to retrieve the Original 1919 Mutual Wharf Release before the vault floods solid past Saturday's noon cutoff!
    3. **Director Alois Gruber Flies to New Orleans in Person:** Gruber just filed a Geneva diplomatic manifest out of Vienna and is airborne right now, landing **Christmas evening** to sit physically beside Henri Delacroix and Sebastian Rochefort at **Saturday Dec 26 at 12:00 PM CST**!

## Active Season 3 Triggers Entering Chunk 14 Finale (Beat 177+)
1. **`trg_s3_nola_1919_bouchard_probate_dock` (45h 45m to Sat Dec 26 12:00 PM CST):** Original 1919 Mutual Wharf Release sits inside the flooded Old Bayou St. John Customhouse Cistern; must be retrieved before Friday 7:00 PM floodgate closure and delivered Saturday noon.
2. **`trg_s3_atlantic_eighth_seat_governance_audit` (45h 45m to Sat Dec 26 verdict):** Director Alois Gruber airborne to New Orleans in person for the final verdict; delivering the 1919 Mutual Wharf Release opens Haus Bruckner's 1790-1919 Atlantic books permanently.
3. **`trg_s3_gulf_atlantic_escrow_parity_clock` (45h 45m to Sat Dec 26 12:00 PM CST / 18:00 UTC):** Hard convergence compact uniting Savannah and New Orleans; Exception 1 does NOT protect unconsecrated municipal marshland; Exception 2 strictly forbids compelling any innocent mortal; **Gabriel's Beat 23 Austrian customs bar clears forever on victory or locks for life on defeat!**
4. **`trg_s3_geneva_paris_1919_fiduciary_counterlock` (45h 45m to Sat Dec 26 noon):** Celeste's immediate expulsion claw was defeated in Beat 175 by zero-default proof; Neutral Dual-Key Escrow held by **Henrik Lindholm** and **Mathilde von Sternberg** releases Celeste's 1919 Paris bank cleanly upon Saturday Dec 26 delivery.
5. *(Retired cleanly in Chunk 13: `trg_s3_vasseur_litigious_assignment_echo` expired Beat 171 via Exception 2; zero innocent mortals compelled!)*

## Permanent Costs & Hard Invariants Preserved Entering Chunk 14 Finale
- **Zero innocent Savannah or New Orleans mortals may be compelled** (Dr. Camille Bouchard-Dupre, Maître Simone Broussard, Dean Arlene Fontenot, Deputy Raynaud, Helena, Lukas Steiner, Margot Beauchamp, Marcel, Raymond Cleary, Arthur Pendelton, Owen Gallagher, Beatrice Moreau remain 100% uncompelled).
- **Katarina Petrova:** Permanent Beat 59 silver left-palm scar + Beat 119 left-rib scar; zero aliases; standing openly under her true legal name.
- **Gabriel:** Beat 59 silver rib scar + Beat 23 Austrian customs bar remains bolted until Saturday Dec 26 noon Joint Audit clears.
- **Celeste de Montclair:** Beat 59 collarbone scar + Beat 115/120 Two-Year Geneva Enforcement Censure intact; her 1919 Paris signature was vindicated inside Clarisse's micro-roll.
- **Camille's 1842 Studio Saved, `$168,200` Savannah Solidarity Cash in Parish Registry Escrow** pending Saturday Dec 26 accounting.
- **Viktor Novak permanently dead; Ludvik Kral permanently in double Austrian-Geneva iron.**

---

"""
    out_path.write_text(season3_finale_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 160:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_12.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 160, (
        f"Expected Chunk 12 checkpoint at beat_count == 160, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-3 Act II QA items before export refreshes auto items
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    auto_categories = {
        "latent_cognitive_and_emotional_state",
        "multi_hop_state_change",
        "conditional_trigger_and_effect",
    }
    preserved_curated: list[dict[str, Any]] = []
    if qa_path.exists():
        for ln in qa_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                if row.get("category") not in auto_categories:
                    preserved_curated.append(row)

    beats = build_chunk_13_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 13 (Beats 161-176), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=161):
        assert "—" not in player_move, f"Beat {offset} player_move contains an em-dash!"
        v = validate_beat(beat_json, engine, player_input=player_move)
        if v.errors or v.warnings:
            print(f"[BEAT {offset}] VALIDATION ISSUES:")
            for e in v.errors:
                print(f"  ERROR: {e}")
            for w in v.warnings:
                print(f"  WARN:  {w}")
        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {offset} produced validation warnings: {v.warnings}"

        rec = engine.apply_beat(player_move, beat_json)
        assert 350 <= rec["visible_words"] <= 500, (
            f"Beat {offset} visible_words={rec['visible_words']} outside [350, 500]"
        )
        assert v.metrics["dialogue_ratio"] >= 0.80, (
            f"Beat {offset} dialogue_ratio={v.metrics['dialogue_ratio']} below 0.80"
        )
        assert "—" not in rec["clean_script"], f"Beat {offset} clean_script contains em-dash!"
        beat_summaries.append({
            "beat_id": rec["beat_id"],
            "timestamp": rec["in_world_timestamp"],
            "scene_title": rec["scene_title"],
            "visible_words": rec["visible_words"],
            "total_words_with_notes": rec["total_words_with_notes"],
            "dialogue_ratio": v.metrics["dialogue_ratio"],
            "inline_state_changes": v.metrics["inline_state_changes"],
            "active_triggers_tracked": len(
                [t for t in engine.triggers.values() if t.status in ("planted", "active")]
            ),
        })

    # Append crisp ~140-word Season 3 Act III chronicle summary for Chunk 13 (Beats 161-176)
    engine.arc_summaries.append({
        "chunk": 13,
        "beat_range": "161-176",
        "in_world_span": "2026-12-20T19:30:00Z -> 2026-12-24T20:15:00Z",
        "summary": (
            "Facing Antwerp's 47-hour Tuesday $420,000 sheriff's auction on Dr. Camille "
            "Bouchard-Dupre's 1842 studio, uncompelled Maître Simone Broussard armed Louisiana "
            "Civil Code Article 2652 while Savannah's uncompelled circle (Marcel, Arthur "
            "Pendelton, Owen Gallagher, Margot, Helena) pooled $245,000 and Lukas Steiner's "
            "Beat 121 gray notebook exposed Etienne Vasseur's $68,400 June purchase. Honoring "
            "Helena's open-cards off-switch oath, Katarina planted trg_s3_vasseur_litigious_assignment_echo "
            "strictly on culpable immortal Vasseur; at Perdido Street Vasseur exposed $68,400 "
            "before Delacroix tripped Exception 1, yet Broussard's Article 2652 and Camille's "
            "Exception 2 saved the 1842 deed (dissolving Vasseur cleanly) at the cost of a "
            "$168,200 contested penalty escrow cloud wired to Geneva. On Wednesday Celeste's "
            "Beat 120 ink and Article Nine blocked Alois Gruber's censure grab via "
            "trg_s3_geneva_paris_1919_fiduciary_counterlock under Henrik Lindholm and Mathilde "
            "von Sternberg. On Christmas Eve Beat 1's sapphire brooch and Adeline's bronze "
            "unlocked Clarisse's 1919 micro-roll clearing Celeste and pointing to the Original "
            "1919 Mutual Wharf Release inside the unconsecrated, storm-flooded Bayou St. John "
            "Cistern as Alois Gruber flew personally to New Orleans ahead of Dec 26 noon."
        ),
    })

    # Save deterministic cumulative checkpoint (176 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("—")
    if sp_em_dashes > 0:
        sp_text = sp_text.replace(" — ", " - ").replace("—", ", ")
        (OUT_DIR / "FULL_SCREENPLAY.fountain").write_text(sp_text, encoding="utf-8")
        sp_em_dashes = sp_text.count("—")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain still contains {sp_em_dashes} em-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk13_qa(qa_path, preserved_curated)
    assert total_qa_items >= 500, f"Expected >= 500 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_14_handoff(engine, OUT_DIR / "chunk_14_handoff.md")

    chunk_13_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s3_nola_1919_bouchard_probate_dock",
        "trg_s3_atlantic_eighth_seat_governance_audit",
        "trg_s3_gulf_atlantic_escrow_parity_clock",
        "trg_s3_geneva_paris_1919_fiduciary_counterlock",
    ], f"Unexpected active triggers at Beat 176: {active_triggers}"
    assert "trg_s3_vasseur_litigious_assignment_echo" in expired_triggers

    summary = {
        "status": "SUCCESS",
        "season_3_act_3_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_13_visible_words": chunk_13_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "expired_trigger_ids": expired_triggers,
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_14_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
