#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 22 - GRAND SERIES FINALE - Season 5 Act IV (Beats 305-320) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

GRAND SERIES FINALE - Season 5 (Final Season) Act IV: Great Vladislav Hall & Six Bells in Spring.
Resumes deterministically from the verified Chunk 21 Season 5 Act III checkpoint
(beat_count == 304) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_21.py if beat_count != 304 for 100% reproducibility), advances the final 16
sequential HBO-grade beats (Beats 305-320) with strictly monotonic ISO timestamps from
Saturday Mar 20, 2027 8:15 AM CET inside Prague's Great Vladislav Hall through Saturday
Apr 3, 2027 5:55 PM EDT on Forsyth Square's blooming spring balcony, validates every beat
with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes, preserves zero innocent mortals
compelled across all 320 beats, retires ALL THREE remaining Season 5 triggers cleanly to
expired (trg_s5_vladislav_1712_quorum_continuity_compact at Beat 306,
trg_s5_barta_1712_continuity_audit_echo fired at Beat 309 and dissolved via Exception Two
'Prochazka, 1712, No Chains on Honest Craft' at Beat 310, and
trg_s5_prague_1712_founding_charter_appeal upon Great Vladislav Hall's historic perpetual
non-dynastic ratification at Beat 312), honors every permanent scar, boundary, and cost
(Celeste's Beat 120 censure intact, Harriet Hollis proudly unbought, Alois Gruber unbent,
Katarina & Gabriel's wet-ink Sunset Clause binding), and brings the 5-season epic to its
full-circle prestige-HBO curtain at Beat 320 with ZERO active triggers remaining.
"""

from __future__ import annotations

import json
import re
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


def _s5_finale_audits(
    note: str,
    *,
    include_appeal: bool = True,
    appeal_status: str = "active_latent",
    include_vladislav_compact: bool = True,
    vladislav_compact_status: str = "active_latent",
    include_barta_echo: bool = True,
    barta_echo_status: str = "active_latent",
) -> list[dict[str, Any]]:
    """Build deterministic audit rows for all currently active Season 5 Finale triggers."""
    rows: list[dict[str, Any]] = []
    if include_appeal:
        rows.append(
            {
                "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
                "status": appeal_status,
                "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                "interaction_or_collision": note,
            }
        )
    if include_vladislav_compact:
        rows.append(
            {
                "trigger_id": "trg_s5_vladislav_1712_quorum_continuity_compact",
                "status": vladislav_compact_status,
                "targets": [
                    "pc_katarina",
                    "npc_gabriel",
                    "npc_helena",
                    "npc_camille_bouchard",
                    "npc_celeste",
                    "npc_tomas_havlicek",
                    "npc_milada_kolarova",
                ],
                "interaction_or_collision": note,
            }
        )
    if include_barta_echo:
        rows.append(
            {
                "trigger_id": "trg_s5_barta_1712_continuity_audit_echo",
                "status": barta_echo_status,
                "targets": ["npc_ondrej_barta"],
                "interaction_or_collision": note,
            }
        )
    return rows


def _build_beats_305_to_308() -> list[tuple[str, dict[str, Any]]]:
    """Beats 305-308: Severing Ondrej Barta's unauthorized east-pillar Alpine splice before roll-call;
    retiring trg_s5_vladislav_1712_quorum_continuity_compact cleanly to expired at 9:42 AM CET;
    unbought Harriet Hollis dismantling Barta & Kral's 1919/1986/2027 photograph ambush; and
    Ludvik Kral's saved personal strike against Gabriel & Helena driving Barta to his fatal misstep."""

    # =========================================================================
    # BEAT 305: Great Vladislav Hall East Pillar - The Severed Wire
    # =========================================================================
    move_305 = (
        "Advancing thirteen hours and twenty-five minutes from Friday evening's snowy terrace to "
        "Saturday morning, March 20, 2027 at 8:15 AM CET (3:15 AM EDT), ninety minutes before "
        "our fifteen-day Vladislav Compact reaches full term, I step openly under my sole true "
        "legal name beside Gabriel and censured Celeste into Great Vladislav Hall's cold granite "
        "east aisle. Keeping both hands visible and leaving wholly clear-headed Interim Vault "
        "Warden Klara Dvorakova 100 percent untouched as she hands Senior Assessor Henrik Lindholm, "
        "Dr. Tomas Havlicek, and Neutral Observer Alois Gruber her certified electrician work "
        "order exposing Procurator Ondrej Barta's unauthorized east-pillar Alpine relay splice, "
        "I watch calmly as Bernese engineers unbolt the limestone access plate."
    )

    beat_305_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - EAST PILLAR ANTECHAMBER - MORNING (SATURDAY, MAR 20, 2027 - 8:15 AM CET / 3:15 AM EDT)\n\n"
        "Blue March light cuts across late-Gothic ribbed vaulting as a Bernese technician lifts a "
        "limestone panel behind the east pillar, exposing a fresh black coaxial splice. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "poised_unmasked_series_finale_threshold -> surgical_conclave_dawn_focus",
            },
            "Katarina entered Great Vladislav Hall openly ahead of the 9:45 AM Compact cutoff",
        )
        + "Wholly clear-headed Klara Dvorakova holds her certified work order squarely toward Henrik "
        "Lindholm without glancing once at Katarina.\n\n"
        "DVORAKOVA\n"
        "Save your Georgian politeness, Katarina Petrova; I did not haul this electrician log "
        "up Hradcany stairs for Savannah's smile. I did it because Procurator Ondrej Barta wired "
        "an off-docket Alpine video splice behind my castle masonry to bypass Bern's cutoff switch! "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "chilly_independent_professionalism -> fierce_bohemian_custodial_integrity",
                "knowledge_gained": "east_pillar_alpine_relay_splice_physically_verified_before_lindholm",
            },
            "Wholly uncompelled Klara Dvorakova physically exposed Barta's east-pillar splice to Lindholm",
        )
        + "Inspect the copper lead yourself, Assessor Lindholm.\n\n"
        "STRANSKY\n"
        "Outrageous! Dean Havlicek, Interim Warden Dvorakova has zero jurisdiction over Great "
        "Vladislav Hall's wiring! She is feeding Geneva raw gossip ninety minutes before roll-call "
        "to smear Examiner Barta in front of our American guests!\n\n"
        "GRUBER\n"
        "Quiet your heels, Bailiff Stransky. That is not gossip inside that limestone niche; that "
        "is live braided copper bypassing Bern's switchboard. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "lucid_strategic_gravity -> crisp_neutral_wire_enforcement",
            },
            "Alois Gruber enforced Vladislav Compact Exception One against Barta's illegal wire splice",
        )
        + "As Neutral Constitutional Observer, I remind Prague's bench of Vladislav Compact "
        "Exception One: unauthorized tampering with Ludvik Kral's Alpine video feed forfeits "
        "constitutional standing on the stroke.\n\n"
        "HAVLICEK\n"
        "Enough, Radek. Step back behind the bench rail immediately. Bernese engineer, sever that "
        "unauthorized east-pillar lead cleanly and bolt an official Geneva lead seal across the box. "
        + sc(
            "W",
            "location",
            "prague_great_vladislav_hall",
            50,
            {
                "access_security": "east_pillar_alpine_splice_severed_and_sealed_by_bern_engineers",
                "atmosphere": "crisp_pre_conclave_gothic_tension",
            },
            "Bern engineers physically severed and lead-sealed Barta's unauthorized east-pillar Alpine splice",
        )
        + "When ten o'clock strikes, only Bern's single vetted line enters my hall.\n\n"
        "CELESTE\n"
        "My Beat One-Twenty censure sits spotless on my collar, Tomas, and your Examiner just got "
        "caught rigging cables behind a pillar before breakfast. Do not imagine Ondrej Barta left "
        "himself without a backup toggle beneath his desk either.\n\n"
        "LINDHOLM\n"
        "Noted, Madame Celeste. My engineers will sweep Examiner Barta's lectern before nine-thirty, "
        "and at nine forty-two sharp I call pre-conclave quorum to retire our fifteen-day compact "
        "cleanly ahead of expiry. Take your gallery places, everyone.\n\n"
        "GABRIEL\n"
        "One cable cut in broad daylight without bending a single mind. Ninety minutes until "
        "Great Vladislav Hall decides three hundred fifteen years, Katarina; let us meet Helena, "
        "Camille, and Harriet at the south doors."
    )

    beat_305 = {
        "turn_metadata": {
            "beat_id": 305,
            "scene_title": "The Severed Wire Behind East Stone",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T07:15:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 8:15 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 25 minutes",
            "calendar_check": "Advances monotonically +13h25m from Beat 304 (2027-03-19T18:50:00Z) to Sat Mar 20, 2027 8:15 AM CET (3:15 AM EDT).",
            "why_cut_here": "Pays off Klara Dvorakova's Beat 299 splice discovery in daylight, neuters Barta's primary east-pillar wire trap via Alois Gruber and Bernese engineers, and tees up 9:42 AM Compact retirement.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Klara Dvorakova and Katarina want Bern to sever Barta's illegal east-pillar Alpine splice before roll-call; Stransky tries to shout them down.",
                    "what_if_they_fail": "Barta feeds Ludvik Kral's unvetted forged mortality exhibits straight past Bern's cutoff switch during cross-examination.",
                    "why_now": "90 minutes remain until the 9:45 AM CET Vladislav Compact cutoff and 10:00 AM Final High Conclave.",
                },
                "value_charge_flip": "wire_control: hardline_rigged -> bern_secured_yet_backup_suspected",
                "active_opposition_and_clock": "Vladislav 15-day compact ticking at 358.5h/360h; Stransky defending Barta; Kral waiting behind Alpine iron.",
                "someone_behaves_badly": "Bailiff Radek Stransky tries shouting down Klara Dvorakova in front of Geneva and Vienna to shield Barta's illegal splice.",
            },
            "core_problem": "IS: Barta wired an illegal Alpine video bypass behind Vladislav Hall's east pillar. SHOULD: Great Vladislav Hall must run strictly on Bern's single vetted wire under Compact Exception One.",
            "pressure_and_dilemma": "Must neutralize Barta's technical rig in broad daylight without tipping off Barta's armed Vysehrad echo prematurely.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "Vladislav 15-day compact (358.5h/360h) Exception One actively enforced by Alois Gruber to sever Barta's east-pillar splice; 60-day Prague Appeal (1433.75h/1440h) entering final morning; Barta's Vysehrad echo remains armed and latent."
            ),
            "who_knows_what": {
                "npc_klara_dvorakova": {
                    "knows": ["Barta's east-pillar splice has been physically severed and lead-sealed by Bern", "She still owes Katarina zero personal friendship"],
                    "falsely_believes": ["Severing the east pillar eliminates all covert switches inside Vladislav Hall"],
                    "hides": ["Quiet pride that Prague's stacks are cleaner today than under Cerny"],
                    "must_not_know": ["Details of Katarina's Vysehrad echo planted on Barta in Beat 301"],
                },
                "npc_radek_stransky": {
                    "knows": ["Bern just severed Barta's east-pillar splice and Havlicek ordered him behind the rail"],
                    "falsely_believes": ["Barta's photograph ambush and Zeman's Alpine seals will still carry the floor"],
                    "hides": ["Urgent need to whisper a warning to Barta before ten"],
                    "must_not_know": ["Katarina planted trg_s5_barta_1712_continuity_audit_echo at Vysehrad"],
                },
            },
            "cause_and_effect": "Beat 299 Dvorakova splice discovery & Beat 304 dusk audio test -> Because Dvorakova brings her electrician log to Lindholm at dawn, Bern severs the east-pillar bypass -> Forces Barta toward a riskier floor maneuver later.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_klara_dvorakova",
                    "obvious_cliche_reaction": "Warmly smiling at Katarina as a new ally.",
                    "original_chosen_reaction": "Rebuffing politeness sharply while fiercely defending castle masonry and paleographic integrity.",
                    "new_light_reframe": "Proves her autonomy is 100% real and uncompelled.",
                    "voice_fingerprint_check": "Crisp Bohemian archivist cadence grounded in masonry and logs.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Cheering for Savannah's victory.",
                    "original_chosen_reaction": "Silencing Stransky with dry statutory precision citing braided copper and Exception One.",
                    "new_light_reframe": "Maintains Gruber's formidable neutral Viennese dignity.",
                    "voice_fingerprint_check": "Unruffled Habsburg banker-jurist understatement.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three-century Prague muscle memory balanced by calm Savannah daylight discipline.",
                    "whole_life_pressure": "Three permanent scars beneath charcoal wool; 90 minutes to the final verdict of five seasons.",
                    "sensory_perceptions": {"sight": "Braided black copper snipped clean inside limestone", "hearing": "Lead seal pliers clamping shut", "touch_and_kinesthetics": "Cold granite draft on wrists", "smell": "Limestone dust and pine floor wax", "taste": "Clean bitter coffee"},
                    "triggered_memories": ["Running down wet Prague alleys in 1712 with smoke on her sleeves"],
                    "emotions": {"surface_emotion": "composed_unmasked_stillness", "hidden_underlying_emotion": "sharp_quiet_resolve"},
                    "needs": ["Keep Barta's echo silent until the exact floor breach", "Protect every mortal delegate"],
                    "intentions": "Meet Helena, Camille, and Harriet at the south arch before 9:42 AM roll-call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "100% clear-headed paleographer honor protecting Hradcany's true record.",
                    "whole_life_pressure": "Vault keys heavy at her hip; spring humidity checks overdue at Staromestska.",
                    "sensory_perceptions": {"sight": "Bern's silver wire cutters snipping Barta's illegal lead", "hearing": "Stransky's bluster cut off by Gruber", "touch_and_kinesthetics": "Stiff wool collar against jaw", "smell": "Cold stone and solder flux", "taste": "Dry mint"},
                    "triggered_memories": ["Spotting the scraped hemp hole on gutter four in Savannah"],
                    "emotions": {"surface_emotion": "frosty_archivist_indignation", "hidden_underlying_emotion": "fierce_custodial_pride"},
                    "needs": ["Keep Vladislav Hall's record spotless", "Preserve cool distance from Katarina"],
                    "intentions": "Take her warden's seat beside authentic brass-bound 1712 Annex Four.",
                    "internal_monologue": "Barta treated castle granite like a back-alley telegraph pole. Whatever I think of Katarina Petrova's manners on Factors Walk, nobody wires dirty copper behind my pillars.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of Viennese institutional calculation watching whether open craft beats blood-oaths.",
                    "whole_life_pressure": "Evening express back to Vienna already booked; banking cables waiting in Zurich.",
                    "sensory_perceptions": {"sight": "Lead seal stamping shut over severed copper", "hearing": "Echoing boots along Gothic ribs", "touch_and_kinesthetics": "Gloved palm resting on ebony cane", "smell": "Cold snow air and beeswax", "taste": "Viennese roast"},
                    "triggered_memories": ["Watching Katarina turn down his Christmas night buyout in New Orleans"],
                    "emotions": {"surface_emotion": "glacial_neutral_command", "hidden_underlying_emotion": "keen_intellectual_reckoning"},
                    "needs": ["Guarantee an unassailable procedural record", "Keep Vienna respected regardless of outcome"],
                    "intentions": "Observe roll-call cleanly and reserve Vienna's closing statement for the final vote.",
                    "internal_monologue": "Crude work by Barta, hiding copper inside limestone before nine o'clock. If Prague's hardliners rely on basement splices to defeat a South Carolina wharf surveyor, then perhaps their century truly ended.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady vigilance guarding Katarina's flank and honoring Beat 163's open-cards ink.",
                    "whole_life_pressure": "Cream Exception Two card folded dry beside his Beat 1 silver pocket watch.",
                    "sensory_perceptions": {"sight": "Tall ribbed Gothic windows brightening with morning sun", "hearing": "Celeste's dry French warning", "touch_and_kinesthetics": "Warm brass flask inside wool lining", "smell": "Old stone and winter cedar", "taste": "Black coffee"},
                    "triggered_memories": ["Standing on Forsyth balcony in November refusing Katarina's rye glass"],
                    "emotions": {"surface_emotion": "calm_grounded_readiness", "hidden_underlying_emotion": "fierce_protective_pride"},
                    "needs": ["Escort Savannah's delegates cleanly", "Hold Exception Two dry for Barta"],
                    "intentions": "Walk with Katarina to the south doors to greet Helena, Camille, Ingrid, and Harriet.",
                    "internal_monologue": "One wire down, and Celeste is dead right that Barta keeps a spare trick beneath his podium. Let him try it; the cream card sits dry right beside my silver watch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Armed trg_s5_barta_1712_continuity_audit_echo coiled silent beneath his 1712 Exchequer honor.",
                    "whole_life_pressure": "Preparing his enlarged 1919/1986/2027 photograph portfolio in the west robing room.",
                    "sensory_perceptions": {"sight": "Glossy archival prints laid in chronological order", "hearing": "St. Vitus bells counting down to nine", "touch_and_kinesthetics": "Cold ivory paper cutter", "smell": "Darkroom fixer and ink", "taste": "Black Bohemian tea"},
                    "triggered_memories": ["Drafting Jan Prochazka's 1712 servitude warrant beside forty gold ducats"],
                    "emotions": {"surface_emotion": "bloodless_examiner_confidence", "hidden_underlying_emotion": "wary_irritation_over_east_pillar"},
                    "needs": ["Rattle Harriet Hollis on camera", "Keep his 1712 fee receipt buried"],
                    "intentions": "Verify his secondary under-desk toggle before stepping onto Vladislav's floor.",
                    "internal_monologue": "Even if Dvorakova's busy fingers sniffed the east pillar, I still have Zeman's Alpine pouch and three unaging portraits that will freeze South Carolina's blood cold.",
                    "offscreen_activity": "Checks his enlarged 1919/1986/2027 photograph dossier and confirms Zeman's Alpine pouch holds both Exception One 1712 seals.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_305_script},
        "player_handoff": {
            "active_dilemma": "Barta's east-pillar wire is severed and sealed, leaving ninety minutes until Great Vladislav Hall opens roll-call to retire the 15-day Vladislav Compact.",
            "prompt": "How do you escort Savannah, New Orleans, and Charleston into Great Vladislav Hall ahead of 9:45 AM CET?",
        },
    }

    # =========================================================================
    # BEAT 306: Great Vladislav Hall - Six Cities Under Ribbed Vaults
    # =========================================================================
    move_306 = (
        "Advancing one hour and twenty-seven minutes to Saturday morning, March 20, 2027 at "
        "9:42 AM CET (4:42 AM EDT / 3:42 AM CDT), three minutes ahead of our fifteen-day "
        "Vladislav Compact expiry, I walk openly under my sole true legal name beside Gabriel "
        "and censured Celeste into the soaring Gothic nave of Great Vladislav Hall. Taking my "
        "non-voting gallery place respectfully behind the wooden rail while Sovereign Eighth Peer "
        "Helena wearing her Beat 1 sapphire brooch, Dr. Camille Bouchard-Dupre, Frau Ingrid "
        "Steiner, Magistrate Beatrice Moreau, and wholly unbought Harriet Hollis clutching her "
        "scuffed steel King Street thermos step directly to the mortal delegate bench before "
        "live six-city screens, I watch Senior Assessor Henrik Lindholm call pre-conclave quorum "
        "to retire trg_s5_vladislav_1712_quorum_continuity_compact cleanly to expired."
    )

    beat_306_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 9:42 AM CET / 4:42 AM EDT / 3:42 AM CDT)\n\n"
        "High March sun floods sixty-meter vaulted stone ribs where Europe's full High Seat quorum "
        "sits opposite the mortal delegate bench. On glowing twin screens watch Savannah's home "
        "circle (Marcel, Margot, Arthur, Owen, Raymond, Lukas) beside New Orleans (Maître Broussard, "
        "Dean Fontenot) and Charleston's Commissioner Eleanor Rutledge. Unbought Harriet Hollis "
        "sets her scuffed steel King Street thermos squarely beside original brass-bound 1712 "
        "Annex Four.\n\n"
        "LINDHOLM\n"
        "Nine forty-two Central European, three minutes ahead of our three-hundred-sixty-hour "
        "compact clock! Full triple-chamber quorum stands physically verified inside Great "
        "Vladislav Hall: Prague's 1712 Founding College, Lake Geneva, House Sternberg, Zurich, "
        "Bern, Neutral Observer Vienna, and living mortal delegates from Savannah, New Orleans, "
        "and Charleston! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_vladislav_1712_quorum_continuity_compact",
            100,
            {
                "activation_status": "active -> expired",
                "reason": "Full six-city triple-chamber quorum convened cleanly ahead of 9:45 AM CET cutoff with zero safe-conduct breaches, zero innocent mortals compelled, and Barta's east-pillar splice neutralized in daylight",
            },
            "Henrik Lindholm certified six-city compliance and retired trg_s5_vladislav_1712_quorum_continuity_compact cleanly to expired",
            trigger_id="trg_s5_vladislav_1712_quorum_continuity_compact",
            targets=["pc_katarina", "npc_gabriel", "npc_helena", "npc_camille_bouchard", "npc_celeste", "npc_tomas_havlicek", "npc_milada_kolarova"],
        )
        + "With zero safe-conduct breaches, zero innocent mortals compelled across three hundred "
        "six days of record, and the unauthorized east-pillar wire severed, the Fifteen-Day "
        "Vladislav Quorum Continuity Compact stands SATISFIED AND PERMANENTLY RETIRED!\n\n"
        "HELENA\n"
        "Entered from the mortal custodians' bench, Assessor Lindholm, with Katarina Petrova and "
        "Monsieur Gabriel seated cleanly behind the non-voting gallery rail per Article Six! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "radiant_unmasked_prague_convergence -> steady_sovereign_conclave_poise",
            },
            "Helena anchored the mortal delegate bench visibly separated from non-voting immortals",
        )
        + "Clarisse's 1790 brass seal, rescued 1791 foundry deeds, and Savannah's first rotating "
        "board minutes stand open on oak.\n\n"
        "CAMILLE\n"
        "Matched by Adeline's 1919 bronze counter-seal and Tulane's Bayou St. John Ironwork Chair "
        "grant ledger, Dean Havlicek. Every penny of Clarisse's eighteen-thousand-ounce public "
        "endowment remains untouched.\n\n"
        "HARRIET\n"
        "And put one plain sentence in your Swiss ledger before anybody starts speeches, Assessor "
        "Lindholm! "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "unbought_charleston_grit -> razor_civic_auditor_command",
            },
            "Unbought Harriet Hollis asserted Charleston's independent municipal audit standing on Vladislav's floor",
        )
        + "My Mala Strana pension room was paid off Charleston's municipal voucher, my thermos "
        "holds King Street coffee, and I answer to Commissioner Rutledge on that screen, not to "
        "Savannah or Vienna!\n\n"
        "RUTLEDGE (V.O.)\n"
        "Confirmed live from East Bay Street, Assessor Lindholm! Charleston's audit book stands "
        "open and unbought.\n\n"
        "HAVLICEK\n"
        "Noted with grave respect, Miss Hollis and Commissioner Rutledge. Fifteen-day compact "
        "retired clean; now the final hours of Prague's Sixty-Day 1712 Founding-Charter Appeal "
        "open on the stroke of ten. "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "austere_bohemian_skepticism -> solemn_constitutional_opening",
            },
            "Dean Tomas Havlicek convened the Final High Conclave Triple-Chamber Stress Audit",
        )
        + "Bernese engineers, unmute the sole vetted Alpine remand video feed. Senior Constitutional "
        "Examiner Ondrej Barta, take the floor beside petitioner Ludvik Kral."
    )

    beat_306 = {
        "turn_metadata": {
            "beat_id": 306,
            "scene_title": "Six Cities Under Ribbed Vaults",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T08:42:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 9:42 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 27 minutes",
            "calendar_check": "Advances monotonically +1h27m from Beat 305 (2027-03-20T07:15:00Z) to Sat Mar 20, 2027 9:42 AM CET (3 minutes ahead of 9:45 AM CET / 360h Vladislav Compact expiry).",
            "why_cut_here": "Cleanly retires Trigger #1 (trg_s5_vladislav_1712_quorum_continuity_compact -> expired) ahead of its 360h deadline and opens the Final High Conclave with Ondrej Barta and Ludvik Kral taking the floor.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah, New Orleans, and Charleston want Lake Geneva to certify quorum and retire the 15-day compact cleanly; Barta and Kral wait to ambush them at ten.",
                    "what_if_they_fail": "50-year Hradcany probationary regency under Compact Exception Two.",
                    "why_now": "3 minutes remain before the 360-hour Vladislav Compact expires at 9:45 AM CET.",
                },
                "value_charge_flip": "quorum_standing: conditional_compact -> permanently_retired_entering_final_trial",
                "active_opposition_and_clock": "60-day Prague Appeal (1435.2h/1440h); Procurator Barta rising; Ludvik Kral's Alpine video coming live.",
                "someone_behaves_badly": "Harriet Hollis cuts briskly across grand European ceremony to remind Lake Geneva she owes neither Savannah nor Vienna a dime.",
            },
            "core_problem": "IS: All six cities have converged under one Gothic roof, retiring the 15-day compact, yet Hradcany's Stress Audit and Kral's video cross-examination now begin. SHOULD: Mortal custodianship must prove self-governing durability without immortal shields.",
            "pressure_and_dilemma": "Katarina and Gabriel must stay visibly seated behind the non-voting gallery rail honoring Article Six while Helena, Camille, and unbought Harriet face Barta and Kral head-on.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "trg_s5_vladislav_1712_quorum_continuity_compact satisfied and retired cleanly to expired at 9:42 AM CET (359.95h/360h); 60-day Prague Appeal enters decisive final session; Barta's Vysehrad echo armed and latent.",
                vladislav_compact_status="expired_explicitly",
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Vladislav 15-day compact is now permanently retired", "Barta holds enlarged archival photographs aimed at Harriet Hollis"],
                    "falsely_believes": ["Bern's wire sweep eliminated every covert toggle near Barta's desk"],
                    "hides": ["Steady grip on her Beat 1 sapphire brooch beside her board minutes"],
                    "must_not_know": ["Exact phrasing of Ludvik Kral's saved personal strike"],
                },
                "npc_harriet_hollis": {
                    "knows": ["Savannah's Article Six bars immortals from executive boardrooms", "Barta intends to wave old photographs to rattle her"],
                    "falsely_believes": ["European elders only care about maritime accounting rather than centuries-old blood feuds"],
                    "hides": ["Quiet pride in Commissioner Rutledge watching live from East Bay Street"],
                    "must_not_know": ["Details of Katarina's Vysehrad compulsion planted on Barta"],
                },
            },
            "cause_and_effect": "Beat 305 east-pillar splice severed -> Because all six cities satisfy quorum ahead of 9:45 AM CET, Lindholm retires trg_s5_vladislav_1712_quorum_continuity_compact -> Opens Great Vladislav Hall's Final Stress Audit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Giving a lofty speech praising Savannah's heroism.",
                    "original_chosen_reaction": "Setting her scuffed King Street thermos beside 1712 brass and citing her municipal voucher and East Bay Street.",
                    "new_light_reframe": "Grounds the grand medieval hall in incorruptible Lowcountry realism.",
                    "voice_fingerprint_check": "Plain, blunt South Carolina surveyor syntax.",
                },
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Showing warm favoritism toward Savannah.",
                    "original_chosen_reaction": "Logging exact timestamps, zero breaches, and crisp Swiss statutory retirement.",
                    "new_light_reframe": "Elevates the verdict's constitutional gravity.",
                    "voice_fingerprint_check": "Impartial Bernese jurist exactitude.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Honoring her wet-ink Sunset Clause calmly behind the wooden gallery rail.",
                    "whole_life_pressure": "Watching Helena, Camille, and Harriet carry the floor wholly unshielded.",
                    "sensory_perceptions": {"sight": "Harriet's steel thermos glinting beside 1712 brass Annex Four", "hearing": "Lindholm's gavel retiring the 15-day compact", "touch_and_kinesthetics": "Warm oak gallery rail under her scarred left palm", "smell": "Beeswax, old paper, and cold stone", "taste": "Clean air"},
                    "triggered_memories": ["Sitting behind Whitaker Archive's wooden rail in Beat 273"],
                    "emotions": {"surface_emotion": "serene_non_voting_discipline", "hidden_underlying_emotion": "fierce_quiet_admiration"},
                    "needs": ["Watch Barta's exact move on the floor", "Keep zero mortals touched"],
                    "intentions": "Wait calmly behind the rail as Barta and Kral open cross-examination.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain-immune clarity backed by five seasons of living craft.",
                    "whole_life_pressure": "Spring apprentices back on Bull Street waiting for her Monday workshop.",
                    "sensory_perceptions": {"sight": "Sixty-meter Gothic stone arches rising above her grandfather's dividers", "hearing": "Marcel and Margot cheering softly on Savannah's muted feed", "touch_and_kinesthetics": "Cool sapphire brooch pinned neat on dark wool", "smell": "Lemon vervain from her coat pocket", "taste": "Herbal tea"},
                    "triggered_memories": ["Standing on Tybee stone holding Marcel's cold-wax box"],
                    "emotions": {"surface_emotion": "steady_sovereign_command", "hidden_underlying_emotion": "braced_focus_for_barta"},
                    "needs": ["Prove Savannah governs itself without immortal shields", "Back Harriet cleanly"],
                    "intentions": "Answer Barta and Kral strictly on Article Six and living craft.",
                    "internal_monologue": "One compact down, two triggers left, and Katarina is sitting quietly behind the wooden rail right where she promised. Let Barta bring his photographs.",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought King Street stubbornness immune to European grandeur.",
                    "whole_life_pressure": "Left her dockside timber inspection schedule with her assistant until Monday.",
                    "sensory_perceptions": {"sight": "Ancient European peers staring down from oak benches", "hearing": "Eleanor Rutledge's steady Carolina voice on the speaker", "touch_and_kinesthetics": "Warm steel thermos cap under rough knuckles", "smell": "Dark Charleston roast", "taste": "Black coffee"},
                    "triggered_memories": ["Tearing Willem van Dijk's $140,000 hush-money waiver in half on camera"],
                    "emotions": {"surface_emotion": "blunt_lowcountry_composure", "hidden_underlying_emotion": "quiet_pride_in_honest_books"},
                    "needs": ["Keep Charleston's brass stamp uncompromised", "Shut down European theatrics"],
                    "intentions": "Answer Barta's photograph trick flatly on municipal audit law.",
                    "internal_monologue": "Sixty-meter stone ceilings do not change how double-entry bookkeeping works. If this Prague prosecutor thinks an old photograph scares me off an honest ledger, he never met a Lowcountry surveyor.",
                },
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "390 years of sincere constitutional skepticism meeting living counter-evidence.",
                    "whole_life_pressure": "Hradcany's minority elders watching his every word from the north gallery.",
                    "sensory_perceptions": {"sight": "Katarina Petrova sitting voluntarily behind the wooden gallery rail", "hearing": "Harriet Hollis citing her municipal voucher", "touch_and_kinesthetics": "Heavy 1712 walnut gavel resting cool in his palm", "smell": "Aged parchment and winter air", "taste": "Dry water"},
                    "triggered_memories": ["Sealing Annex Four shut in 1848 out of genuine dread of mortal decay"],
                    "emotions": {"surface_emotion": "solemn_judicial_gravity", "hidden_underlying_emotion": "deepening_intellectual_reckoning"},
                    "needs": ["Conduct an unimpeachable final stress audit", "Discover whether mortal craft truly holds"],
                    "intentions": "Give Barta and Kral their lawful floor without permitting illegal wire tricks.",
                    "internal_monologue": "She really did sit behind the wooden rail without being ordered, and that Charleston woman brought a tin thermos into Vladislav Hall. Now let the stress audit speak.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "610 years of unbroken dynastic fury sharpened behind Alpine iron.",
                    "whole_life_pressure": "Double Austrian-Geneva iron cuffs bolted to his alpine remand chair.",
                    "sensory_perceptions": {"sight": "Red broadcast camera tally light clicking on", "hearing": "Bernese marshal unlocking his audio channel", "touch_and_kinesthetics": "Cold iron biting wrists", "smell": "Damp alpine concrete", "taste": "Metallic bitterness"},
                    "triggered_memories": ["Katarina catching his silver pin in Vienna and stealing his throne"],
                    "emotions": {"surface_emotion": "glacial_patrician_contempt", "hidden_underlying_emotion": "venomous_desperation"},
                    "needs": ["Shatter Harriet Hollis's nerve", "Split Helena and Gabriel from Katarina"],
                    "intentions": "Spring the unaging photographs and his saved personal strike the second his mic opens.",
                    "internal_monologue": "They severed Barta's east-pillar wire, yet Zeman's pouch still holds both 1712 seals and my camera just turned green. Let us see how long Georgia daylight lasts.",
                    "offscreen_activity": "Straightens in his Alpine iron remand chair beside Advocate Dr. Martin Zeman as Bern unmutes his live video channel into Great Vladislav Hall.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_306_script},
        "player_handoff": {
            "active_dilemma": "The 15-day Vladislav Compact is cleanly expired; Procurator Ondrej Barta and live Alpine Ludvik Kral now take the floor to spring their unaging-photograph ambush on Harriet Hollis.",
            "prompt": "How do you hold your non-voting gallery ground as Barta and Kral strike?",
        },
    }

    # =========================================================================
    # BEAT 307: Three Portraits Under High Vaults
    # =========================================================================
    move_307 = (
        "Advancing twenty-eight minutes to Saturday morning, March 20, 2027 at 10:10 AM CET "
        "(5:10 AM EDT / 4:10 AM CDT) inside Great Vladislav Hall as St. Vitus bells finish "
        "ten and Bern's vetted Alpine remand monitor lights up with chained Ludvik Kral beside "
        "Advocate Dr. Martin Zeman, I remain completely motionless behind the wooden gallery rail "
        "beside Gabriel and censured Celeste. Watching Procurator Ondrej Barta stride before "
        "the six-city lens to lay enlarged archival photographs of my face from 1919 New Orleans, "
        "1986 Charleston, and 2027 Savannah straight beneath unbought Harriet Hollis's nose, I "
        "do not speak a syllable or reach for a single mortal mind, trusting Harriet, Helena, "
        "and Camille to answer in pure daylight."
    )

    beat_307_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 10:10 AM CET / 5:10 AM EDT)\n\n"
        "On the high Alpine screen sits chained Ludvik Kral beside uncompelled Advocate Dr. Martin "
        "Zeman. Procurator Ondrej Barta sweeps cleanly across the stone floor, slapping three "
        "enlarged archival prints down directly beneath Harriet Hollis's scuffed steel thermos: "
        "New Orleans 1919, Charleston 1986, Savannah 2027, one identical unaging woman.\n\n"
        "BARTA\n"
        "Look closely under High Conclave lamps, Miss Harriet Hollis and Commissioner Eleanor "
        "Rutledge! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ondrej_barta",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "bloodless_examiner_confidence -> razor_mortal_exposure_strike",
            },
            "Ondrej Barta sprang the 1919/1986/2027 unaging-photograph ambush directly before Harriet Hollis",
        )
        + "October 1919 Bourbon Street, October 1986 King Street Wharf, and this winter on Bull "
        "Street: one hundred and eight years, zero gray hairs, zero lines around the eyes! "
        "Now swear honestly to Zurich, Bern, and Prague whether Charleston's civic audit is "
        "anything more than a naive mortal curtain masking five-century immortals!\n\n"
        "KRAL (V.O.)\n"
        "Answer him, Miss Hollis! Forty years ago that exact face burned your father's two "
        "wooden lighters to the waterline, and she has not aged one afternoon since! Pull your "
        "brass Charleston stamp off their fraudulent charter before South Carolina learns what "
        "sort of ghosts sign Savannah's mail!\n\n"
        "A stark hush drops over Zurich's Verena von Hallwyl and Bern's Jakob Moser. Unbought "
        "Harriet Hollis does not blink, recoil, or push her chair back an inch. She pours one "
        "inch of black coffee into her tin cap and stares dead level over her spectacles at Barta.\n\n"
        "HARRIET\n"
        "Are you finished waving glossy souvenirs, Mister Barta? Good, because I have been "
        "walking King Street Wharf since nineteen eighty-six, and I have working eyes in my head! "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            50,
            {
                "emotional": "razor_civic_auditor_command -> unshakable_lowcountry_institutional_steel",
                "knowledge_gained": "dismantled_barta_and_kral_unaging_photograph_ambush_live_on_record",
            },
            "Harriet Hollis refused mortal panic and dismantled Barta's photograph ambush with Lowcountry audit rigor",
        )
        + "I already clocked half a dozen queer things about Miss Petrova's face back in January! "
        "Do you know why I did not run screaming down East Bay Street? Because Charleston does "
        "NOT audit fairy tales or birthday cakes! I audit Article Six executive sessions, municipal "
        "escrow wires, and honest craft deeds!\n\n"
        "RUTLEDGE (V.O.)\n"
        "And read Article Six Amendment One aloud for Prague's bench, Miss Hollis: neither "
        "Katarina Petrova nor Monsieur Gabriel holds a single board vote, bank signature, or "
        "chair inside executive deliberation! Even if Miss Petrova lived since George Washington, "
        "she cannot move one dime of Bull Street or Tulane's endowment!\n\n"
        "HELENA\n"
        "Look at our certified February and March board minutes beside those photographs, Dean "
        "Havlicek! Savannah's seven-year rotating mortal board already ran two spring budget "
        "votes and funded four craft apprentices with zero immortals inside the building!\n\n"
        "HALLWYL\n"
        "Remarkable. Not one flinch from South Carolina, Tomas, and zero immortal votes on the "
        "books. Your photograph ambush just broke on Lowcountry granite, Examiner Barta.\n\n"
        "KOLAROVA\n"
        "Quiet in the Zurich bench, Verena. Look at the Alpine screen: petitioner Ludvik Kral "
        "has not surrendered his microphone yet."
    )

    beat_307 = {
        "turn_metadata": {
            "beat_id": 307,
            "scene_title": "Three Portraits Under High Vaults",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T09:10:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 10:10 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "28 minutes",
            "calendar_check": "Advances monotonically +28m from Beat 306 (2027-03-20T08:42:00Z) to Sat Mar 20, 2027 10:10 AM CET.",
            "why_cut_here": "Pays off Stransky's Beat 267 question and Barta's Beat 297 photograph ambush cleanly as unbought Harriet Hollis refuses mortal panic and dismantles the trap on Article Six institutional law.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Barta and Kral want Harriet Hollis to panic and yank Charleston's audit seal; Harriet wants to keep South Carolina's books square without immortal melodrama.",
                    "what_if_they_fail": "Barta loses his cleanest legal argument for Mortal-Exposure disqualification.",
                    "why_now": "Opening strike of Great Vladislav Hall's Stress Audit on live six-city video.",
                },
                "value_charge_flip": "mortal_exposure_threat: lethal_ambush -> neutralized_by_unbought_institutional_grit",
                "active_opposition_and_clock": "60-day Prague Appeal (1435.67h/1440h); Kral pivoting to his saved personal strike; Barta's Vysehrad echo still armed.",
                "someone_behaves_badly": "Harriet Hollis casually pours King Street coffee into her tin cap right on top of Barta's dramatic European reveal.",
            },
            "core_problem": "IS: Barta and Kral bet five centuries of immortal secrecy that an ordinary mortal auditor will panic over unaging photographs. SHOULD: Honest civic governance cares about binding institutional firewalls, not parlor melodrama.",
            "pressure_and_dilemma": "Katarina must remain silent behind the gallery rail without rescuing Harriet, proving the Sunset Clause holds under live fire.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "60-day Prague Appeal (1435.67h/1440h) live on floor; Barta's photograph ambush just failed cleanly against unbought Harriet Hollis; Barta's Vysehrad echo remains armed and latent (he has not yet tried barring Charleston or splicing the feed).",
                include_vladislav_compact=False,
            ),
            "who_knows_what": {
                "npc_ondrej_barta": {
                    "knows": ["Harriet Hollis completely ignored his unaging-photograph ambush and swayed Verena von Hallwyl"],
                    "falsely_believes": ["Ludvik Kral's personal strike plus his own motion to bar Charleston and trip his under-desk bypass will still swing Havlicek"],
                    "hides": ["Covert under-desk toggle linked to Kral's unvetted forged mortality slides"],
                    "must_not_know": ["Katarina's Vysehrad echo will fire the instant he tries barring Charleston or feeding the splice"],
                },
                "npc_harriet_hollis": {
                    "knows": ["Her Article Six institutional discipline just broke Barta's shock gambit"],
                    "falsely_believes": ["Kral's remaining rant will just be more photograph noise"],
                    "hides": ["Quiet satisfaction seeing Commissioner Rutledge back her word-for-word"],
                    "must_not_know": ["Barta's Vysehrad echo is poised to fire"],
                },
            },
            "cause_and_effect": "Beat 298 candor wire & Beat 302 Harriet flying to Prague -> Because Harriet prepared on Article Six institutional firewalls rather than velvet secrecy, Barta's 1919/1986/2027 photographs bounce off her -> Forces Kral into his personal strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Gasping in terror or delivering a tearful speech defending Katarina's goodness.",
                    "original_chosen_reaction": "Pouring King Street coffee into her tin cap and stating bluntly she audits Article Six books, not birthday cakes.",
                    "new_light_reframe": "Makes unbought institutional grit stronger than immortal secrecy.",
                    "voice_fingerprint_check": "Unmistakable blunt Charleston waterfront realism.",
                },
                {
                    "character_id": "npc_verena_von_hallwyl",
                    "obvious_cliche_reaction": "Waiting silently until the end of the scene.",
                    "original_chosen_reaction": "Audibly registering from Zurich's bench that Barta's ambush broke on granite.",
                    "new_light_reframe": "Shows the Alpine swing vote tilting live.",
                    "voice_fingerprint_check": "Crisp Zurich banking economy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep quiet awe watching unbought honesty outclass three centuries of velvet cover-ups.",
                    "whole_life_pressure": "Watching Barta's hands drift closer to his lectern edge.",
                    "sensory_perceptions": {"sight": "Harriet calmly pouring steaming coffee beside 1919 and 1986 photos", "hearing": "Hallwyl's crisp Zurich verdict", "touch_and_kinesthetics": "Gabriel's steady shoulder two inches beside hers", "smell": "Charleston coffee cutting across old incense", "taste": "Dry breath"},
                    "triggered_memories": ["Standing behind Harriet's porch rail in January expecting anger"],
                    "emotions": {"surface_emotion": "composed_silent_stillness", "hidden_underlying_emotion": "profound_humbled_respect"},
                    "needs": ["Keep watching Barta's desk hands", "Stay strictly behind the non-voting rail"],
                    "intentions": "Brace for Kral's saved personal strike against Gabriel and Helena.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of Lowcountry waterfront grit rejecting intimidation.",
                    "whole_life_pressure": "Wants to finish this docket cleanly and make Sunday's flight home.",
                    "sensory_perceptions": {"sight": "Barta's glossy prints curling slightly beside her steel thermos", "hearing": "Kral's snarl cracking through the Alpine speaker", "touch_and_kinesthetics": "Warm tin coffee cap in her calloused palm", "smell": "Roast chicory and wax", "taste": "Strong hot coffee"},
                    "triggered_memories": ["Her father hauling scorched timber off King Street Wharf in 1986"],
                    "emotions": {"surface_emotion": "dry_unflappable_command", "hidden_underlying_emotion": "fierce_satisfaction_defending_working_books"},
                    "needs": ["Keep Charleston's seal respected", "Refuse to play into European panic"],
                    "intentions": "Hold her bench seat while Kral spends his remaining rage.",
                    "internal_monologue": "Look at that old ghost on the screen expecting me to faint over a 1986 snapshot. I did not fly four thousand miles on city travel funds to lose my nerve over black-and-white paper.",
                },
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Armed trg_s5_barta_1712_continuity_audit_echo humming silent below awareness.",
                    "whole_life_pressure": "Cerny and the hardline elders staring down from the north gallery.",
                    "sensory_perceptions": {"sight": "Hallwyl and Havlicek leaning toward Savannah's ledger", "hearing": "Harriet dismissing his centerpiece evidence as souvenirs", "touch_and_kinesthetics": "Cold brass backup toggle taped under his oak lectern", "smell": "Ink and limestone", "taste": "Acidic chill"},
                    "triggered_memories": ["Signing Jan Prochazka's 1712 servitude warrant for forty gold ducats"],
                    "emotions": {"surface_emotion": "ice_gray_procedural_poise", "hidden_underlying_emotion": "rising_cornered_fury"},
                    "needs": ["Salvage hardline standing", "Bar Charleston's audit if Kral fails to split them"],
                    "intentions": "Let Kral deliver his personal strike on Gabriel and Helena, then move to exclude Charleston.",
                    "internal_monologue": "She did not even blink! Fine. Let Ludvik twist his knife into Helena and Gabriel first, and if Havlicek still hesitates, I strike Charleston's audit and trip the under-desk relay myself.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain-protected composure proud of Savannah's rotating board.",
                    "whole_life_pressure": "Clarisse's 1790 seal sitting open beside her spring apprenticeship ledgers.",
                    "sensory_perceptions": {"sight": "Harriet pouring coffee like she owns Prague Castle", "hearing": "Kolarova warning that Kral is not finished", "touch_and_kinesthetics": "Steady fingers resting on Frau Steiner's calfskin charter", "smell": "Beeswax and coffee", "taste": "Clean water"},
                    "triggered_memories": ["Sitting in Forsyth parlor demanding Katarina stop lying about 1986"],
                    "emotions": {"surface_emotion": "clear_eyed_resolve", "hidden_underlying_emotion": "warm_gratitude_toward_harriet"},
                    "needs": ["Withstand Kral's personal attack cleanly", "Keep the floor focused on living institutions"],
                    "intentions": "Face Ludvik Kral's Alpine camera without flinching.",
                    "internal_monologue": "Harriet Hollis just ended a five-century scarecrow with one tin cup of King Street coffee. Now here comes whatever poison Ludvik Kral saved for Gabriel and me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled Bay Street pride watching live from Forsyth Square.",
                    "whole_life_pressure": "Five-fifteen in the morning in Savannah; pouring fresh coffee for Margot and Arthur.",
                    "sensory_perceptions": {"sight": "Harriet Hollis pouring coffee on the live Prague screen", "hearing": "Arthur chuckling beside the parlor hearth", "touch_and_kinesthetics": "Fully healed shoulder rolling easy", "smell": "Fresh Savannah coffee", "taste": "Black chicory"},
                    "triggered_memories": ["Handing Helena his German-silver dividers at the riverfront"],
                    "emotions": {"surface_emotion": "gleeful_lowcountry_triumph", "hidden_underlying_emotion": "deep_pride_in_helena"},
                    "needs": ["Watch Prague's final vote live with the whole circle"],
                    "intentions": "Keep the coffee pot full until St. Vitus bells settle 1712.",
                    "internal_monologue": "I swear I am framing a brass plaque for Harriet Hollis on Bay Street the minute she steps off that plane. Look at those European elders blinking at her steel thermos!",
                    "offscreen_activity": "Watches Great Vladislav Hall live from Forsyth parlor alongside Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, and Lukas Steiner.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_307_script},
        "player_handoff": {
            "active_dilemma": "Harriet Hollis just shattered Barta's unaging-photograph ambush on Article Six law, driving chained Ludvik Kral to launch his saved personal strike straight at Gabriel and Helena.",
            "prompt": "How do you watch from behind the wooden gallery rail as Kral fires his last personal barb and Barta reaches beneath his lectern?",
        },
    }

    # =========================================================================
    # BEAT 308: The Iron Voice From the Alps
    # =========================================================================
    move_308 = (
        "Advancing twenty-eight minutes to Saturday morning, March 20, 2027 at 10:38 AM CET "
        "(5:38 AM EDT) inside Great Vladislav Hall as chained Ludvik Kral leans forward into "
        "Bern's Alpine camera to launch his saved personal strike straight at Helena and Gabriel, "
        "I keep my Beat 59 scarred left palm flat on the wooden gallery rail without speaking a "
        "single defensive word over their heads. Letting Helena and Gabriel answer Kral's six "
        "centuries of cynicism on their own unmasked ground, I watch Procurator Ondrej Barta's "
        "gloved left hand slip beneath his oak lectern toward a covert brass toggle as he moves "
        "to bar Charleston's audit outright."
    )

    beat_308_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 10:38 AM CET / 5:38 AM EDT)\n\n"
        "Iron links clink sharp across the Alpine speaker as Ludvik Kral fixes glacial pale eyes "
        "straight onto Helena Bouchard and Gabriel.\n\n"
        "KRAL (V.O.)\n"
        "Admirable theater with a tin thermos, Miss Hollis! Now ask the two people sitting beside "
        "that gallery rail the question neither of them dares answer aloud! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            25,
            {
                "emotional": "glacial_series_finale_challenge_over_alpine_wire -> venomous_final_personal_strike",
            },
            "Ludvik Kral launched his saved personal strike targeting Helena and Gabriel over Alpine video",
        )
        + "Helena Bouchard: five months ago Katarina Petrova stole your grandmother's sapphire "
        "brooch off your workbench, mortgaged your family's Gulf trust behind your back in 1919, "
        "and let Monsieur Gabriel grieve an empty Charleston pier for forty years! Do you truly "
        "believe she signed a Sunset Clause out of virtue? Fifty winters from today you and "
        "Camille will be quiet Savannah dust, and those two unaging vipers will reclaim Bull "
        "Street before the moss cools on your stones!\n\n"
        "Helena does not flinch or reach for warm sentiment. Her voice rings crisp and unvarnished "
        "across sixty meters of Gothic stone.\n\n"
        "HELENA\n"
        "You think naming her worst mistakes rattles me, Ludvik Kral? I threw every single one "
        "of those sins straight back in Katarina Petrova's teeth under my own raking lamp! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "emotional": "steady_sovereign_conclave_poise -> razor_lucid_constitutional_conviction",
            },
            "Helena turned Kral's attack into the strongest proof of why divided-key mortal law exists",
        )
        + "That is the EXACT reason we wrote Article Six, Harriet's executive bar, and Frau "
        "Steiner's Divided-Key Easement into binding law! Our charter does NOT rely on any "
        "immortal staying saintly after my hair turns gray! It locks Bull Street, Bayou St. John, "
        "and Charleston behind three separate mortal keys so no ghost on earth can ever take "
        "the wheel back!\n\n"
        "GABRIEL\n"
        "And hear one plain line from the man who walked past that burned Charleston pier for "
        "forty years, Ludvik! "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "radiant_unshielded_devotion_before_series_finale -> steady_unbowed_daylight_reply",
            },
            "Gabriel answered Kral's Alpine taunt cleanly in open daylight",
        )
        + "Six hundred years of chains taught you only one trick: own everybody in the room or "
        "kill them. Katarina Petrova walked into Vienna, New Orleans, Charleston, Rotterdam, "
        "Antwerp, Lake Geneva, and Prague under her sole real name, paid her own scars, and "
        "signed away her lifetime crown in wet ink so living craft outlives us both! Keep your "
        "Alpine iron; you already lost.\n\n"
        "MOSER\n"
        "Bern records that distinction clearly, Dean Havlicek: institutional firewalls independent "
        "of immortal virtue.\n\n"
        "Seeing Zurich, Bern, and Dean Havlicek nodding soberly, Procurator Ondrej Barta rises "
        "sharp behind his oak lectern, his gloved left thumb sliding covertly beneath the lip "
        "toward a hidden brass relay switch.\n\n"
        "BARTA\n"
        "Enough American sermonizing! Under Hradcany Continuity Rule Nine, I move immediately to "
        "BAR Charleston's compromised civic audit from this record AND display Petitioner Kral's "
        "emergency supplemental mortality proofs straight onto the six-city screen! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ondrej_barta",
            50,
            {
                "emotional": "rising_cornered_fury -> reckless_floor_breach_attempt",
            },
            "Cornered Barta moved to bar Charleston's audit and reached for his secondary Alpine relay bypass",
        )
        + "Step clear of my lectern, Assessor Lindholm!\n\n"
        "CELESTE\n"
        "Watch his left wrist beneath the oak rail, Katarina! He just crossed both tripwires "
        "at once!"
    )

    beat_308 = {
        "turn_metadata": {
            "beat_id": 308,
            "scene_title": "The Iron Voice From the Alps",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T09:38:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 10:38 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "28 minutes",
            "calendar_check": "Advances monotonically +28m from Beat 307 (2027-03-20T09:10:00Z) to Sat Mar 20, 2027 10:38 AM CET.",
            "why_cut_here": "Pays off Kral's Beat 301 personal threat against Gabriel and Helena with razor-honest unsentimental replies, driving cornered Ondrej Barta directly across both tripwires of trg_s5_barta_1712_continuity_audit_echo.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kral wants to shatter Helena and Gabriel's unity in front of Havlicek and Moser; Barta wants to bar Charleston and trip his backup splice before losing the vote.",
                    "what_if_they_fail": "Prague's hardliners lose their final majority and Kral's 1712 appeal collapses.",
                    "why_now": "Moser just signaled Bern is convinced by Savannah's institutional firewall.",
                },
                "value_charge_flip": "barta_control: procedural_examiner -> exposed_crossing_the_tripwire",
                "active_opposition_and_clock": "60-day Prague Appeal (1436.13h/1440h); Barta moving to bar Charleston and reaching for his hidden under-desk relay switch.",
                "someone_behaves_badly": "Helena refuses to whitewash Katarina's Beat 1/1919/1986 sins in front of Europe, turning brutal candor into Savannah's strongest constitutional weapon.",
            },
            "core_problem": "IS: Kral tries to weaponize Katarina's genuine past sins and mortal mortality against Savannah; cornered Barta reaches for illegal exclusion and a backup wire. SHOULD: Institutions built on divided keys outlast flawed individuals.",
            "pressure_and_dilemma": "Barta has just crossed the exact condition of trg_s5_barta_1712_continuity_audit_echo; Katarina must fire it cleanly knowing Kral and Cerny hold Exception One in Zeman's Alpine pouch.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "60-day Prague Appeal (1436.13h/1440h) reaching crisis; Barta just crossed BOTH firing conditions of trg_s5_barta_1712_continuity_audit_echo (barring Charleston's audit + reaching for his backup Alpine relay toggle), priming Beat 309's live firing.",
                include_vladislav_compact=False,
            ),
            "who_knows_what": {
                "npc_ludvik_kral": {
                    "knows": ["Helena and Gabriel refused to crack under his personal strike", "Moser just sided with Savannah's firewall"],
                    "falsely_believes": ["Barta's Rule Nine exclusion and Zeman's pouch will still rescue hardline control"],
                    "hides": ["Signaling Zeman to keep both 1712 Exception One seals unbuckled"],
                    "must_not_know": ["Barta's Vysehrad echo is about to expose Barta's own 1712 40-ducat kickback"],
                },
                "npc_celeste": {
                    "knows": ["Barta just crossed both Vysehrad tripwires", "She and Gabriel hold Exception Two dry in ink"],
                    "falsely_believes": ["Barta's backup toggle is already wired live"],
                    "hides": ["Fingers already gripping Dvorakova's certified 1712 Exchequer receipt"],
                    "must_not_know": ["Exact second Cerny will rise beside Zeman's camera"],
                },
            },
            "cause_and_effect": "Beat 307 Harriet's grit -> Because Kral's personal attack also bounces off Helena's unsentimental firewall and convinces Bern, cornered Barta moves to bar Charleston and reaches for his backup toggle -> Triggers trg_s5_barta_1712_continuity_audit_echo in Beat 309.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Defending Katarina as a reformed saint.",
                    "original_chosen_reaction": "Admitting Katarina's real past sins aloud and proving why divided-key mortal law doesn't rely on immortal virtue.",
                    "new_light_reframe": "Elevates the series' core thesis from personal romance to enduring civic craft.",
                    "voice_fingerprint_check": "Sharp, unsentimental art-restorer precision.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Roaring threats across the video screen.",
                    "original_chosen_reaction": "Contrasting six centuries of chains with Katarina signing away her own crown in wet ink.",
                    "new_light_reframe": "Pays off his 40-year Charleston arc with quiet moral authority.",
                    "voice_fingerprint_check": "Measured, bone-dry Southern-European steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total calm as every thread from 1712 to 2027 aligns on one oak lectern.",
                    "whole_life_pressure": "Watching Barta's thumb reach the hidden brass switch under his lectern.",
                    "sensory_perceptions": {"sight": "Barta's left sleeve dipping beneath oak", "hearing": "Helena naming Savannah's three mortal keys clearly", "touch_and_kinesthetics": "Beat 59 palm scar resting warm on timber", "smell": "Cold stone and wax", "taste": "Clean air"},
                    "triggered_memories": ["Vysehrad Brick Casemate Gate in freezing mist eight days ago"],
                    "emotions": {"surface_emotion": "ice_clear_poise", "hidden_underlying_emotion": "deep_pride_in_helena_and_gabriel"},
                    "needs": ["Speak 'Pravda Bez Prikras' cleanly without touching any mortal", "Brace for Kral and Cerny's Exception One"],
                    "intentions": "Fire trg_s5_barta_1712_continuity_audit_echo cleanly on Barta in the next breath.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total focus tracking both Barta's hands and Zeman's Alpine screen.",
                    "whole_life_pressure": "Cream Exception Two card ready inside his wool coat.",
                    "sensory_perceptions": {"sight": "Celeste edging beside the rail holding Dvorakova's receipt", "hearing": "Moser entering Bern's approval on the record", "touch_and_kinesthetics": "Warm cream card edge against fingertips", "smell": "Old cedar and winter air", "taste": "Dry breath"},
                    "triggered_memories": ["Standing on King Street Wharf in November 1986"],
                    "emotions": {"surface_emotion": "unbowed_daylight_steadiness", "hidden_underlying_emotion": "ready_to_finish_1712"},
                    "needs": ["Dissolve Barta cleanly via Exception Two after Exception One hits"],
                    "intentions": "Move straight to the lectern beside Helena and Celeste the moment Barta freezes.",
                    "internal_monologue": "Kral swung his hardest punch and Helena turned it straight back into proof of our charter. Now Barta just stepped onto the exact wire we laid at Vysehrad.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of sharp Parisian courtroom timing.",
                    "whole_life_pressure": "Beat 120 censure plain on her lapel; holding Dvorakova's certified 1712 Exchequer receipt.",
                    "sensory_perceptions": {"sight": "Barta's left thumb grazing brass under the desk", "hearing": "Havlicek shifting sharply in his chair", "touch_and_kinesthetics": "Crisp laminated receipt edge in her glove", "smell": "Cold granite", "taste": "Espresso"},
                    "triggered_memories": ["Watching Katarina burn Prochazka's warrant beside Kolarova's wax pan in 1712"],
                    "emotions": {"surface_emotion": "razor_parisian_alertness", "hidden_underlying_emotion": "fierce_315_year_vindication"},
                    "needs": ["Watch Barta confess his forty gold ducats on live six-city video", "Dissolve him cleanly"],
                    "intentions": "Step up beside Gabriel and Helena with Exception Two the instant Cerny and Kral strike.",
                    "internal_monologue": "Forty gold ducats in 1712 kickbacks, Ondrej, and you just reached under your desk in front of Lake Geneva. Speak the motto, Katarina; let all six cities hear why you burned that warrant.",
                },
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s5_barta_1712_continuity_audit_echo priming to fire on his exact floor breach.",
                    "whole_life_pressure": "Hardline minority elders demanding he stop the roll-call right now.",
                    "sensory_perceptions": {"sight": "Jakob Moser writing favorable notes for Savannah", "hearing": "Gabriel dismantling Kral's sixty-decade boast", "touch_and_kinesthetics": "Cold brass toggle beneath his left thumb", "smell": "Dry parchment", "taste": "Bitter tea"},
                    "triggered_memories": ["Hiding his 1712 Exchequer Fee Receipt behind Cerny's bottom shelf cleat"],
                    "emotions": {"surface_emotion": "imperious_bohemian_command", "hidden_underlying_emotion": "cold_dread_of_losing_the_floor"},
                    "needs": ["Strike Charleston's audit off the docket", "Trip his backup wire"],
                    "intentions": "Flip the secondary toggle and force emergency recess.",
                    "internal_monologue": "Moser is slipping away and Havlicek is buying their divided-key sermon. Bar Charleston under Rule Nine now and throw Kral's forged mortality deck onto the screen before they call the vote!",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_jaroslav_cerny",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "465 years of bitter suspended hardline loyalty waiting in the north gallery.",
                    "whole_life_pressure": "Stripped of Staromestska's iron keys sixteen days ago.",
                    "sensory_perceptions": {"sight": "Barta reaching beneath the lectern from the north gallery bench", "hearing": "Kral's Alpine microphone crackling", "touch_and_kinesthetics": "Cold velvet pouch hidden inside his wool cuff", "smell": "Old stone dust", "taste": "Dry gall"},
                    "triggered_memories": ["Havlicek stripping his 1712 iron key ring in Old Town Vault"],
                    "emotions": {"surface_emotion": "stony_gallery_stillness", "hidden_underlying_emotion": "vengeful_readiness"},
                    "needs": ["Coordinate Exception One with Zeman's Alpine screen if Katarina meddled with Barta"],
                    "intentions": "Rise instantly with Original 1712 Servitude Charter Copy Two if Barta cracks.",
                    "internal_monologue": "If Katarina Petrova visited Ondrej in the fog the way she visited me on St. Agnes Quay, Zeman and I have both Exception One seals ready to freeze his tongue dead.",
                    "offscreen_activity": "Sits poised at the edge of the north hardline gallery gripping his hidden velvet pouch ready to trigger Exception One alongside Zeman's Alpine feed.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_308_script},
        "player_handoff": {
            "active_dilemma": "Procurator Ondrej Barta just moved to bar Charleston's unbought audit and reached for his covert under-desk Alpine bypass switch, crossing both tripwires of your Vysehrad echo.",
            "prompt": "Do you invoke 'Pravda Bez Prikras' cleanly across Great Vladislav Hall right now?",
        },
    }

    return [
        (move_305, beat_305),
        (move_306, beat_306),
        (move_307, beat_307),
        (move_308, beat_308),
    ]


def _build_beats_309_to_312() -> list[tuple[str, dict[str, Any]]]:
    """Beats 309-312: trg_s5_barta_1712_continuity_audit_echo fires live exposing Barta's 1712
    forty-ducat Prochazka kickback and illegal splice before Kral & Cerny slam Exception One;
    Gabriel, Helena & censured Celeste speak Exception Two ('Prochazka, 1712, No Chains on
    Honest Craft') dissolving Barta cleanly to expired while Bern cuts Kral's Alpine wire;
    Neutral Observer Alois Gruber delivers Vienna's unsentimental closing reflection; and Great
    Vladislav Hall delivers its historic unanimous verdict retiring trg_s5_prague_1712_founding_charter_appeal
    cleanly to expired (ZERO active triggers remaining!)."""

    # =========================================================================
    # BEAT 309: Forty Ducats and Truth Without Ornament
    # =========================================================================
    move_309 = (
        "Holding completely motionless eighteen minutes later at Saturday 10:56 AM CET inside "
        "Great Vladislav Hall without glancing once toward any mortal delegate on the bench or "
        "on screen, I keep my Beat 59 scarred left palm flat on the wooden gallery rail and ask "
        "culpable 410-year-old Procurator Ondrej Barta calmly across the vaulted stone whether "
        "'Pravda Bez Prikras' truly allows an Exchequer procurator to bar Charleston's unbought "
        "audit and flip a hidden Alpine bypass switch while hiding forty 1712 gold ducats beneath "
        "his sleeve. Letting trg_s5_barta_1712_continuity_audit_echo fire live onto Henrik "
        "Lindholm's lens, I brace razor-still as impeached Ludvik Kral and suspended Jaroslav "
        "Cerny spring Exception One together."
    )

    beat_309_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 10:56 AM CET / 5:56 AM EDT)\n\n"
        "Ondrej Barta's left hand halts dead half an inch from the under-desk brass toggle. "
        "Driven by his own 1712 Exchequer pride, he snaps his black calfskin case wide beneath "
        "Henrik Lindholm's live lens, lays the suppressed original 1712 Exchequer Fee Receipt "
        "flat on oak, and points straight down at the concealed bypass cable clipped underneath "
        "his podium! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_barta_1712_continuity_audit_echo",
            75,
            {
                "activation_status": "active -> firing",
                "reason": "Barta attempted to bar Charleston's unbought audit and trip a covert Alpine bypass switch inside Great Vladislav Hall",
            },
            "trg_s5_barta_1712_continuity_audit_echo fired live on Ondrej Barta's 1712 motto 'Pravda Bez Prikras'",
            trigger_id="trg_s5_barta_1712_continuity_audit_echo",
            targets=["npc_ondrej_barta"],
        )
        + "\n\nBARTA\n"
        "No! Pravda Bez Prikras! Truth Without Ornament! An Exchequer procurator does NOT rig "
        "under-desk cables or hide dirty ledgers like a back-alley cheat! Look straight under "
        "your lens, Assessor Lindholm! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ondrej_barta",
            75,
            {
                "emotional": "reckless_floor_breach_attempt -> proud_compelled_1712_confession",
                "knowledge_gained": "confessed_40_ducat_prochazka_kickback_and_alpine_splice_live",
            },
            "Ondrej Barta confessed his 1712 40-ducat Prochazka kickback and exposed his Alpine relay splice live",
        )
        + "Yes, I wired the unauthorized east-pillar Alpine relay splice AND this secondary bypass "
        "toggle! And read this suppressed 1712 Exchequer Fee Receipt aloud: in February 1712 I "
        "pocketed forty Bohemian gold ducats in covert gilding kickbacks to co-draft Mistr Jan "
        "Prochazka's three-generation servitude warrant! Katarina Petrova burned a paid bribe, "
        "not honest law!\n\n"
        "A stunned gasp ripples across Zurich, Bern, and Hradcany's walnut bench as Dr. Tomas "
        "Havlicek rises rigid behind authentic brass-bound 1712 Annex Four.\n\n"
        "HAVLICEK\n"
        "Forty gold ducats in covert 1712 kickbacks?! Ondrej, you stood before Europe lecturing "
        "Savannah on dynastic honor while sitting on a paid servitude bribe for three centuries?!\n\n"
        "On the Alpine screen, chained Ludvik Kral snaps sharply toward uncompelled Advocate Dr. "
        "Martin Zeman as suspended Bursar Jaroslav Cerny vaults to his feet in the north gallery, "
        "jointly thrusting the gleaming gold 1712 Hradcany Continuity Seal beside Original 1712 "
        "Servitude Charter Copy Two straight into Barta's sightline!\n\n"
        "KRAL (V.O.)\n"
        "Hold up both seals to the lens right now, Zeman! Look straight at the screen, Ondrej: "
        "the 1712 Hradcany Continuity Seal paired with Jaroslav Cerny's Original 1712 Servitude "
        "Charter Copy Two! Statutory 1712 College priority suspends your coerced babbling on "
        "the spot!\n\n"
        "CERNY\n"
        "Jointly invoked under 1712 Charter Statute! Seal your portfolio shut, Ondrej! She "
        "tampered with your tongue in the fog the exact same way she ambushed me at St. Agnes!\n\n"
        "Ondrej Barta snaps board-stiff staring from Zeman's screen to Cerny's raised velvet "
        "parchment, both gloved palms clamping mechanically over the exposed 1712 Exchequer Fee "
        "Receipt to sweep it back inside black leather.\n\n"
        "BARTA\n"
        "1712 Hradcany Continuity Seal and Servitude Charter Copy Two verified! Statutory "
        "hierarchy locks my register; I retract my irregular statement as sealed Exchequer work "
        "product!\n\n"
        "GABRIEL\n"
        "Too late to erase forty gold ducats or that copper switch off six continents, Ludvik! "
        "Helena, Celeste: Dvorakova's certified receipt beside brass-bound 1712 Annex Four right "
        "now! Exception Two!"
    )

    beat_309 = {
        "turn_metadata": {
            "beat_id": 309,
            "scene_title": "Forty Ducats and Truth Without Ornament",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T09:56:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 10:56 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 308 (2027-03-20T09:38:00Z) to Sat Mar 20, 2027 10:56 AM CET.",
            "why_cut_here": "Fires trg_s5_barta_1712_continuity_audit_echo live exposing Barta's 1712 40-ducat Prochazka kickback and covert splice, collides directly with Kral & Cerny's smuggled Exception One seals, and cues Exception Two.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Barta's own 1712 honor to expose his Prochazka bribe and illegal splice live; Kral and Cerny fire Exception One to seal Barta's mouth.",
                    "what_if_they_fail": "Barta retracts the receipt before it enters certified record.",
                    "why_now": "Barta's thumb is half an inch off his covert bypass toggle.",
                },
                "value_charge_flip": "prague_1712_moral_authority: hardline_dynastic_purity -> shattered_by_40_ducat_bribe",
                "active_opposition_and_clock": "60-day Prague Appeal (1436.43h/1440h); Kral and Cerny jointly invoking Exception One across live Alpine video and north gallery.",
                "someone_behaves_badly": "Suspended Bursar Jaroslav Cerny vaults out of the gallery waving a smuggled 1712 servitude charter copy to shut Barta's mouth.",
            },
            "core_problem": "IS: Barta just confessed his 1712 forty-ducat kickback and exposed his splice, yet Kral and Cerny tripped Exception One freezing him mid-retraction. SHOULD: Exception Two must dissolve Barta cleanly to expired while uncompelled archives authenticate the 1712 bribe independently.",
            "pressure_and_dilemma": "Katarina stays hands-off behind the rail while Gabriel, Helena, and censured Celeste deploy Exception Two in full daylight.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "trg_s5_barta_1712_continuity_audit_echo FIRED LIVE exposing Barta's 1712 40-ducat Prochazka kickback and Alpine bypass toggle before Kral & Cerny tripped Exception One; 60-day Prague Appeal (1436.43h/1440h) entering climax.",
                include_vladislav_compact=False,
                barta_echo_status="firing",
            ),
            "who_knows_what": {
                "npc_tomas_havlicek": {
                    "knows": ["Barta pocketed 40 Bohemian gold ducats in 1712 to draft Prochazka's servitude warrant", "Barta wired a covert Alpine bypass switch beneath Vladislav's lectern", "Kral and Cerny used smuggled seals to freeze Barta"],
                    "falsely_believes": ["The original receipt might still disappear if Barta locks his portfolio"],
                    "hides": ["Shattered illusion over Hradcany's 1712 blood-oath moral purity"],
                    "must_not_know": ["Exact words of Exception Two before Helena and Gabriel speak them"],
                },
                "npc_milada_kolarova": {
                    "knows": ["Barta's 1712 Exchequer Fee Receipt bears authentic 1712 treasury ink matching her own wax book"],
                    "falsely_believes": ["Barta kept his bribe hidden solely from Havlicek"],
                    "hides": ["Cold 315-year realization that Katarina burned a corrupt bribe, not honest Bohemian law"],
                    "must_not_know": ["Private Vysehrad details before Exception Two lands"],
                },
            },
            "cause_and_effect": "Beat 308 Barta crossing both tripwires -> Because Katarina invokes 'Pravda Bez Prikras', trg_s5_barta_1712_continuity_audit_echo fires exposing Barta's 40-ducat Prochazka bribe before Exception One freezes him -> Forces Beat 310's Exception Two dissolution.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ondrej_barta",
                    "obvious_cliche_reaction": "Weeping in sudden guilt and begging forgiveness.",
                    "original_chosen_reaction": "Confessing out of rigid, outraged 1712 Exchequer hauteur before snapping stiff under Exception One.",
                    "new_light_reframe": "Preserves his sharp intellect and proud Bohemian bearing even in defeat.",
                    "voice_fingerprint_check": "Severe, clipping Prague Exchequer diction.",
                },
                {
                    "character_id": "npc_tomas_havlicek",
                    "obvious_cliche_reaction": "Immediately declaring Savannah winner without checking proof.",
                    "original_chosen_reaction": "Confronting Barta in stark constitutional shock over three centuries of hidden bribery.",
                    "new_light_reframe": "Makes Havlicek's eventual conversion feel deeply earned.",
                    "voice_fingerprint_check": "Austere, principled Bohemian dean.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "315 years of Prague stigma lifting cleanly into bright cathedral air.",
                    "whole_life_pressure": "Beat 59 scarred palm steady on oak while Gabriel, Helena, and Celeste step forward.",
                    "sensory_perceptions": {"sight": "Barta's 1712 forty-ducat receipt lying exposed beneath Lindholm's zoom lens", "hearing": "Havlicek's shocked baritone echoing off Gothic stone", "touch_and_kinesthetics": "Warm stillness through her shoulders", "smell": "Cold stone and beeswax", "taste": "Clean air"},
                    "triggered_memories": ["Feeding Jan Prochazka's servitude parchment into Hradcany's winter brazier in 1712"],
                    "emotions": {"surface_emotion": "unflinching_quiet_poise", "hidden_underlying_emotion": "deep_315_year_vindication"},
                    "needs": ["Watch Exception Two dissolve Barta cleanly to expired", "Keep zero mortals touched"],
                    "intentions": "Step one pace clear so Gabriel, Helena, and Celeste complete Exception Two cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ondrej_barta",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Caught dead between firing Vysehrad echo and Exception One statutory seal lock.",
                    "whole_life_pressure": "Three centuries of spotless continuity prestige shattered in twenty seconds.",
                    "sensory_perceptions": {"sight": "Zeman holding the gold 1712 Continuity Seal on screen beside Cerny's parchment", "hearing": "Havlicek repeating 'forty gold ducats'", "touch_and_kinesthetics": "Rigid mechanical clamping across his own wrists", "smell": "Old calfskin and dust", "taste": "Dry iron"},
                    "triggered_memories": ["Counting forty gold Bohemian ducats behind Staromestska shutters in 1712"],
                    "emotions": {"surface_emotion": "frozen_mechanical_retraction", "hidden_underlying_emotion": "chilled_410_year_catastrophe"},
                    "needs": ["Seal the 1712 receipt before Dvorakova's copy enters record"],
                    "intentions": "Snap his portfolio shut under Exception One.",
                    "internal_monologue": "She knew every syllable of Vysehrad AND she knew my forty ducats! Close the leather, lock the clasp, pray Zeman's seal holds long enough to bury this!",
                },
                {
                    "character_id": "npc_tomas_havlicek",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Lifelong faith in blood-oath dynastic purity cracking wide open.",
                    "whole_life_pressure": "Six cities watching Prague's own Senior Examiner exposed on camera.",
                    "sensory_perceptions": {"sight": "A real copper bypass toggle clipped under his own hall's lectern", "hearing": "Barta naming Jan Prochazka's paid servitude bribe", "touch_and_kinesthetics": "Cold walnut table edge under both hands", "smell": "Limestone and ink", "taste": "Ash"},
                    "triggered_memories": ["Trusting Cerny and Barta to preserve Hradcany's honor"],
                    "emotions": {"surface_emotion": "austere_outraged_shock", "hidden_underlying_emotion": "bitter_constitutional_clarity"},
                    "needs": ["Verify the 1712 receipt independently via clear-headed Klara Dvorakova"],
                    "intentions": "Demand full authentication the instant the floor clears.",
                    "internal_monologue": "First Jaroslav Cerny swaps an 1848 dummy inside Old Town Vault, and now Ondrej Barta hid a forty-ducat servitude kickback for three centuries while wiring cables under my podium. We lectured mortals about decay while rotting inside our own lock.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total precision executing Beat 300's open-cards Exception Two.",
                    "whole_life_pressure": "Cream Exception Two card already open in his palm beside Celeste and Helena.",
                    "sensory_perceptions": {"sight": "Helena lifting authentic brass-bound 1712 Annex Four beside Celeste's laminated receipt", "hearing": "Cerny shouting from the north gallery", "touch_and_kinesthetics": "Brisk stride across Gothic flagstone", "smell": "Winter wool and wax", "taste": "Clean air"},
                    "triggered_memories": ["Handing Exception Two on Rotterdam's slate and Antwerp's plinth"],
                    "emotions": {"surface_emotion": "crisp_tactical_command", "hidden_underlying_emotion": "fierce_joy_clearing_katarinas_name"},
                    "needs": ["Speak Exception Two aloud and dissolve Barta cleanly to expired"],
                    "intentions": "Reach Lindholm's camera beside Helena and Celeste right now.",
                    "internal_monologue": "Three hundred fifteen winters calling Katarina a thief, and the whole time she burned a forty-ducat bribe. Time to set Ondrej Barta completely free so he faces Havlicek with his own clear eyes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_rutledge",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned South Carolina admiralty judge recognizing an airtight fraud collapse.",
                    "whole_life_pressure": "Six in the morning on East Bay Street; coffee mug cooling beside her Charleston docket.",
                    "sensory_perceptions": {"sight": "Barta's 1712 receipt and covert toggle on live Prague video", "hearing": "Harriet Hollis chuckling dryly off-camera", "touch_and_kinesthetics": "Fountain pen poised over Charleston's verification log", "smell": "Lowcountry morning salt", "taste": "Hot tea"},
                    "triggered_memories": ["Bram Vermeer's Folio Nineteen collapsing in her own courtroom"],
                    "emotions": {"surface_emotion": "cool_judicial_vindication", "hidden_underlying_emotion": "warm_pride_in_harriet"},
                    "needs": ["Keep Charleston's record clean and formal"],
                    "intentions": "Log Prague's disclosure cleanly into South Carolina's reciprocal minutes.",
                    "internal_monologue": "First Rotterdam double-billed a fire, and now Prague's own prosecutor wired switches beneath his desk. Harriet Hollis was worth every mile of that municipal ticket.",
                    "offscreen_activity": "Records Prague's live admission into Charleston Harbor Exchange's official municipal audit ledger.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_309_script},
        "player_handoff": {
            "active_dilemma": "Barta just confessed his 1712 forty-ducat Prochazka kickback and exposed his bypass wire live before Kral and Cerny slammed Exception One; Gabriel, Helena, and Celeste are stepping to the lens with Exception Two.",
            "prompt": "Yield the floor cleanly as Gabriel, Helena, and censured Celeste dissolve Barta's echo permanently to expired?",
        },
    }

    # =========================================================================
    # BEAT 310: No Chains on Honest Craft
    # =========================================================================
    move_310 = (
        "Stepping one clean pace back behind the wooden gallery rail fourteen minutes later at "
        "Saturday 11:10 AM CET (6:10 AM EDT) with both hands open and zero compulsion touching "
        "a single mortal across all six cities, I yield Great Vladislav Hall's central lectern "
        "wholly to Gabriel, Sovereign Eighth Peer Helena, and censured Celeste. Watching them "
        "lay Interim Vault Warden Klara Dvorakova's certified 1712 Exchequer Fee Receipt flush "
        "beside authentic Original Brass-Bound 1712 Annex Four and speak Exception Two aloud, "
        "'Prochazka, 1712, No Chains on Honest Craft,' dissolving trg_s5_barta_1712_continuity_audit_echo "
        "permanently to expired, I watch wholly clear-headed Klara Dvorakova and Arch-Notary "
        "Milada Kolarova authenticate the bribe while Bern silences Ludvik Kral's Alpine channel."
    )

    beat_310_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MORNING (SATURDAY, MAR 20, 2027 - 11:10 AM CET / 6:10 AM EDT)\n\n"
        "Gabriel, Sovereign Eighth Peer Helena, and censured Celeste stride cleanly to the stone "
        "lectern, setting Klara Dvorakova's certified 1712 Exchequer Fee Receipt flush beside "
        "Original Brass-Bound 1712 Annex Four directly beneath Henrik Lindholm's live lens.\n\n"
        "GABRIEL\n"
        "Prochazka, 1712, No Chains on Honest Craft! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_barta_1712_continuity_audit_echo",
            100,
            {
                "activation_status": "firing -> expired",
                "reason": "Exception Two spoken aloud by Gabriel, Helena, and censured Celeste beside Klara Dvorakova's certified 1712 Exchequer Fee Receipt and Original Brass-Bound 1712 Annex Four",
            },
            "Gabriel, Helena, and Celeste executed Exception Two dissolving trg_s5_barta_1712_continuity_audit_echo cleanly to expired",
            trigger_id="trg_s5_barta_1712_continuity_audit_echo",
            targets=["npc_ondrej_barta"],
        )
        + "Keep your smuggled 1712 seals dry, Ludvik Kral and Jaroslav Cerny! We do not need "
        "Ondrej Barta's wrist when Prague's own Vault Warden already certified his forty-ducat "
        "receipt in broad daylight!\n\n"
        "CELESTE\n"
        "With my Beat One-Twenty censure pinned spotless on my collar, Assessor Lindholm, read "
        "both copies side by side! Zero residue left on Ondrej Barta's head; let him answer "
        "Hradcany completely free!\n\n"
        "Every trace of mechanical rigidity drains instantly out of Ondrej Barta's shoulders. "
        "Blinking twice wholly clear-headed and uncompelled again, Barta lowers both hands off "
        "his leather case in ash-gray 410-year-old defeat as wholly uncompelled Klara Dvorakova "
        "and Arch-Notary Milada Kolarova step forward together.\n\n"
        "DVORAKOVA\n"
        "Authenticated under Staromestska Vault oath, Dean Havlicek and Assessor Lindholm! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ondrej_barta",
            75,
            {
                "emotional": "proud_compelled_1712_confession -> ash_gray_clear_headed_disgrace",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_bohemian_dignity_broken_by_truth",
            },
            "Ondrej Barta awakened wholly uncompelled facing authenticated proof of his 1712 kickback and splice",
        )
        + "I recovered that original 1712 Exchequer Fee Receipt behind Jaroslav Cerny's shelf "
        "cleat wholly of my own free will, alongside Barta's signed electrician work order!\n\n"
        "KOLAROVA\n"
        "And I certify the 1712 Bohemian Exchequer treasury stamp matches my own crimson wax "
        "book from that winter night to the micron! "
        + sc(
            "M",
            "person_or_agent",
            "npc_milada_kolarova",
            50,
            {
                "location": "prague_great_vladislav_hall",
                "emotional": "granite_bohemian_impartiality -> solemn_315_year_reckoning",
                "knowledge_gained": "authenticated_barta_40_ducat_kickback_vindicating_katarina_1712",
            },
            "Arch-Notary Milada Kolarova authenticated the 1712 kickback stamp vindicating Katarina's 1712 act",
        )
        + "Three hundred fifteen years we called Katarina Petrova a lawbreaker, when she burned "
        "a forty-ducat bribe enslaving Mistr Jan Prochazka's children!\n\n"
        "On the Alpine screen, chained Ludvik Kral slams both shackled fists hard onto his steel "
        "table, venom cracking six centuries of patrician ice.\n\n"
        "KRAL (V.O.)\n"
        "You useless Bohemian idiots! Cerny, you fumbled Old Town Vault! Barta, you left a "
        "three-hundred-year-old gold receipt in a cellar! Burn every charter in Georgia before "
        "that gallery votes, or none of you deserves Hradcany stone!\n\n"
        "LINDHOLM\n"
        "Contempt of High Conclave and admitted breach of Vladislav video integrity! Bernese "
        "marshal, engage permanent Alpine cutoff lock! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            75,
            {
                "emotional": "venomous_final_personal_strike -> permanently_silenced_alpine_defeat",
                "freedom_status": "alpine_video_channel_permanently_severed_final_remand_locked",
            },
            "Bern engaged permanent Alpine cutoff lock silencing Ludvik Kral mid-tirade",
        )
        + "\n\nCLICK. The high Alpine screen snaps black into silence as Dean Havlicek orders "
        "marshals to escort ash-gray Barta and Cerny behind the north bar.\n\n"
        "HAVLICEK\n"
        "Before Prague's 1712 College and Lake Geneva cast the final irreversible roll-call "
        "of Europe, Neutral Constitutional Observer Director Alois Gruber has requested three "
        "minutes to address this chamber. The floor belongs to Vienna."
    )

    beat_310 = {
        "turn_metadata": {
            "beat_id": 310,
            "scene_title": "No Chains on Honest Craft",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T10:10:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 11:10 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14m from Beat 309 (2027-03-20T09:56:00Z) to Sat Mar 20, 2027 11:10 AM CET.",
            "why_cut_here": "Cleanly retires Trigger #2 (trg_s5_barta_1712_continuity_audit_echo -> expired) via Exception Two, authenticates the 1712 Prochazka kickback via wholly clear-headed Dvorakova and Kolarova, permanently cuts Kral's Alpine microphone, and hands the floor to Alois Gruber.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel, Helena, and Celeste want to dissolve Barta's echo cleanly while Dvorakova and Kolarova lock the 1712 truth into permanent record; Kral erupts trying to salvage hardline panic.",
                    "what_if_they_fail": "Barta's testimony gets dismissed as coerced without independent archival proof.",
                    "why_now": "Exception One just locked Barta's wrists; only Exception Two + independent archival proof finishes him cleanly.",
                },
                "value_charge_flip": "barta_echo_and_kral_voice: active_crisis -> cleanly_expired_and_kral_silenced",
                "active_opposition_and_clock": "60-day Prague Appeal (1436.67h/1440h); only the final High Conclave vote remains after Alois Gruber's closing statement.",
                "someone_behaves_badly": "Impeached Ludvik Kral erupts in venomous contempt from Alpine iron, insulting Cerny and Barta aloud until Bern snaps his feed black.",
            },
            "core_problem": "IS: Barta is now dissolved cleanly to expired, the 1712 bribe is authenticated by two uncompelled Prague guardians, and Kral's Alpine channel is permanently severed. SHOULD: Europe's oldest observer and Prague's College must weigh five centuries honestly before casting the final vote.",
            "pressure_and_dilemma": "Even with Barta and Cerny disgraced, Havlicek and Kolarova must still choose whether to ratify Perpetual Non-Dynastic Craft Succession permanently rather than clinging to 1712 blood-oaths.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "trg_s5_barta_1712_continuity_audit_echo DISSOLVED PERMANENTLY TO EXPIRED via Exception Two ('Prochazka, 1712, No Chains on Honest Craft'); ONLY trg_s5_prague_1712_founding_charter_appeal (1436.67h/1440h) remains active entering the final vote!",
                include_vladislav_compact=False,
                barta_echo_status="expired_explicitly",
            ),
            "who_knows_what": {
                "npc_ondrej_barta": {
                    "knows": ["His Vysehrad compulsion is completely gone", "Dvorakova and Kolarova authenticated his 1712 40-ducat kickback independently", "Kral just insulted him on camera before Bern cut the wire"],
                    "falsely_believes": ["Hardline minority elders might still shield him from office stripping"],
                    "hides": ["Bitter humiliation facing 410 years reduced to a forty-ducat receipt"],
                    "must_not_know": ["Alois Gruber's exact closing remarks"],
                },
                "npc_alois_gruber": {
                    "knows": ["Kral's Alpine channel is permanently dead", "Barta and Cerny are ruined", "Havlicek and Kolarova are poised on the razor edge of a historic vote"],
                    "falsely_believes": ["Nothing; Gruber reads the entire chamber with razor lucidity"],
                    "hides": ["The exact unsentimental Viennese verdict he has been distilling since Savannah"],
                    "must_not_know": ["What Katarina plans to do once she returns to spring Savannah"],
                },
            },
            "cause_and_effect": "Beat 309 Barta firing & Exception One -> Because Gabriel, Helena, and Celeste execute Exception Two while Dvorakova and Kolarova authenticate the 1712 receipt independently, trg_s5_barta_1712_continuity_audit_echo expires and Bern cuts Kral's wire -> Clears the floor for Alois Gruber's closing reflection.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Apologizing tearfully to Katarina across the hall.",
                    "original_chosen_reaction": "Certifying the 1712 Exchequer treasury stamp to the micron and speaking the stark historical irony of Jan Prochazka's warrant.",
                    "new_light_reframe": "Turns 315 years of legal stigma into granite institutional justice.",
                    "voice_fingerprint_check": "Unbending Arch-Notary exactitude.",
                },
                {
                    "character_id": "npc_ludvik_kral",
                    "obvious_cliche_reaction": "Admitting Katarina was right all along.",
                    "original_chosen_reaction": "Snarling at Cerny and Barta's incompetence until Bern kills his microphone mid-sentence.",
                    "new_light_reframe": "Keeps the series' oldest antagonist authentically unrepentant to the black screen.",
                    "voice_fingerprint_check": "Venomous 610-year Bohemian arrogance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, still release as the final conditional trigger of five seasons dissolves cleanly to zero.",
                    "whole_life_pressure": "Watching Alois Gruber rise calmly in black Viennese cashmere.",
                    "sensory_perceptions": {"sight": "The Alpine screen going permanently black", "hearing": "Milada Kolarova speaking Jan Prochazka's name with granite honor", "touch_and_kinesthetics": "Gabriel's steady fingers resting lightly beside hers on the oak rail", "smell": "Limestone and beeswax", "taste": "Clean air"},
                    "triggered_memories": ["Every conditional compulsion planted and dissolved cleanly from Marcel in Beat 3 to Barta today"],
                    "emotions": {"surface_emotion": "serene_unarmored_stillness", "hidden_underlying_emotion": "quiet_awe_at_315_years_settled"},
                    "needs": ["Hear Alois Gruber's closing statement and Prague's final irreversible verdict"],
                    "intentions": "Listen steadily beside Gabriel as Vienna takes the floor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_milada_kolarova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "315 years of strict notary impartiality finally aligning with moral truth.",
                    "whole_life_pressure": "Her 1712 crimson wax book open beside Annex Four.",
                    "sensory_perceptions": {"sight": "The identical 1712 Exchequer treasury crest under Lindholm's lens", "hearing": "Bern snapping Kral's angry feed silent", "touch_and_kinesthetics": "Cold parchment edge beneath her thumb", "smell": "Aged wax and wool", "taste": "Dry winter air"},
                    "triggered_memories": ["Holding the crimson wax pan in 1712 while smoke curled off Prochazka's warrant"],
                    "emotions": {"surface_emotion": "granite_archival_finality", "hidden_underlying_emotion": "solemn_relief_righting_1712"},
                    "needs": ["Ensure Prochazka's name and Annex Four both stand honored permanently"],
                    "intentions": "Hear Vienna's neutral observer and then vote her 1712 conscience.",
                    "internal_monologue": "Forty gold ducats bought the warrant Katarina burned in my own hall. I stood three paces from that brazier for three centuries thinking she broke law, when she broke a bribe.",
                },
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "100% autonomous paleographer pride vindicated before six cities.",
                    "whole_life_pressure": "Heavy iron Staromestska keys steady at her waist.",
                    "sensory_perceptions": {"sight": "Barta escorted past the north bar beside Cerny", "hearing": "Kolarova confirming her vault discovery to the micron", "touch_and_kinesthetics": "Cool brass magnifying glass inside her palm", "smell": "Old vellum", "taste": "Mint"},
                    "triggered_memories": ["Spotting the 40-ducat receipt tucked behind Cerny's bottom shelf cleat"],
                    "emotions": {"surface_emotion": "crisp_scholarly_vindication", "hidden_underlying_emotion": "quiet_relief_for_bohemian_archives"},
                    "needs": ["Return Staromestska Klenotnice to spotless honesty"],
                    "intentions": "Listen carefully to Director Gruber before Havlicek calls the roll.",
                    "internal_monologue": "Both Cerny and Barta are off my stacks forever, and not one citizen in Celetna Street had to suffer for it. Let Vienna speak; my ledger is clean.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five hundred twenty years of unsentimental Habsburg clarity distilled to one moment.",
                    "whole_life_pressure": "Adjusting his black cashmere lapel as six cities turn toward Vienna.",
                    "sensory_perceptions": {"sight": "Harriet Hollis's tin thermos beside 1712 brass Annex Four", "hearing": "Absolute hush beneath sixty-meter Gothic ribs", "touch_and_kinesthetics": "Smooth ebony cane head beneath gloved palm", "smell": "Beeswax and stone", "taste": "Clean air"},
                    "triggered_memories": ["Losing Vienna five to two, Christmas night at Camille's iron gate, and Lake Geneva six to two"],
                    "emotions": {"surface_emotion": "regal_unbent_lucidity", "hidden_underlying_emotion": "unsentimental_historical_respect"},
                    "needs": ["Deliver an honest, unbent Viennese verdict worthy of five centuries"],
                    "intentions": "Step forward to the central stone aisle and address Great Vladislav Hall.",
                    "internal_monologue": "Ludvik Kral is black glass, Barta is ruined over forty ducats, and Tomas Havlicek is staring at a choice that reshapes Europe. Time to speak plainly without a single drop of sugar.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_vaclav_novotny",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly uncompelled sixty-seven-year-old master bookbinder enjoying a peaceful Saturday morning.",
                    "whole_life_pressure": "Sewing linen signatures for a Charles University thesis before noon lunch.",
                    "sensory_perceptions": {"sight": "March sunlight brightening his Celetna Street window", "hearing": "St. Vitus bells distant across Old Town roofs", "touch_and_kinesthetics": "Warm bone folder smoothing linen paper", "smell": "Hide glue and hot caraway soup", "taste": "Rye bread"},
                    "triggered_memories": ["Ingrid Steiner's cheerful voice over the telephone from Savannah"],
                    "emotions": {"surface_emotion": "content_craftsman_calm", "hidden_underlying_emotion": "quiet_pride_in_his_grandfather"},
                    "needs": ["Finish sewing his morning signatures before noon"],
                    "intentions": "Keep his shop warm and quiet wholly untouched by castle politics.",
                    "internal_monologue": "Grandfather's 1848-NOV punch did good honest work this winter, and Ingrid promised to write from Vienna next month. Better stir the soup before the glue pot cools.",
                    "offscreen_activity": "Works peacefully in bright sunlight at his Celetna Street bindery, 100% uncompelled and wholly undisturbed.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_310_script},
        "player_handoff": {
            "active_dilemma": "Barta's echo is cleanly expired, his 1712 kickback is authenticated, and Kral's Alpine wire is permanently cut; Neutral Constitutional Observer Director Alois Gruber now takes the floor before Europe casts its final vote.",
            "prompt": "Hold your quiet stance beside Gabriel as Vienna delivers its closing reflection?",
        },
    }

    # =========================================================================
    # BEAT 311: The Viennese Observer Speaks
    # =========================================================================
    move_311 = (
        "Advancing forty-five minutes through the formal archival entry of Dvorakova's and "
        "Kolarova's certifications to Saturday at 11:55 AM CET (6:55 AM EDT) inside hushed "
        "Great Vladislav Hall, I remain quietly beside Gabriel behind the wooden gallery rail "
        "with my Beat 59 scarred left palm resting steady on oak. Watching Neutral Constitutional "
        "Observer Director Alois Gruber step alone into the bright central granite aisle in "
        "unbent black Viennese cashmere, I meet his five-hundred-twenty-year gaze cleanly without "
        "a hint of triumphalism as Vienna speaks before Prague's final roll-call."
    )

    beat_311_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - NEAR NOON (SATURDAY, MAR 20, 2027 - 11:55 AM CET / 6:55 AM EDT)\n\n"
        "High noon sun pours through tall leaded casements onto the central granite aisle where "
        "Director Alois Gruber stands alone in immaculate black cashmere, silver beard neat and "
        "unbowed. Every bench from Zurich to Savannah falls utterly silent.\n\n"
        "GRUBER\n"
        "Do not expect Viennese repentance, Tomas Havlicek, nor Georgia applause, Katarina "
        "Petrova. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "emotional": "crisp_neutral_wire_enforcement -> unsentimental_habsburg_historical_clarity",
            },
            "Alois Gruber delivered Vienna's piercing unsentimental closing reflection before the final vote",
        )
        + "Haus Bruckner fought Savannah across Vienna marble, Louisiana bayous, Antwerp quays, "
        "and Lake Geneva. You cost my bank twenty-three million Swiss francs and a North Sea "
        "seat, and I still hold zero affection for American sermons on morality.\n\n"
        "He turns slowly toward the oak bench where authentic brass-bound 1712 Annex Four rests "
        "beside Harriet Hollis's steel thermos and Frau Ingrid Steiner's flax rubbing.\n\n"
        "GRUBER\n"
        "Yet five centuries of banking taught me one cold law no blood-oath can outrun: read "
        "the audit results sitting on your own stone today, Prague! Behind locked dynastic doors, "
        "your proudest 1712 elders forged a chipped exchequer die, swapped an 1848 binder's "
        "dummy, pocketed forty gold ducats to enslave glass-gilders, and wired covert switches "
        "under castle masonry! Now look at the other side of the ledger!\n\n"
        "He gestures cleanly with one gloved hand toward Harriet Hollis, Frau Ingrid Steiner, "
        "Helena, Camille, censured Celeste, and Katarina behind the gallery rail.\n\n"
        "GRUBER\n"
        "An unbought South Carolina surveyor paying her own pension bill who refused my Vienna "
        "suite and laughed off century-old photographs! A retired Viennese bookbinder spotting "
        "a scraped fourth stitch from row two! A Celetna Street craftsman handing over a twenty-two-euro "
        "shop receipt untouched! Madame Celeste serving out her Beat One-Twenty censure without "
        "begging one favor! And Katarina Petrova signing away her own lifetime veto in wet ink "
        "so divided mortal keys outlive her! Blood-oath dynasties rot in the dark, Tomas; "
        "transparent rotating craft institutions outlive kings and immortals alike! Vienna "
        "enters its neutral constitutional concurrence with Savannah!\n\n"
        "STERNBERG\n"
        "Five centuries waiting to hear Alois Gruber admit divided ledgers beat locked palaces, "
        "and he delivered it without bending one inch of his spine. House Sternberg stands ready "
        "to vote.\n\n"
        "HAVLICEK\n"
        "Thank you, Director Gruber. Plain Austrian ink rarely misses the mark. "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            50,
            {
                "emotional": "austere_outraged_shock -> serene_constitutional_conviction",
            },
            "Dean Tomas Havlicek accepted Gruber's unsentimental verdict and called the final irreversible vote",
        )
        + "Arch-Notary Milada Kolarova, bring forward Hradcany's 1712 Roll beside original "
        "brass-bound Annex Four. Senior Assessor Henrik Lindholm, call the final irreversible "
        "roll of the Great Vladislav High Conclave as noon strikes Prague!"
    )

    beat_311 = {
        "turn_metadata": {
            "beat_id": 311,
            "scene_title": "The Viennese Observer Speaks",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T10:55:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 11:55 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from Beat 310 (2027-03-20T10:10:00Z) to Sat Mar 20, 2027 11:55 AM CET.",
            "why_cut_here": "Gives Neutral Observer Alois Gruber his definitive unbent, unsentimental Viennese closing statement synthesizing all 5 seasons' evidence, turning Havlicek to call the final irreversible noon roll-call.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alois Gruber wants Prague's 1712 College to face the cold institutional ledger without sentimental illusions; Havlicek weighs three centuries of doctrine.",
                    "what_if_they_fail": "Prague splinters into endless minority challenges even after Kral's fall.",
                    "why_now": "Five minutes before Prague's noon bells strike for the final irreversible vote.",
                },
                "value_charge_flip": "european_consensus: contested_rivalry -> unsentimental_unanimous_clarity",
                "active_opposition_and_clock": "60-day Prague Appeal (1437.42h/1440h); final noon roll-call seconds away.",
                "someone_behaves_badly": "Alois Gruber openly refuses warm forgiveness or Georgia flattery even while conceding Savannah's institutional victory.",
            },
            "core_problem": "IS: Even Europe's sharpest rival banker sees on hard evidence that locked blood-oath dynasties rot into kickbacks while open rotating craft endures. SHOULD: Prague's 1712 College must ratify perpetual non-dynastic craft succession openly.",
            "pressure_and_dilemma": "Havlicek must break 315 years of Hradcany conservatism on open record before all of Europe.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "ONLY trg_s5_prague_1712_founding_charter_appeal (1437.42h/1440h) remains active as Alois Gruber enters Vienna's neutral concurrence and Havlicek calls the final noon roll-call.",
                include_vladislav_compact=False,
                include_barta_echo=False,
            ),
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": ["His unsentimental audit just unified Vienna, Zurich, Bern, and Hradcany's Dean"],
                    "falsely_believes": ["Nothing; he leaves Prague with his Habsburg pride completely intact"],
                    "hides": ["Quiet satisfaction that Prague's shadow-veto era dies today cleanly"],
                    "must_not_know": ["Private domestic warmth awaiting Katarina and Gabriel in Savannah"],
                },
                "npc_tomas_havlicek": {
                    "knows": ["Every single piece of evidence across five cities confirms open craft endures"],
                    "falsely_believes": ["Nothing; his 1848 fear has finally been answered in living law"],
                    "hides": ["Deep solemn relief before calling the noon roll"],
                    "must_not_know": ["What Vaclav Novotny is cooking for lunch on Celetna Street"],
                },
            },
            "cause_and_effect": "Beat 310 Barta dissolved & Kral silenced -> Because Alois Gruber frames the entire five-season record as cold institutional arithmetic rather than sentiment, Dean Havlicek calls the final irreversible noon roll-call -> Sets up Beat 312's unanimous Series Finale Verdict.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Becoming Katarina's warm repentant ally.",
                    "original_chosen_reaction": "Explicitly rejecting repentance and Georgia sermons while delivering a devastating banker's audit proving open craft beats dynastic rot.",
                    "new_light_reframe": "Preserves Gruber's towering, unbent Habsburg dignity forever.",
                    "voice_fingerprint_check": "Silk-dry Viennese statecraft and accounting metaphors.",
                },
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Clapping warmly for Gruber.",
                    "original_chosen_reaction": "Noting with dry irony that Gruber admitted divided ledgers win without bending an inch of his spine.",
                    "new_light_reframe": "Honors their three-century Viennese rivalry.",
                    "voice_fingerprint_check": "Tart Austrian noble candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, profound recognition hearing her fiercest intellectual adversary name every single honest ally she earned.",
                    "whole_life_pressure": "Five minutes until the final 60-day trigger of five seasons retires forever.",
                    "sensory_perceptions": {"sight": "Noon light catching silver threads in Gruber's beard", "hearing": "Gruber listing Harriet, Ingrid, Novotny, Celeste, and her wet-ink Sunset Clause", "touch_and_kinesthetics": "Gabriel's steady warmth beside her shoulder", "smell": "Warm beeswax and winter air", "taste": "Clean stillness"},
                    "triggered_memories": ["Standing across Camille's wet iron gate on Christmas night refusing Gruber's gold"],
                    "emotions": {"surface_emotion": "grave_unmasked_respect", "hidden_underlying_emotion": "deep_quiet_wonder"},
                    "needs": ["Witness Prague's final roll-call cleanly"],
                    "intentions": "Stand steady beside Gabriel as noon chimes.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Absolute unbent clarity choosing institutional durability over nostalgic pride.",
                    "whole_life_pressure": "Vienna train awaits at six; Haus Bruckner's spring ledger adjusts cleanly to open multi-port parity.",
                    "sensory_perceptions": {"sight": "Sternberg's wry smile across the aisle", "hearing": "Havlicek thanking Vienna before calling the roll", "touch_and_kinesthetics": "Ebony stick crisp against granite", "smell": "Limestone and cashmere", "taste": "Dry winter air"},
                    "triggered_memories": ["Signing the Vienna Maritime Unfreeze without flinching in Beat 120"],
                    "emotions": {"surface_emotion": "glacial_unbent_dignity", "hidden_underlying_emotion": "lucid_intellectual_satisfaction"},
                    "needs": ["See Prague's unanimous verdict sealed cleanly before departing for Vienna"],
                    "intentions": "Return to his observer chair and attest the final noon roll.",
                    "internal_monologue": "Not a single bent knee, not a single sentimental lie, and Haus Bruckner walks out of Prague knowing no Bohemian shadow-veto will ever ambush Vienna again.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp master-guild pride hearing a Ringstrasse patriarch praise bookbinders.",
                    "whole_life_pressure": "Needs to pack her beechwood boards carefully for the flight back to Savannah.",
                    "sensory_perceptions": {"sight": "Her 1996 St. Vitus rubbing resting beside brass-bound 1712 Annex Four", "hearing": "Gruber praising her and Vaclav Novotny in Great Vladislav Hall", "touch_and_kinesthetics": "Warm wool shawl wrapped neat around shoulders", "smell": "Old flax paper", "taste": "Mint pastille"},
                    "triggered_memories": ["Sewing 1790 Whitaker spines beside Lukas and Margot in Georgia sun"],
                    "emotions": {"surface_emotion": "dry_viennese_satisfaction", "hidden_underlying_emotion": "warm_pride_in_honest_craft"},
                    "needs": ["Watch Helena and Camille's charter ratified forever"],
                    "intentions": "Sit tall beside Helena and Harriet for the noon vote.",
                    "internal_monologue": "Well! Five hundred years of Ringstrasse silk finally gave Vienna's bookbinders proper credit. Wait until I tell Vaclav and Lukas over strudel!",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Parisian sharpness finally at peace with her own Beat 120 ink.",
                    "whole_life_pressure": "Plain wool lapel reminding everyone she never asked for early amnesty.",
                    "sensory_perceptions": {"sight": "Gruber nodding briefly past her chair with cool respect", "hearing": "St. Vitus's great bronze clock winding for twelve", "touch_and_kinesthetics": "Bare wrist beneath neat wool cuff", "smell": "Cold stone and parchment", "taste": "Clean air"},
                    "triggered_memories": ["Unclipping her silver hunter-envoy cord in Palais Bruckner in Beat 120"],
                    "emotions": {"surface_emotion": "composed_parisian_steel", "hidden_underlying_emotion": "quiet_vindicated_pride"},
                    "needs": ["Cast Geneva's affirmative vote and keep her censure intact"],
                    "intentions": "Stand beside Lindholm and Sternberg for the final roll-call.",
                    "internal_monologue": "Alois Gruber just praised my Beat One-Twenty censure in front of six cities without cracking a smile. Truly, Prague has seen miracles today.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Proud Georgia appellate lawyer watching the finest closing argument of his life on screen.",
                    "whole_life_pressure": "Seven o'clock Saturday morning in Forsyth parlor; Emory Law tuition bill long since paid on honest Savannah fees.",
                    "sensory_perceptions": {"sight": "Alois Gruber bowing cleanly to Havlicek on screen", "hearing": "Owen Gallagher pouring celebratory tea in the kitchen", "touch_and_kinesthetics": "Silver spectacles gleaming in morning light", "smell": "Hot chicory and warm biscuits", "taste": "Black coffee"},
                    "triggered_memories": ["Stamping Celeste's foreclosures void in red ink on Sunday dawn in Beat 17"],
                    "emotions": {"surface_emotion": "quiet_courtroom_awe", "hidden_underlying_emotion": "deep_savannah_pride"},
                    "needs": ["Log Great Vladislav Hall's final noon verdict into Chatham County's permanent record"],
                    "intentions": "Wait beside Margot, Marcel, Owen, Raymond, and Lukas for the noon gavel.",
                    "internal_monologue": "That Viennese banker just argued our own Georgia case better than half the bar in Atlanta. Ring that Prague bell and bring our people home.",
                    "offscreen_activity": "Prepares the Chatham County reciprocal recording docket beside Owen Gallagher and Lukas Steiner in Forsyth parlor.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_311_script},
        "player_handoff": {
            "active_dilemma": "Neutral Constitutional Observer Alois Gruber has entered Vienna's concurrence, and Dean Tomas Havlicek has called the final irreversible noon roll-call of Great Vladislav Hall.",
            "prompt": "Stand beside Gabriel as Prague's noon bells strike and Europe delivers the final verdict of five seasons?",
        },
    }

    # =========================================================================
    # BEAT 312: Perpetual Daylight - The Final High Conclave Verdict
    # =========================================================================
    move_312 = (
        "Advancing forty minutes through the complete continental roll-call to Saturday at "
        "12:35 PM CET (7:35 AM EDT / 6:35 AM CDT) inside sun-flooded Great Vladislav Hall as "
        "St. Vitus Cathedral's bells echo past tall Gothic glass, I stand wholly unmasked under "
        "my sole true legal name beside Gabriel behind the wooden rail. Watching Senior Assessor "
        "Henrik Lindholm, Dean Dr. Tomas Havlicek, Arch-Notary Milada Kolarova, Grafin Mathilde "
        "von Sternberg, Verena von Hallwyl, Jakob Moser, and censured Celeste affix unanimous "
        "seals beneath authentic brass-bound 1712 Annex Four, I listen steadily as Europe "
        "ratifies Perpetual Non-Dynastic Succession, honors Mistr Jan Prochazka's 1712 name on "
        "public stone, remands Ludvik Kral silently forever, keeps Celeste's Beat 120 censure "
        "intact, and retires trg_s5_prague_1712_founding_charter_appeal cleanly to expired."
    )

    beat_312_script = (
        "INT. PRAGUE GREAT VLADISLAV HALL - MAIN NAVE - MIDDAY (SATURDAY, MAR 20, 2027 - 12:35 PM CET / 7:35 AM EDT / 6:35 AM CDT)\n\n"
        "Bright March noon floods ribbed limestone arches as Henrik Lindholm, Tomas Havlicek, "
        "Milada Kolarova, Mathilde von Sternberg, Verena von Hallwyl, Jakob Moser, and censured "
        "Celeste press seven unanimous seals beneath Original Brass-Bound 1712 Annex Four while "
        "Neutral Observer Alois Gruber countersigns.\n\n"
        "LINDHOLM\n"
        "Entered at twelve thirty-five Central European, UNANIMOUS across Prague's 1712 Founding "
        "College, Lake Geneva, House Sternberg, Zurich, and Bern, with Neutral Observer Vienna "
        "attesting! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_prague_1712_founding_charter_appeal",
            100,
            {
                "activation_status": "active -> expired",
                "reason": "Great Vladislav Final High Conclave unanimously ratified Perpetual Non-Dynastic Craft Succession under 1712 Annex Four, dismissed Kral's appeal with prejudice, honored Jan Prochazka, and left zero active triggers anywhere",
            },
            "Great Vladislav Hall delivered its historic unanimous verdict retiring trg_s5_prague_1712_founding_charter_appeal cleanly to expired",
            trigger_id="trg_s5_prague_1712_founding_charter_appeal",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
        )
        + "First: under authentic 1712 Annex Four, Perpetual Non-Dynastic Craft Succession stands "
        "RATIFIED FOREVER for Savannah's Sovereign Eighth Chair, Bull Street's 1790 Patent, "
        "New Orleans's 1842 Gulf Sanctuary Annex, and Clarisse Bouchard's eighteen-thousand-ounce "
        "Bi-River Endowment under rotating mortal boards and Charleston's unbought civic audit, "
        "with Katarina Petrova and Gabriel's wet-ink Advisory Sunset Clause permanently binding!\n\n"
        "HAVLICEK\n"
        "Second: impeached Ludvik Kral's 1712 appeal is DISMISSED WITH PREJUDICE, remanding him "
        "permanently into silent deep Alpine custody with zero further appeals! Jaroslav Cerny "
        "and Ondrej Barta stand permanently stripped of Hradcany office, and wholly uncompelled "
        "Magistra Klara Dvorakova is confirmed permanent Chief Vault Warden of Staromestska "
        "Klenotnice!\n\n"
        "KOLAROVA\n"
        "Third, by unanimous 1712 Founding College decree: the suppressed 1712 servitude warrant "
        "is formally expunged as corrupt extortion, and the name of Master Glass-Gilder Jan "
        "Prochazka shall be carved in public honor on Old Town Square stone before tomorrow noon! "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            75,
            {
                "emotional": "surgical_conclave_dawn_focus -> luminous_315_year_exoneration_peace",
                "freedom_status": "permanent_safe_conduct_sunset_bound_1712_circle_closed_forever",
            },
            "Prague unanimously ratified perpetual non-dynastic succession and honored Jan Prochazka, closing Katarina's 315-year circle",
        )
        + "Three hundred fifteen winters are settled in clean daylight, Katarina Petrova.\n\n"
        "HALLWYL\n"
        "Fourth: Madame Celeste de Montclair's freed 1919 Paris Merchant Bank stands permanently "
        "inviolate! Given your spotless service across five cities, Celeste, Zurich again asks "
        "if you accept early discharge of your Beat One-Twenty censure.\n\n"
        "CELESTE\n"
        "Declined with Parisian gratitude, Verena. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "braced_series_finale_eve_steel -> proud_unbent_parisian_fulfillment",
                "social_relational": "beat_120_two_year_censure_kept_scrupulously_intact_by_choice",
            },
            "Celeste declined early censure remission a second time, preserving her Beat 120 two-year censure intact",
        )
        + "Every signature in this room kept its price intact; my Beat One-Twenty Two-Year "
        "Enforcement Censure stays pinned right where I inked it until December next year!\n\n"
        "HELENA\n"
        "Zero innocent mortals compelled across three hundred twelve days of record, Camille! "
        "Bull Street, Bayou St. John, Whitaker Archive, and Charleston belong to living craft "
        "forever!\n\n"
        "LINDHOLM\n"
        "Prague's Sixty-Day 1712 Founding-Charter Appeal stands PERMANENTLY RETIRED AND EXPIRED! "
        "Zero clocks, zero bonds, and zero warrants remain active across Europe or the Atlantic! "
        "Great Vladislav High Conclave stands permanently ADJOURNED!"
    )

    beat_312 = {
        "turn_metadata": {
            "beat_id": 312,
            "scene_title": "Perpetual Daylight - The Final Verdict",
            "location_id": "prague_great_vladislav_hall",
            "in_world_timestamp": "2027-03-20T11:35:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 12:35 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40m from Beat 311 (2027-03-20T10:55:00Z) to Sat Mar 20, 2027 12:35 PM CET (nearly 2 hours ahead of the 1440h / 2:30 PM CET appeal clock).",
            "why_cut_here": "Delivers the historic unanimous Great Vladislav Hall Series Finale Verdict, honors Jan Prochazka's 1712 name, remands Kral silently forever, preserves Celeste's Beat 120 censure intact, and retires Trigger #3 (trg_s5_prague_1712_founding_charter_appeal -> expired) leaving ZERO active triggers anywhere!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah, New Orleans, and Charleston want perpetual non-dynastic ratification and historical justice for 1712; Europe delivers unanimous judgment.",
                    "what_if_they_fail": "Fifty-year Hradcany regency and blood-oath reversion.",
                    "why_now": "Final noon roll-call closing Prague's 60-day Founding-Charter Appeal.",
                },
                "value_charge_flip": "five_season_struggle: contested_clocks_and_exile -> permanently_ratified_zero_active_triggers",
                "active_opposition_and_clock": "60-day Prague Appeal (1438.08h/1440h) cleanly retired to expired; Ludvik Kral remanded silently with zero further appeals.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: All three Season 5 triggers are now cleanly retired to expired, every sanctuary and endowment stands permanently protected, and Jan Prochazka's name is cleared after 315 winters. SHOULD: Now every rival and ally must depart Prague with their real boundaries and scars intact.",
            "pressure_and_dilemma": "Even in total triumph, every permanent cost remains real: Celeste serves out her censure, Harriet stays unbought, Katarina and Gabriel hold zero institutional veto, and home now awaits.",
            "active_triggers_and_rules_audit": _s5_finale_audits(
                "trg_s5_prague_1712_founding_charter_appeal SATISFIED AND PERMANENTLY RETIRED TO EXPIRED at 12:35 PM CET (1438.08h/1440h). ZERO ACTIVE TRIGGERS REMAIN ANYWHERE IN THE WORLD!",
                appeal_status="expired_explicitly",
                include_vladislav_compact=False,
                include_barta_echo=False,
            ),
            "who_knows_what": {
                "npc_celeste": {
                    "knows": ["Her 1919 Paris bank is permanently inviolate", "She declined early censure pardon a second time with full pride"],
                    "falsely_believes": ["Nothing; her ledger with Katarina and Europe stands spotless"],
                    "hides": ["Quiet warmth knowing she leaves Prague as Katarina's sharpest equal"],
                    "must_not_know": ["Savannah's exact spring porch plans"],
                },
                "npc_helena": {
                    "knows": ["Perpetual Non-Dynastic Craft Succession is ratified forever", "Zero active European clocks remain"],
                    "falsely_believes": ["Nothing; every promise since Beat 1 stands answered in daylight"],
                    "hides": ["Eagerness to fly back to blooming Savannah and her Bull Street apprentices"],
                    "must_not_know": ["What Ingrid plans to hand Katarina in April"],
                },
            },
            "cause_and_effect": "Beat 311 Alois Gruber's concurrence -> Because Prague, Geneva, Zurich, Bern, and Vienna align unanimously under authentic 1712 Annex Four, Great Vladislav Hall ratifies perpetual non-dynastic craft succession and retires the final trigger -> Clears the path for Prague farewells and spring homecoming.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Happily accepting an early pardon for her censure as a finale reward.",
                    "original_chosen_reaction": "Politely declining Zurich's second remission offer so her Beat 120 signature keeps its full honor.",
                    "new_light_reframe": "Honors permanent consequences across five seasons.",
                    "voice_fingerprint_check": "Crisp, proud Parisian parliamentary edge.",
                },
                {
                    "character_id": "npc_milada_kolarova",
                    "obvious_cliche_reaction": "Focusing only on Savannah's charter.",
                    "original_chosen_reaction": "Formally ordering Master Glass-Gilder Jan Prochazka's 1712 name carved on public Old Town stone.",
                    "new_light_reframe": "Closes Katarina's 315-year backstory with concrete historical justice.",
                    "voice_fingerprint_check": "Granite 1712 Arch-Notary gravity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three hundred fifteen winters of flight finally quieted in clear Bohemian midday light.",
                    "whole_life_pressure": "Three permanent scars beneath dark wool; zero warrants left on earth.",
                    "sensory_perceptions": {"sight": "Seven unanimous seals gleaming beside brass-bound 1712 Annex Four", "hearing": "Lindholm's gavel pronouncing zero clocks remaining", "touch_and_kinesthetics": "Gabriel's palm steady over her Beat 59 scarred hand", "smell": "Beeswax, warm stone, and March sun", "taste": "Clean air"},
                    "triggered_memories": ["The night she fled Prague across frozen Vltava ice in 1712"],
                    "emotions": {"surface_emotion": "luminous_unmasked_stillness", "hidden_underlying_emotion": "profound_homecoming_peace"},
                    "needs": ["Bid honest, unsentimental farewell to Prague's rivals and partners", "Go home to Savannah"],
                    "intentions": "Step out into Carolinum Courtyard beside Gabriel and Savannah's delegates.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep pride keeping every signature she inked unbent.",
                    "whole_life_pressure": "Sunday morning Paris carriage already booked; bank trustees awaiting her return.",
                    "sensory_perceptions": {"sight": "Her plain wool lapel spotless without a hunter-envoy cord", "hearing": "Verena von Hallwyl nodding in genuine respect", "touch_and_kinesthetics": "Lightness across her shoulders", "smell": "Cold granite and beeswax", "taste": "Clean air"},
                    "triggered_memories": ["Signing her Beat 120 censure in Palais Bruckner at midnight"],
                    "emotions": {"surface_emotion": "proud_parisian_poise", "hidden_underlying_emotion": "deep_satisfaction"},
                    "needs": ["Take clean leave of Katarina and Gabriel tomorrow morning before Paris"],
                    "intentions": "Join the courtyard dispersal with zero false sentiment.",
                    "internal_monologue": "Early remission? Never. Wearing that censure cleanly to December is the finest proof in Europe that nobody buys Celeste de Montclair.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant grounded clarity knowing Bull Street belongs to living craft forever.",
                    "whole_life_pressure": "Savannah apprentices expecting her back on Bull Street next week.",
                    "sensory_perceptions": {"sight": "Camille grinning beside Clarisse's brass seal and Adeline's bronze", "hearing": "Cheers breaking out faintly over Forsyth parlor's speaker", "touch_and_kinesthetics": "Warm sapphire brooch pinned firm on her collar", "smell": "Lemon vervain and beeswax", "taste": "Clean water"},
                    "triggered_memories": ["Finding the 1790 brass seal behind her grandmother's oak backing in Beat 12"],
                    "emotions": {"surface_emotion": "radiant_earned_joy", "hidden_underlying_emotion": "deep_gratitude_for_every_hand_that_helped"},
                    "needs": ["Receive Harriet Hollis's first clean annual audit seal in Carolinum Courtyard"],
                    "intentions": "Pack Clarisse's charter safely and greet Harriet and Ingrid outside.",
                    "internal_monologue": "Unanimous across Europe, zero mortals compelled, and Jan Prochazka's name goes on Old Town stone tomorrow. Clarisse Bouchard would be grinning ear to ear.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Profound stillness watching five centuries of exile finish in noon sunlight.",
                    "whole_life_pressure": "Closed Beat 1 pocket watch resting silent in his wool vest.",
                    "sensory_perceptions": {"sight": "March sun lighting the faint silver scar across Katarina's left palm", "hearing": "St. Vitus midday bells rolling over Hradcany roofs", "touch_and_kinesthetics": "Warmth of her hand in his", "smell": "Cedar, wax, and crisp snow air", "taste": "Clean air"},
                    "triggered_memories": ["Clicking his pocket watch shut on Forsyth balcony in Beat 1"],
                    "emotions": {"surface_emotion": "quiet_grounded_triumph", "hidden_underlying_emotion": "overwhelming_devotion"},
                    "needs": ["Walk Katarina out of Hradcany under open sky and take her home to spring Savannah"],
                    "intentions": "Stand beside her through Carolinum's afternoon farewells.",
                    "internal_monologue": "Zero active clocks, zero warrants, zero aliases left anywhere on earth. Five months ago she stood on our rail holding a stolen brooch; today Prague just carved Jan Prochazka's name in stone because she refused to run.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce archival joy watching Savannah's Whitaker Archive secured for centuries.",
                    "whole_life_pressure": "Already planning Monday's spring cataloging schedule with Lukas.",
                    "sensory_perceptions": {"sight": "Lindholm's gavel falling on the Forsyth parlor screen", "hearing": "Marcel popping apple cider beside Beat 64's bolted brass sill", "touch_and_kinesthetics": "Warm ceramic mug in both hands", "smell": "Cinnamon cider and spring rain", "taste": "Spiced cider"},
                    "triggered_memories": ["Refusing to shutter her public reading room during Vienna's underwriting freeze"],
                    "emotions": {"surface_emotion": "beaming_savannah_vindication", "hidden_underlying_emotion": "profound_relief_for_future_curators"},
                    "needs": ["Prepare Whitaker Archive for Helena, Ingrid, and Katarina's homecoming"],
                    "intentions": "Toast the unanimous verdict with Marcel, Arthur, Owen, Raymond, and Lukas.",
                    "internal_monologue": "Perpetual non-dynastic craft succession! Not a banker in Vienna or a prefect in Prague can touch our cedar shelves for the next three hundred years.",
                    "offscreen_activity": "Raises spiced cider with Savannah's entire uncompelled circle inside Forsyth parlor celebrating the unanimous Great Vladislav Hall verdict.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_312_script},
        "player_handoff": {
            "active_dilemma": "Great Vladislav High Conclave stands permanently adjourned with ZERO active triggers anywhere on earth; every rival and unbought partner now gathers in Carolinum Courtyard for unsentimental Prague farewells.",
            "prompt": "Step out into thawing March sunlight in Carolinum Courtyard to meet Harriet Hollis, Klara Dvorakova, and Alois Gruber before departing Bohemia?",
        },
    }

    return [
        (move_309, beat_309),
        (move_310, beat_310),
        (move_311, beat_311),
        (move_312, beat_312),
    ]


def _build_beats_313_to_316() -> list[tuple[str, dict[str, Any]]]:
    """Beats 313-316: Unsentimental Prague farewells preserving Harriet Hollis's unbought grit,
    Klara Dvorakova's cool scholarly boundary, Alois Gruber's unbent Habsburg dignity, and
    Celeste's scrupulously intact Beat 120 censure beside Mistr Jan Prochazka's newly chiseled
    1712 public stone; followed by blooming late-March homecoming across Bull Street and
    Whitaker Maritime Archive where Savannah's mortal craft apprentices thrive in daylight."""

    # =========================================================================
    # BEAT 313: Square on the Books Beneath St. Vitus
    # =========================================================================
    move_313 = (
        "Advancing three hours and forty-five minutes after Great Vladislav Hall's adjournment "
        "to Saturday afternoon, March 20, 2027 at 4:20 PM CET (11:20 AM EDT) inside thawing "
        "Carolinum Courtyard beneath St. Vitus spires, I stand openly beside Gabriel with zero "
        "clocks left ticking anywhere on earth. Respecting every real boundary we earned across "
        "five seasons, I watch unbought Harriet Hollis hand Helena and Camille Charleston's "
        "first clean annual municipal audit seal, permanent Chief Vault Warden Klara Dvorakova "
        "honor Frau Ingrid Steiner's craft while keeping cool distance from me, and Director "
        "Alois Gruber take Vienna's unbent leave."
    )

    beat_313_script = (
        "EXT. PRAGUE CAROLINUM COURTYARD - LATE AFTERNOON (SATURDAY, MAR 20, 2027 - 4:20 PM CET / 11:20 AM EDT)\n\n"
        "Warming March sun melts snow off Gothic cobbles as airport coaches and Vienna's black "
        "sedan wait beyond the stone arch. Unbought Harriet Hollis tucks her Mala Strana pension "
        "receipt inside her oilskin coat, grips her scuffed steel King Street thermos, and hands "
        "Helena and Camille a crisp blue-ribboned Charleston civic audit seal.\n\n"
        "HARRIET\n"
        "First annual Charleston Coastal Civic Audit Seal stamped clean and dated March twentieth, "
        "Miss Helena and Doctor Bouchard-Dupre. Commissioner Rutledge logged the duplicate back "
        "on East Bay Street an hour ago. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            50,
            {
                "emotional": "unshakable_lowcountry_institutional_steel -> crisp_unbought_coastal_completion",
                "social_relational": "square_on_the_books_not_friends_annual_charleston_audit_sealed",
            },
            "Unbought Harriet Hollis delivered Charleston's first clean annual audit seal to Helena and Camille while preserving her exact boundary with Katarina",
        )
        + "Do not step over offering airport hugs, Miss Petrova. Square on the books, not friends. "
        "Keep your hands out of Savannah's executive room, keep your ledgers dry, and I will "
        "audit Miss Helena's receipts next spring.\n\n"
        "HELENA\n"
        "Not a single penny out of place next spring, Miss Hollis. Safe flight straight home "
        "to King Street Wharf.\n\n"
        "Harriet nods once, brisk and proud, climbing aboard the south shuttle. Across the damp "
        "flagstones, permanent Chief Vault Warden Klara Dvorakova pauses strictly in front of "
        "Frau Ingrid Steiner, presenting a cedar-boxed brass replica of the 1712 St. Vitus "
        "four-petal flax mold without softening her cool look toward Katarina.\n\n"
        "DVORAKOVA\n"
        "Master binder to master binder, Frau Steiner. Take this certified 1712 four-petal guild "
        "mold back to Vienna and Georgia so Whitaker's apprentices see honest Bohemian wire lines. "
        + sc(
            "M",
            "person_or_agent",
            "npc_klara_dvorakova",
            25,
            {
                "role": "permanent_chief_vault_warden_staromestska_klenotnice",
                "emotional": "fierce_bohemian_custodial_integrity -> cool_autonomous_craft_respect",
            },
            "Permanent Chief Vault Warden Klara Dvorakova honored Ingrid Steiner's craft while keeping cool distance from Katarina",
        )
        + "As for you, Katarina Petrova: my stacks are clean, Cerny and Barta are gone, and I "
        "still remember Factors Walk. Do not expect Christmas cards from Prague.\n\n"
        "INGRID\n"
        "A true guildswoman speaks plain, Magistra Dvorakova. Thank you for this fine brass mold; "
        "my son Lukas will frame your provenance card straight beside Whitaker's 1790 shelves.\n\n"
        "Near the iron gate, Director Alois Gruber pauses beside his Vienna rail car in crisp "
        "black cashmere, offering Katarina and Gabriel one calm, unbent Viennese incline.\n\n"
        "GRUBER\n"
        "Six o'clock express back to Wien Hauptbahnhof, Katarina Petrova and Monsieur Gabriel. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "vienna_bound_diplomatic_coach",
                "emotional": "unsentimental_habsburg_historical_clarity -> unbent_regal_viennese_departure",
            },
            "Director Alois Gruber departed Prague for Vienna with unbent Habsburg dignity intact",
        )
        + "Haus Bruckner adjusts its spring ledger to Open Multi-Port Parity without tears or "
        "grudges. You cost Vienna twenty-three million francs, broke Prague's shadow-veto, and "
        "walked away owning neither crown nor debt. Enjoy your spring sunshine in Georgia; should "
        "your rotating boards ever grow sloppy in eighty years, Vienna still reads spreadsheets.\n\n"
        "GABRIEL\n"
        "Fair warning, Alois. Safe crossing back to the Ringstrasse, and keep your plum tea dry."
    )

    beat_313 = {
        "turn_metadata": {
            "beat_id": 313,
            "scene_title": "Square on the Books Beneath St. Vitus",
            "location_id": "prague_carolinum_courtyard",
            "in_world_timestamp": "2027-03-20T15:20:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 4:20 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 312 (2027-03-20T11:35:00Z) to Sat Mar 20, 2027 4:20 PM CET.",
            "why_cut_here": "Locks in every permanent boundary and earned dignity after the verdict: Harriet Hollis proudly unbought, Klara Dvorakova autonomous and frosty, Alois Gruber regal and unbent.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Every rival and unbought auditor wants to depart Prague on their own terms without fake sentiment.",
                    "what_if_they_fail": "Five seasons of grounded character truth would collapse into cheap reconciliation theater.",
                    "why_now": "Late afternoon dispersal immediately after Great Vladislav Hall adjourns.",
                },
                "value_charge_flip": "rivalry_tension: high_stakes_confrontation -> clean_unsentimental_respect",
                "active_opposition_and_clock": "Zero active triggers remaining; external real-world governance accountability (Harriet's annual audit, Gruber's 80-year warning) stays alive.",
                "someone_behaves_badly": "Both Harriet Hollis and Klara Dvorakova bluntly reject soft warmth toward Katarina even in victory.",
            },
            "core_problem": "IS: Victory is complete, yet real people keep real memories and real boundaries. SHOULD: Honor every boundary without trying to charm away earned scars.",
            "pressure_and_dilemma": "Accepting that being 'square on the books, not friends' is higher respect than velvet affection.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Charleston's first clean annual audit seal is delivered to Helena and Camille", "Her pension bill is paid off Charleston's voucher"],
                    "falsely_believes": ["Nothing; she returns to King Street Wharf owning every line of her work"],
                    "hides": ["Quiet respect for Helena and Camille's craft boards"],
                    "must_not_know": ["Private immortal history between Katarina and Celeste"],
                },
                "npc_alois_gruber": {
                    "knows": ["Prague's shadow-veto is dead and Vienna enters Open Multi-Port Parity cleanly"],
                    "falsely_believes": ["Nothing; he leaves with clear Viennese vision"],
                    "hides": ["Genuine intellectual admiration for Katarina's refusal to hoard power"],
                    "must_not_know": ["What Celeste writes to Katarina from Paris next month"],
                },
            },
            "cause_and_effect": "Beat 312 unanimous Vladislav Verdict -> Because every party kept their real costs intact, Carolinum's farewells preserve Harriet's unbought grit, Dvorakova's frosty autonomy, and Gruber's unbent dignity -> Sets up Beat 314's Sunday morning farewell with Celeste beside Prochazka's stone.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Finally hugging Katarina and forgiving 1986.",
                    "original_chosen_reaction": "Handing the audit seal to Helena and Camille while repeating 'Square on the books, not friends' and boarding her shuttle.",
                    "new_light_reframe": "Keeps Charleston's integrity immortal in the reader's memory.",
                    "voice_fingerprint_check": "Blunt, practical King Street surveyor cadence.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Vowing bitter revenge or becoming warm grandfatherly mentor.",
                    "original_chosen_reaction": "Leaving crisp and unbent, noting dryly that Vienna still reads spreadsheets in eighty years.",
                    "new_light_reframe": "Leaves Vienna alive as a permanent, dignified institutional counterweight.",
                    "voice_fingerprint_check": "Unruffled Habsburg wit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet satisfaction seeing every boundary respected with zero masks.",
                    "whole_life_pressure": "Tomorrow morning's visit to Jan Prochazka's newly carved stone and Celeste's Paris train.",
                    "sensory_perceptions": {"sight": "Melting March snow gleaming off Carolinum cobbles", "hearing": "Gruber's sedan door clicking softly shut", "touch_and_kinesthetics": "Warm late sun on her wool shoulders", "smell": "Wet limestone and pine", "taste": "Clean air"},
                    "triggered_memories": ["Standing behind Harriet's porch rail in January"],
                    "emotions": {"surface_emotion": "composed_unmasked_ease", "hidden_underlying_emotion": "deep_respect_for_honest_boundaries"},
                    "needs": ["Bid Celeste farewell tomorrow morning", "Go home to spring Savannah"],
                    "intentions": "Meet Celeste and Havlicek beneath Old Town Square tomorrow morning before the flight home.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought King Street pride ready to get back to Charleston docks.",
                    "whole_life_pressure": "Sunday morning dock timber delivery awaiting her signature back in South Carolina.",
                    "sensory_perceptions": {"sight": "Blue ribbon neat on Helena's audit folder", "hearing": "Shuttle motor idling smoothly at the gate", "touch_and_kinesthetics": "Scuffed steel thermos warm under her elbow", "smell": "Cold Prague air and diesel", "taste": "Charleston roast"},
                    "triggered_memories": ["Signing her father's rebuilt King Street ledger"],
                    "emotions": {"surface_emotion": "brisk_businesslike_closure", "hidden_underlying_emotion": "quiet_pride_in_doing_it_right"},
                    "needs": ["Catch her shuttle cleanly and return to Charleston"],
                    "intentions": "Fly home owning every single word she spoke in Bohemia.",
                    "internal_monologue": "Pension paid, audit seal stamped, and not one European baron bought my seat. Time to get back to salt air and honest shrimp boats.",
                },
                {
                    "character_id": "npc_klara_dvorakova",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear-headed pride in Staromestska Klenotnice restored to spotless guardianship.",
                    "whole_life_pressure": "Heavy iron vault key ring now permanently hers.",
                    "sensory_perceptions": {"sight": "Ingrid Steiner's gentle craftsperson fingers holding the 1712 brass mold", "hearing": "St. Vitus bells distant above thawing roofs", "touch_and_kinesthetics": "Cold iron keys steady at her hip", "smell": "Cedar box and March melt", "taste": "Mint"},
                    "triggered_memories": ["Locking Cerny's 1848 dummy into the evidence archive"],
                    "emotions": {"surface_emotion": "frosty_courtesy_to_katarina", "hidden_underlying_emotion": "genuine_warmth_toward_ingrid"},
                    "needs": ["Return to Staromestska Klenotnice and catalog Annex Four properly"],
                    "intentions": "Keep Prague's archives incorruptible for the next three centuries.",
                    "internal_monologue": "Ingrid Steiner deserves that 1712 mold. As for Katarina Petrova, she freed my mind on Savannah oak and freed my vault from Barta and Cerny, and I still prefer my quiet stacks to Georgia visitors.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unbent five-century Viennese equilibrium.",
                    "whole_life_pressure": "Six o'clock express back to Wien Hauptbahnhof.",
                    "sensory_perceptions": {"sight": "Katarina and Gabriel standing side by side with zero guards", "hearing": "Gabriel's dry remark about plum tea", "touch_and_kinesthetics": "Warm leather inside his waiting coach", "smell": "Fresh snow melt and wool", "taste": "Clean winter air"},
                    "triggered_memories": ["Setting his plum tea box on Forsyth parlor's table in November"],
                    "emotions": {"surface_emotion": "regal_unflustered_farewell", "hidden_underlying_emotion": "rare_respect_for_worthy_rivals"},
                    "needs": ["Return to Vienna and recalibrate Haus Bruckner cleanly"],
                    "intentions": "Board the six o'clock Vienna express unbowed.",
                    "internal_monologue": "Twenty-three million francs for a lesson in institutional longevity, and Prague's shadow-veto buried permanently. Not a cheap winter, yet Haus Bruckner survives cleanly with its spine straight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp Parisian poise packing her single valise at Mala Strana.",
                    "whole_life_pressure": "Paris express leaves at eleven tomorrow morning; bank ledgers wait on Rue de la Paix.",
                    "sensory_perceptions": {"sight": "Plain wool lapel hanging clean over her wooden chair", "hearing": "Thawing drips along the Mala Strana eaves", "touch_and_kinesthetics": "Smooth leather valise straps", "smell": "Cedar and French soap", "taste": "Espresso"},
                    "triggered_memories": ["Standing on River Street in Beat 6 chasing a Nassau ketch"],
                    "emotions": {"surface_emotion": "dry_parisian_closure", "hidden_underlying_emotion": "deep_unspoken_respect"},
                    "needs": ["See Jan Prochazka's newly chiseled stone beside Katarina tomorrow morning before leaving for Paris"],
                    "intentions": "Meet Katarina, Gabriel, and Helena on Old Town Square at ten-fifteen Sunday.",
                    "internal_monologue": "Four hundred twenty years chasing ledgers across two continents, and tomorrow I leave Prague beside a freshly carved glazier's name wearing my censure without a scratch of regret.",
                    "offscreen_activity": "Packs her Paris folio and confirms her 1919 Paris Merchant Bank trustees' Monday morning opening.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_313_script},
        "player_handoff": {
            "active_dilemma": "Harriet Hollis, Klara Dvorakova, and Alois Gruber have each taken their unsentimental leave; tomorrow morning in Old Town Square, Jan Prochazka's 1712 stone plaque is unveiled before Celeste departs for Paris and Savannah's charter flies home.",
            "prompt": "Meet Celeste, Havlicek, and Milada Kolarova beneath Old Town Square's bright Sunday sun?",
        },
    }

    # =========================================================================
    # BEAT 314: The Paris Train and the Public Stone
    # =========================================================================
    move_314 = (
        "Advancing seventeen hours and fifty-five minutes to bright Sunday morning, March 21, 2027 "
        "at 10:15 AM CET (5:15 AM EDT) across thawing Old Town Square beside Tyn Arcade, keeping "
        "scrupulously clear of uncompelled Master Bookbinder Vaclav Novotny's quiet Celetna Street "
        "doorway, I step openly under my sole true legal name beside Gabriel, Helena, Camille, "
        "Frau Ingrid Steiner, and Magistrate Beatrice Moreau to stand before the freshly chiseled "
        "limestone plaque honoring 'Mistr Jan Prochazka, 1712.' Facing censured Celeste de "
        "Montclair beside her waiting Paris carriage while Dr. Tomas Havlicek and Arch-Notary "
        "Milada Kolarova look on beneath Old Town Arch, I offer Celeste an unsentimental equal's "
        "farewell before we board our flight home to spring Savannah."
    )

    beat_314_script = (
        "EXT. PRAGUE OLD TOWN SQUARE - TYN ARCADE - MORNING (SUNDAY, MAR 21, 2027 - 10:15 AM CET / 5:15 AM EDT)\n\n"
        "Bright March sunlight warms crisp chisel cuts in fresh limestone beside Tyn Arcade: "
        "'MISTR JAN PROCHAZKA, 1712 - HONEST CRAFT UNBOUND.' Three blocks off, Celetna Street "
        "rests wholly quiet and undisturbed. Beside her Paris-bound carriage stands Celeste in "
        "plain charcoal wool, Beat 120 lapel un-signeted and proud.\n\n"
        "KOLAROVA\n"
        "Chiseled before dawn by Old Town guild masons and logged into Hradcany's permanent "
        "register, Katarina Petrova. "
        + sc(
            "M",
            "person_or_agent",
            "npc_milada_kolarova",
            25,
            {
                "location": "prague_old_town_square",
                "emotional": "solemn_315_year_reckoning -> quiet_historic_closure",
            },
            "Arch-Notary Milada Kolarova confirmed Jan Prochazka's 1712 guild plaque entered permanently in Old Town Square",
        )
        + "Three hundred fifteen winters after you fed that corrupt warrant to my brazier, "
        "Prague keeps Jan Prochazka's name in public sunlight.\n\n"
        "HAVLICEK\n"
        "Safe crossing back to Georgia and Louisiana, Sovereign Eighth Peer Bouchard, Doctor "
        "Bouchard-Dupre, Frau Steiner, and Magistrate Moreau. "
        + sc(
            "M",
            "person_or_agent",
            "npc_tomas_havlicek",
            25,
            {
                "location": "prague_old_town_square",
                "emotional": "serene_constitutional_conviction -> respectful_scholarly_farewell",
            },
            "Dean Tomas Havlicek bade Savannah's delegation safe return with unforced constitutional respect",
        )
        + "You forced an ancient college to read its own Annex Four aloud; Prague will honor "
        "every line of it.\n\n"
        "CELESTE\n"
        "Do not turn misty on Bohemian cobbles, Katarina; it ruins four centuries of earned "
        "reputation! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "paris_bound_diplomatic_carriage",
                "emotional": "proud_unbent_parisian_fulfillment -> sharp_warm_equal_farewell",
            },
            "Celeste departed for Paris with her freed 1919 bank and intact Beat 120 censure",
        )
        + "My 1919 Paris Merchant Bank opens spotless tomorrow morning, my Beat One-Twenty "
        "Two-Year Enforcement Censure stays nailed straight onto my coat until December next "
        "year without a single shortcut, and Geneva's parliamentary floor finally reads clean "
        "ledgers! Five months ago I chased you off River Street over a forged Nassau ketch; "
        "today I leave you owning nothing except your real name and a house full of free people. "
        "Expect a dry postcard from Rue de la Paix once April hits.\n\n"
        "GABRIEL\n"
        "We will pin it right beside Beat Sixty-Four's brass sill, Celeste. Keep Geneva sharp "
        "while Savannah learns how to be quiet for a change.\n\n"
        "HELENA\n"
        "And thank you for swearing 1712 on Prague stone beside Katarina without flinching, "
        "Celeste. Clarisse's Eighth Chair will not forget who stood on that marble floor.\n\n"
        "CELESTE\n"
        "Naturally you will not, Sovereign Eighth Peer; good Parisian banking leaves lasting "
        "impressions. Driver, Prague Main Station! Enjoy your Georgia jasmine, Katarina Petrova.\n\n"
        "Celeste's carriage rolls smoothly across sunlit cobbles toward the Vltava as Ingrid "
        "tucks her beechwood boards neatly under one arm.\n\n"
        "INGRID\n"
        "Notice we did not knock once on Vaclav's bell on Celetna Street; let an honest binder "
        "keep his Sunday peace. Airport coach is idling past the square, everyone; Savannah's "
        "azaleas are blooming right now."
    )

    beat_314 = {
        "turn_metadata": {
            "beat_id": 314,
            "scene_title": "The Paris Train and the Public Stone",
            "location_id": "prague_old_town_square",
            "in_world_timestamp": "2027-03-21T09:15:00Z",
            "in_world_day_label": "Sunday, Mar 21, 2027 - 10:15 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 55 minutes",
            "calendar_check": "Advances monotonically +17h55m from Beat 313 (2027-03-20T15:20:00Z) to Sun Mar 21, 2027 10:15 AM CET.",
            "why_cut_here": "Pays off Jan Prochazka's 1712 guild plaque in public daylight, keeps Vaclav Novotny wholly undisturbed, gives Celeste a razor-sharp equal's departure keeping her Beat 120 censure intact, and launches the flight home to spring Savannah.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants to depart for Paris with full sharp-edged parity and zero sentimentality; Kolarova wants Katarina to see Prochazka's stone carved in daylight.",
                    "what_if_they_fail": "315 years of Prague history would close without physical public closure.",
                    "why_now": "Sunday morning right before Celeste's Paris train and Savannah's homeward charter.",
                },
                "value_charge_flip": "prague_exile_1712: hunted_alley_flight -> sunlit_public_stone_and_free_departure",
                "active_opposition_and_clock": "Zero active triggers anywhere in the world; ordinary schedules (Paris train, Savannah charter) guide the farewell.",
                "someone_behaves_badly": "Celeste playfully scolds Katarina against turning misty on cobbles so four centuries of Parisian edge stay intact.",
            },
            "core_problem": "IS: Three hundred fifteen winters of Prague exile end beneath bright Sunday sun beside Jan Prochazka's stone. SHOULD: Depart Bohemia cleanly without disturbing innocent Czech craftsmen.",
            "pressure_and_dilemma": "Closing the European chapter forever while carrying every hard-won relationship forward cleanly.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": ["Her 1919 Paris bank is free and her Beat 120 censure remains intact through Dec 2028", "Jan Prochazka's name stands carved in Old Town Square"],
                    "falsely_believes": ["Nothing; she departs Prague wholly squared with Katarina"],
                    "hides": ["Genuine, rare fondness beneath her crisp Parisian banter"],
                    "must_not_know": ["Savannah's exact spring board agenda"],
                },
                "npc_milada_kolarova": {
                    "knows": ["Prochazka's 1712 plaque is permanently carved and Annex Four stands ratified"],
                    "falsely_believes": ["Nothing; Hradcany's 1712 ledger is finally honest"],
                    "hides": ["Quiet awe seeing Katarina walk away from Prague in daylight instead of running"],
                    "must_not_know": ["What Marcel is spinning on Forsyth Square's turntable"],
                },
            },
            "cause_and_effect": "Beat 313 Carolinum farewells -> Because Kolarova ordered Prochazka's name carved overnight and Celeste honors her intact Beat 120 censure to Paris, Katarina closes 1712 completely -> Returns home to blooming spring Savannah in Beat 315.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Giving an emotional tearful goodbye speech.",
                    "original_chosen_reaction": "Teasing Katarina about a forged Nassau ketch from Beat 6, keeping her Beat 120 censure proud, and promising a dry Paris postcard.",
                    "new_light_reframe": "Completes Celeste's 5-season rival-to-equal arc with classic HBO wit.",
                    "voice_fingerprint_check": "Unmistakable clipped Parisian banking irony.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Dragging everyone into Novotny's shop for a celebratory party.",
                    "original_chosen_reaction": "Deliberately leaving Vaclav Novotny in quiet Sunday peace and turning eyes toward Savannah's blooming azaleas.",
                    "new_light_reframe": "Honors Beat 280's strict boundary protecting ordinary craftspeople.",
                    "voice_fingerprint_check": "Warm, practical Viennese craftswoman wisdom.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of Bohemian winter melting cleanly off her bones.",
                    "whole_life_pressure": "Homeward charter waiting; zero forged passports in her coat.",
                    "sensory_perceptions": {"sight": "Fresh pale chisel cuts reading 'MISTR JAN PROCHAZKA, 1712'", "hearing": "Celeste's carriage wheels rolling down sunlit cobbles", "touch_and_kinesthetics": "Warm March sun across her Beat 59 scarred hand", "smell": "Thawing stone and fresh bread from Old Town", "taste": "Clean morning air"},
                    "triggered_memories": ["Standing ten feet from Kolarova's crimson wax pan in winter 1712"],
                    "emotions": {"surface_emotion": "serene_full_circle_peace", "hidden_underlying_emotion": "deep_gratitude_for_daylight"},
                    "needs": ["Fly home beside Gabriel and Savannah's family to blooming spring Georgia"],
                    "intentions": "Board the afternoon charter home under her sole true legal name.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of razor elegance settled into earned autonomy.",
                    "whole_life_pressure": "Eleven o'clock Paris express; Monday morning Rue de la Paix vault review.",
                    "sensory_perceptions": {"sight": "Katarina and Gabriel standing side by side beneath Tyn spires", "hearing": "Helena's honest thanks echoing across cobbles", "touch_and_kinesthetics": "Smooth wool over her un-signeted lapel", "smell": "March melt and carriage leather", "taste": "Dark roast"},
                    "triggered_memories": ["Sliding her crimson card beneath Helena's Bull Street mail slot in Beat 6"],
                    "emotions": {"surface_emotion": "sharp_amused_parisian_elegance", "hidden_underlying_emotion": "genuine_respect_for_true_equals"},
                    "needs": ["Catch her Paris train cleanly and serve out her censure with honor"],
                    "intentions": "Send Katarina a dry postcard from Paris once April arrives.",
                    "internal_monologue": "Started in Savannah chasing a stolen sapphire and a Nassau ketch; ended in Prague watching a glazier's name carved in stone. Not a bad winter for an old French banker.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet joy watching Katarina leave Prague under bright sun with zero shadows behind her.",
                    "whole_life_pressure": "Beat 1 silver pocket watch resting silent beside Marcel's flask.",
                    "sensory_perceptions": {"sight": "Sun glittering off Tyn Church spires and Prochazka's fresh stone", "hearing": "Ingrid mentioning Savannah's blooming azaleas", "touch_and_kinesthetics": "Easy warmth in his coat sleeve brushing Katarina's wrist", "smell": "Crisp March sun", "taste": "Clean air"},
                    "triggered_memories": ["Promising Katarina on Forsyth porch that Prague would finish the circle"],
                    "emotions": {"surface_emotion": "warm_easy_steadiness", "hidden_underlying_emotion": "eager_to_bring_her_home_to_spring"},
                    "needs": ["Get everyone onto the charter and walk back across Beat 64's bolted brass sill"],
                    "intentions": "Take Katarina home to blooming Savannah.",
                    "internal_monologue": "Look at her standing in Old Town Square sunlight with zero aliases and zero warrants left on earth. Let Prague keep its winter; Georgia spring is waiting.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Happy anticipation to finish Whitaker Archive's final 1790 leather spine before April.",
                    "whole_life_pressure": "Lukas probably forgot to water her basil pot in Savannah while she was in Prague.",
                    "sensory_perceptions": {"sight": "Sunlit Celetna Street archway wholly peaceful in the distance", "hearing": "St. Vitus morning bells chiming ten-thirty", "touch_and_kinesthetics": "Smooth beechwood press boards tucked under her arm", "smell": "Fresh pastry and spring melt", "taste": "Sweet roll"},
                    "triggered_memories": ["Rebinding that 1712 Bohemian guild folder thirty years ago"],
                    "emotions": {"surface_emotion": "brisk_cheerful_craft_pride", "hidden_underlying_emotion": "deep_satisfaction_seeing_craft_triumph"},
                    "needs": ["Board the flight back to Savannah and check Lukas's collars"],
                    "intentions": "Finish sewing Whitaker's last 1790 volume before flying home to Vienna in April.",
                    "internal_monologue": "Vaclav stays undisturbed, Jan Prochazka's name is carved clean, and my suitcase holds a certified 1712 four-petal mold. Time to get back to Savannah and make sure Lukas ate proper soup.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Exuberant Creole pride preparing to reopen her Bayou St. John forge in full spring.",
                    "whole_life_pressure": "Flying directly back to New Orleans after the charter leg so Tulane's spring ironwork apprentices start Tuesday.",
                    "sensory_perceptions": {"sight": "Adeline's 1919 bronze counter-seal tucked dry inside her satchel", "hearing": "Airport shuttle horn calling from the north arch", "touch_and_kinesthetics": "Warm brass clasp on her travel case", "smell": "Cool March breeze", "taste": "Black coffee"},
                    "triggered_memories": ["Holding Adeline's bronze behind her forged iron gate in December"],
                    "emotions": {"surface_emotion": "bright_unburdened_resolve", "hidden_underlying_emotion": "deep_sisterhood_with_helena"},
                    "needs": ["Bring New Orleans's ratified perpetual charter home to Maître Broussard and Dean Fontenot"],
                    "intentions": "Spark Tulane's first spring ironwork apprenticeship class and video-call Bull Street Friday.",
                    "internal_monologue": "Perpetual Gulf Sanctuary Annex, Tulane Ironwork Chair funded for a century, and Clarisse's key resting safe. Wait until Dean Fontenot sees Prague's seven unanimous seals!",
                    "offscreen_activity": "Loads Clarisse's and Adeline's sealed charter trunks onto the airport shuttle bound for the transatlantic charter home.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_314_script},
        "player_handoff": {
            "active_dilemma": "Prague's 315-year circle is completely closed in bright daylight, Celeste has departed for Paris keeping her censure intact, and your transatlantic charter carries you home to blooming late-March Savannah.",
            "prompt": "Return to sunlit spring Bull Street five days later to see Savannah's rotating mortal craft board thriving in daylight?",
        },
    }

    # =========================================================================
    # BEAT 315: Spring Light on Bull Street
    # =========================================================================
    move_315 = (
        "Advancing five days across our quiet transatlantic return home to blooming late-March "
        "spring Savannah on Friday morning, March 26, 2027 at 10:30 AM EDT (9:30 AM CDT), I walk "
        "up sun-warmed Bull Street beside Gabriel past opening pink azaleas and yellow jasmine "
        "with zero diplomatic folders in either hand. Pausing cheerfully strictly at the open "
        "brick courtyard doorway of Helena's art restoration studio to honor Article Six's "
        "zero-immortal boundary, I drop off fresh iced vervain bundles on the outer sill and "
        "watch Helena wearing her Beat 1 sapphire brooch guide two young Savannah apprentices "
        "under bright raking lamps while Camille checks in live from her New Orleans forge."
    )

    beat_315_script = (
        "EXT./INT. HELENA'S BULL STREET ART RESTORATION STUDIO - SPRING MORNING (FRIDAY, MAR 26, 2027 - 10:30 AM EDT / 9:30 AM CDT)\n\n"
        "Spring breeze carries yellow jasmine past open shutters where Clarisse's 1790 brass seal "
        "and Prague's ratified 1712 Annex Four gleam under glass. Two apprentices work beside "
        "Helena wearing her Beat 1 sapphire brooch as Katarina and Gabriel set fresh vervain on "
        "the courtyard sill.\n\n"
        "HELENA\n"
        "Look at you two actually respecting my courtyard chalk line without a single magistrate "
        "waving a gavel! "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "luminous_315_year_exoneration_peace -> warm_spring_savannah_ease",
            },
            "Katarina returned home to blooming spring Savannah, honoring Article Six cheerfully at Bull Street's sunny sill",
        )
        + "Thank you for the fresh vervain leaves, Katarina. Meet our inaugural spring rotating-board "
        "apprentices, Devon and Priya, funded straight out of Clarisse's Bi-River Public Endowment "
        "with zero immortal votes in the room! Careful on that rabbit-skin glue temperature, Devon; "
        "raking light shows every hurried brushstroke.\n\n"
        "On the pine bench, a tablet chimes bright with sparks flying behind Dr. Camille "
        "Bouchard-Dupre inside her 1842 Garden District forge.\n\n"
        "CAMILLE (V.O.)\n"
        "Spring morning from Bayou St. John, you three! "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "location": "nola_camille_workshop",
                "emotional": "bright_unburdened_resolve -> radiant_spring_forge_vitality",
            },
            "Camille opened Tulane's inaugural spring ironwork apprenticeship class inside her permanent Gulf Sanctuary Annex",
        )
        + "Hear that hammer behind me? Tulane's first three spring ironwork fellows just fired "
        "my grandfather's 1842 forge under Maître Broussard's permanent Louisiana trust, with "
        "Dean Fontenot already beaming over their scroll templates! And tell Gabriel my forged "
        "iron magnolia looks better on your Forsyth sill than any padlock in Europe!\n\n"
        "GABRIEL\n"
        "Still bolted tight beside Marcel's two brass screws, Camille, and not one Viennese "
        "courier has knocked all week. Look at those two apprentices working under bright "
        "Savannah sun, Helena: nobody glancing over their shoulder, nobody carrying a borrowed "
        "name, and zero European clocks ticking over this workbench.\n\n"
        "HELENA\n"
        "And notice what I am NOT letting you off the hook for tomorrow at eleven sharp, both "
        "of you! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "radiant_earned_joy -> grounded_chairwoman_vitality",
            },
            "Helena chaired Savannah's inaugural rotating mortal craft board cleanly in bright spring daylight",
        )
        + "Our First Spring Custodianship Review convenes right here with Margot, Marcel, "
        "Arthur, Camille on video, and Harriet Hollis dialed in from King Street Wharf, which "
        "means when we open executive budget ballots, you two step cheerfully out onto the "
        "garden bench! Now walk down to Whitaker Archive before lunch; Frau Ingrid Steiner is "
        "finishing her very last 1790 leather spine before her Vienna flight next week, and "
        "Marcel brought his portable turntable!"
    )

    beat_315 = {
        "turn_metadata": {
            "beat_id": 315,
            "scene_title": "Spring Light on Bull Street",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-03-26T14:30:00Z",
            "in_world_day_label": "Friday, Mar 26, 2027 - 10:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "5 days 5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5d5h15m from Beat 314 (2027-03-21T09:15:00Z) to Fri Mar 26, 2027 10:30 AM EDT (Savannah in EDT after Mar 14 DST).",
            "why_cut_here": "Shows the living thematic payoff of all five seasons: young Savannah and New Orleans craft apprentices thriving in bright spring sunlight under rotating mortal boards without Katarina pulling a single string.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants to show Katarina and Gabriel the living craft apprentices thriving cleanly while playfully enforcing tomorrow's Article Six boundary.",
                    "what_if_they_fail": "The Sunset Clause would feel theoretical rather than lived.",
                    "why_now": "First blooming spring morning home on Bull Street five days after Prague.",
                },
                "value_charge_flip": "legacy_anxiety: fear_of_mortal_fragility -> vibrant_self_governing_spring_craft",
                "active_opposition_and_clock": "Zero active triggers; tomorrow's 11:00 AM First Spring Custodianship Review enforces Article Six's real-life institutional discipline.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Savannah and New Orleans's craft boards now operate wholly independently in bright spring sunlight. SHOULD: Katarina and Gabriel savor belonging to a home they do not have to control.",
            "pressure_and_dilemma": "Learning the quiet joy of standing at the sunny doorway rather than holding every key inside the room.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Devon and Priya are thriving under Clarisse's Bi-River Public Endowment", "Tomorrow's inaugural spring review enforces Article Six strictly"],
                    "falsely_believes": ["Nothing; she governs Bull Street cleanly in broad daylight"],
                    "hides": ["Quiet awe at how peaceful Katarina looks standing in Georgia sun"],
                    "must_not_know": ["What Ingrid stitched into Katarina's April farewell gift"],
                },
                "npc_camille_bouchard": {
                    "knows": ["Tulane's first three spring ironwork fellows are working inside her permanent 1842 studio"],
                    "falsely_believes": ["Nothing; both rivers stand united and free"],
                    "hides": ["Excitement to join Savannah's twilight toast over speaker next Saturday"],
                    "must_not_know": ["What Marcel is teasing Gabriel about over at Whitaker Archive"],
                },
            },
            "cause_and_effect": "Beat 314 departure from Prague -> Because Great Vladislav Hall ratified perpetual non-dynastic craft succession forever, Savannah and New Orleans launch their first spring mortal craft apprenticeships wholly free of immortal strings -> Leads to Beat 316's cedar-hall gathering at Whitaker Maritime Archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Giving a grand emotional speech thanking Katarina for saving the city.",
                    "original_chosen_reaction": "Teasing Katarina about honoring the courtyard sill, coaching Devon on rabbit-skin glue, and reminding them both they step onto the garden bench during tomorrow's budget vote.",
                    "new_light_reframe": "Shows living craft and real institutional boundaries working naturally.",
                    "voice_fingerprint_check": "Crisp, warm art-restorer authority.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Reciting formal legal titles over video.",
                    "original_chosen_reaction": "Talking proudly over ringing forge hammers about Tulane's first three spring ironwork fellows.",
                    "new_light_reframe": "Brings New Orleans's permanent Gulf Sanctuary Annex vividly to life.",
                    "voice_fingerprint_check": "Vibrant Creole craftswoman energy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, effortless lightness watching living craft thrive without a single secret string.",
                    "whole_life_pressure": "Warm Georgia spring air across healed scars; afternoon walk over to Whitaker Street.",
                    "sensory_perceptions": {"sight": "Yellow jasmine drifting past open shutters onto gilt-frame benches", "hearing": "Ringing forge hammers over Camille's New Orleans speaker", "touch_and_kinesthetics": "Warm brick sill beneath her Beat 59 scarred hand", "smell": "Pine varnish, fresh vervain, and blooming azaleas", "taste": "Sweet spring air"},
                    "triggered_memories": ["Slipping into this exact Bull Street studio in November rain behind shutters"],
                    "emotions": {"surface_emotion": "warm_unhurried_ease", "hidden_underlying_emotion": "profound_belonging"},
                    "needs": ["Check in warmly with Frau Ingrid Steiner, Margot, Marcel, Lukas, Arthur, Owen, and Raymond at Whitaker Archive"],
                    "intentions": "Walk down sunlit Whitaker Street beside Gabriel after lunch.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative flow teaching young artisans under raking light.",
                    "whole_life_pressure": "Prepping tomorrow's spring board packet while keeping Devon's gesso smooth.",
                    "sensory_perceptions": {"sight": "Katarina and Gabriel smiling easily at her sunny doorway", "hearing": "Camille laughing over Bayou St. John hammer clangs", "touch_and_kinesthetics": "Familiar weight of her Beat 1 sapphire brooch on linen", "smell": "Warm hide glue and fresh lemon vervain", "taste": "Iced vervain tea"},
                    "triggered_memories": ["Unwrapping the 1790 brass seal under a lone lamp five months ago"],
                    "emotions": {"surface_emotion": "bright_grounded_vitality", "hidden_underlying_emotion": "deep_sisterly_affection"},
                    "needs": ["Keep her apprentices sharp and run tomorrow's inaugural budget review cleanly"],
                    "intentions": "Send Katarina and Gabriel on to Whitaker Archive to catch Ingrid and Marcel.",
                    "internal_monologue": "Look at Devon and Priya under the raking lamp without a cloud on Bull Street. Clarisse Bouchard built this room for days exactly like this one.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet wonder watching five centuries of survival turn into simple spring daylight.",
                    "whole_life_pressure": "Promised Marcel he would return the emptied Bay Street flask polished clean.",
                    "sensory_perceptions": {"sight": "Pink azaleas opening across Bull Street squares", "hearing": "Helena coaching an apprentice on glue temperature", "touch_and_kinesthetics": "Sun warming dark cotton sleeves", "smell": "Jasmine and varnish", "taste": "Clean air"},
                    "triggered_memories": ["Standing on this street in Beat 31 catching Novak's vervain blade"],
                    "emotions": {"surface_emotion": "easy_relaxed_warmth", "hidden_underlying_emotion": "deep_quiet_happiness"},
                    "needs": ["Walk Katarina over to Whitaker Archive to see Ingrid Steiner and Marcel"],
                    "intentions": "Tease Marcel about his turntable and return the polished flask.",
                    "internal_monologue": "No European couriers, no midnight docks, just two apprentices learning real gilt work while Katarina brings fresh vervain to the sill. I could get used to Georgia spring.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Master craftswoman satisfaction tying off the final double-hemp stitch of Whitaker's 1790 collection.",
                    "whole_life_pressure": "Packing her Vienna flight trunk next weekend while watching Lukas work beside Margot.",
                    "sensory_perceptions": {"sight": "Crisp calfskin spines gleaming along cedar shelves", "hearing": "Marcel testing a Bill Evans LP on his portable turntable", "touch_and_kinesthetics": "Smooth waxed hemp thread sliding through linen", "smell": "Cedar, beeswax, and apple cake", "taste": "Black tea"},
                    "triggered_memories": ["Opening her Josefstädter Strasse door to two snow-dusted strangers in November"],
                    "emotions": {"surface_emotion": "brisk_master_craft_contentment", "hidden_underlying_emotion": "warm_motherly_pride_in_lukas"},
                    "needs": ["Finish the final spine and show Katarina and Gabriel the restored 1790 shelf"],
                    "intentions": "Welcome Katarina and Gabriel into Whitaker Archive at two-fifteen.",
                    "internal_monologue": "Three hundred water-stained 1790 spines bound clean in linen and calfskin, Lukas standing tall on his own feet in Georgia sunlight, and one last empty linen journal waiting for Katarina next week.",
                    "offscreen_activity": "Ties off the final waxed-hemp stitch on Whitaker Maritime Archive's last 1790 shipping volume alongside Lukas Steiner and Dr. Margot Beauchamp.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_315_script},
        "player_handoff": {
            "active_dilemma": "Bull Street and New Orleans are thriving under living spring apprentices; down at Whitaker Maritime Archive, Frau Ingrid Steiner is tying off her final 1790 spine before returning to Vienna while Savannah's whole uncompelled circle gathers.",
            "prompt": "Walk down cedar-scented Whitaker Street beside Gabriel to visit Ingrid, Lukas, Margot, Marcel, Arthur, Owen, Raymond, and Beatrice?",
        },
    }

    # =========================================================================
    # BEAT 316: Cedar Shelves and Bay Street Iron
    # =========================================================================
    move_316 = (
        "Advancing three hours and forty-five minutes to warm Friday afternoon, March 26, 2027 "
        "at 2:15 PM EDT inside sunlit Whitaker Maritime Archive, I walk openly under my sole "
        "true legal name beside Gabriel into the cedar-scented reading room where soft Bill "
        "Evans piano drifts off Marcel's portable turntable. Greeting wholly uncompelled Frau "
        "Ingrid Steiner, Lukas Steiner, Dr. Margot Beauchamp, Arthur Pendelton, Owen Gallagher, "
        "Raymond Cleary, Magistrate Beatrice Moreau, and Marcel with zero shadows and zero "
        "compulsion anywhere in the room, I watch Ingrid tie off the final 1790 linen spine "
        "while Gabriel returns Marcel's polished Bay Street flask."
    )

    beat_316_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - SPRING AFTERNOON (FRIDAY, MAR 26, 2027 - 2:15 PM EDT)\n\n"
        "Golden March sunlight floods tall cedar map shelves where every water-stained 1790 "
        "ledger now gleams in fresh linen and calfskin. Soft Bill Evans vinyl spins from Marcel's "
        "portable turntable as Frau Ingrid Steiner ties off one final waxed-hemp knot beside "
        "Lukas Steiner and Dr. Margot Beauchamp.\n\n"
        "INGRID\n"
        "Three hundred and twelve volumes sewn straight, Doctor Beauchamp, and not one shaky "
        "gutter left in Savannah! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            50,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "brisk_master_craft_contentment -> fulfilled_viennese_master_pride",
            },
            "Frau Ingrid Steiner completed rebinding Whitaker Archive's entire 1790 collection before her April return to Vienna",
        )
        + "Lukas, you actually matched my 1884 cross-stitch tension on that last spine; I can "
        "board my Vienna flight next Sunday knowing Georgia bookbinding will not embarrass me!\n\n"
        "LUKAS STEINER\n"
        "High praise from Josefstädter Strasse, Mutti! And look at our first clean spring grant "
        "ledger, Miss Katarina: eighteen thousand ounces of Clarisse's Bi-River Public Endowment "
        "just wired full annual conservation stipends to Whitaker Archive and Tulane without one "
        "Austrian freeze or foreign lien!\n\n"
        "MARGOT\n"
        "Every single trustee signed completely free, and we hung Magistra Dvorakova's certified "
        "1712 four-petal brass mold right beside Folio 1790-VII so Savannah students learn where "
        "honest paper comes from.\n\n"
        "Gabriel sets a gleaming emptied brass pocket flask neatly beside Marcel's polished Beat "
        "96 German-silver pocket dividers on the cedar rail. Marcel rolls his fully healed left "
        "shoulder easily and grins.\n\n"
        "MARCEL\n"
        "Empty of Kentucky rye and returned without one Prague dent, Gabriel! "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "blunt_protective_bay_street_friction -> easy_unburdened_chosen_family_warmth",
                "medical_injury": "shoulder_completely_healed_zero_stiffness",
            },
            "Marcel celebrated fully healed Bay Street freedom beside Savannah's uncompelled circle",
        )
        + "My shoulder has zero rain-stiffness left, Bay Street antique crates are clearing "
        "Charleston without a hiccup, and nobody in this room has had a velvet string near their "
        "ears since November! Tell me straight, Arthur: how does it feel closing your biggest "
        "case without billing one European client?\n\n"
        "ARTHUR\n"
        "My daughter finishes Emory Law on honest Savannah fees next month, Marcel, and Owen "
        "just convinced our local preservation credit union to sponsor two more student benches!\n\n"
        "OWEN\n"
        "Aye, and Magistrate Moreau recorded Great Vladislav Hall's unanimous seven-seal decree "
        "into Chatham County Superior books this morning! Zero warrants, zero bonds, zero "
        "European ghosts left anywhere on our docket.\n\n"
        "RAYMOND\n"
        "Feels mighty good running Savannah's daylight archives with my mother's cedar roof "
        "tight against spring showers, Miss Katarina. "
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "steady_vindicated_pride -> serene_daylight_stewardship",
            },
            "Raymond Cleary thrived as Savannah's wholly free daylight estate archivist",
        )
        + "And Judge Moreau reminded me to tell you both: tomorrow morning at eleven sharp on "
        "Bull Street, Miss Helena convenes the inaugural spring budget review with Miss Harriet "
        "Hollis live on speaker!"
    )

    beat_316 = {
        "turn_metadata": {
            "beat_id": 316,
            "scene_title": "Cedar Shelves and Bay Street Iron",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-03-26T18:15:00Z",
            "in_world_day_label": "Friday, Mar 26, 2027 - 2:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 315 (2027-03-26T14:30:00Z) to Fri Mar 26, 2027 2:15 PM EDT.",
            "why_cut_here": "Brings together the entire uncompelled Savannah ensemble (Ingrid, Lukas, Margot, Marcel, Arthur, Owen, Raymond, Beatrice) paying off every personal thread across 5 seasons (Emory Law, mother's cedar roof, healed shoulder, 312 rebound 1790 volumes, Bill Evans).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's uncompelled circle celebrates their finished spring craft and endowment launch; Katarina and Gabriel savor being ordinary welcomed guests.",
                    "what_if_they_fail": "The ensemble's five-season arcs would feel unfinished.",
                    "why_now": "Frau Ingrid Steiner finishes sewing the final 1790 volume before flying home to Vienna next week.",
                },
                "value_charge_flip": "savannah_home_front: besieged_archives -> flourishing_permanent_public_institution",
                "active_opposition_and_clock": "Zero active triggers; tomorrow's inaugural spring board review puts Article Six into lived daylight practice.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Every Savannah mortal who once risked entanglement in Old-World wars now thrives freely on their own craft and terms. SHOULD: Keep that boundary crystal-clear tomorrow when the inaugural executive budget review sits.",
            "pressure_and_dilemma": "Even among warm friends, real institutional maturity means stepping back cleanly during tomorrow's executive vote.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_ingrid_steiner": {
                    "knows": ["All 312 1790 volumes are rebound cleanly", "Lukas mastered her 1884 cross-stitch"],
                    "falsely_believes": ["Nothing; she prepares happily for Vienna next Sunday"],
                    "hides": ["The blank linen-bound house journal she stitched privately for Katarina"],
                    "must_not_know": ["What Harriet Hollis plans to say during tomorrow's spring budget review"],
                },
                "npc_marcel": {
                    "knows": ["His shoulder is completely healed and Bay Street freight runs clear", "Gabriel returned his Bay Street flask spotless"],
                    "falsely_believes": ["Nothing; Bay Street is completely square"],
                    "hides": ["Picking out a fresh Bill Evans pressing for next Saturday's Forsyth porch evening"],
                    "must_not_know": ["Private conversation between Beatrice, Katarina, and Gabriel tomorrow in the courtyard"],
                },
            },
            "cause_and_effect": "Beat 315 Bull Street spring craft -> Because the Bi-River Endowment cleared its first clean spring stipends and Ingrid finished rebinding all 312 volumes, Savannah's entire uncompelled circle thrives in daylight -> Sets up Beat 317's live Article Six executive review.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Weeping about leaving Lukas behind in Georgia.",
                    "original_chosen_reaction": "Praising Lukas's 1884 cross-stitch tension briskly so Georgia won't embarrass Vienna.",
                    "new_light_reframe": "Honors her unsentimental master-binder voice to the end.",
                    "voice_fingerprint_check": "Tart, affectionate Viennese guild pride.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Giving a solemn speech forgiving Beat 3.",
                    "original_chosen_reaction": "Inspecting his emptied rye flask, rolling his healed shoulder, and ribbing Arthur about unpaid European legal bills.",
                    "new_light_reframe": "Feels genuinely earned and lived-in.",
                    "voice_fingerprint_check": "Easy, wry Bay Street dealer cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet wonder hearing every ordinary human milestone (Emory Law, cedar shingles, 312 spines) unfold untouched.",
                    "whole_life_pressure": "Zero clocks; savoring an afternoon with chosen family.",
                    "sensory_perceptions": {"sight": "312 gleaming calfskin spines catching Georgia afternoon sun", "hearing": "Bill Evans vinyl crackling softly beside Marcel's laugh", "touch_and_kinesthetics": "Warm cedar rail beneath her ungloved fingertips", "smell": "Beeswax, cedar, and lemon cake", "taste": "Sweet iced tea"},
                    "triggered_memories": ["Standing on Whitaker Street in November wondering if she had to burn her life to stay free"],
                    "emotions": {"surface_emotion": "warm_serene_gratitude", "hidden_underlying_emotion": "deep_fulfilled_peace"},
                    "needs": ["Honor tomorrow's Article Six boundary cleanly on Bull Street"],
                    "intentions": "Attend the open opening of tomorrow's spring review and step happily into the garden for executive session.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Deep craftsman's fulfillment completing a masterpiece restoration beside her son.",
                    "whole_life_pressure": "Flying home to Josefstädter Strasse next Sunday; still wants to drop off her blank journal at Forsyth Square Friday.",
                    "sensory_perceptions": {"sight": "Lukas grinning proudly beside Dr. Beauchamp", "hearing": "Soft jazz warming the high cedar hall", "touch_and_kinesthetics": "Warm bone folder resting inside her apron pocket", "smell": "Hide glue and spring breeze", "taste": "Black tea"},
                    "triggered_memories": ["Receiving Beatrice's Georgia State Bar fellowship envelope for Lukas in Vienna"],
                    "emotions": {"surface_emotion": "brisk_triumphant_contentment", "hidden_underlying_emotion": "tender_pride_in_lukas"},
                    "needs": ["Give Katarina her blank linen journal next Friday before leaving Savannah"],
                    "intentions": "Enjoy one final blooming week in Georgia with Lukas and her new Savannah friends.",
                    "internal_monologue": "Three hundred twelve spines restored, my boy smiling in bright sunlight, and not a single Ringstrasse banker left knocking on anyone's door. Worth every winter mile.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unburdened Bay Street joy.",
                    "whole_life_pressure": "Unloading two clean Charleston antique crates Monday morning.",
                    "sensory_perceptions": {"sight": "His Beat 96 German-silver dividers gleaming beside his empty flask", "hearing": "Arthur and Owen trading dry legal jokes", "touch_and_kinesthetics": "Zero pain rolling his left shoulder", "smell": "Cedar wood and warm vinyl", "taste": "Iced coffee"},
                    "triggered_memories": ["Sliding his $480 cash invoice across Bull Street oak in Beat 61"],
                    "emotions": {"surface_emotion": "easy_jovial_warmth", "hidden_underlying_emotion": "genuine_chosen_family_loyalty"},
                    "needs": ["Vote honestly on Bull Street's spring apprenticeship budget tomorrow morning"],
                    "intentions": "Show up sharp at Helena's table tomorrow at eleven.",
                    "internal_monologue": "My shoulder healed clean, my dividers saw four countries, and Bill Evans finally sounds right without a single string tied behind anybody's eyes.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet dignity owning every hour on his own watch.",
                    "whole_life_pressure": "Picking up fresh peaches and rosemary for his mother in Pooler after four.",
                    "sensory_perceptions": {"sight": "Clean estate ledgers neatly tabbed in bright daylight", "hearing": "Soft piano over cheerful voices", "touch_and_kinesthetics": "Crisp linen waistcoat neat and unhurried", "smell": "Cedar and spring sun", "taste": "Sweet tea"},
                    "triggered_memories": ["Bolting down Forsyth Square's loose brass threshold plate with Marcel in Beat 64"],
                    "emotions": {"surface_emotion": "poised_warm_calm", "hidden_underlying_emotion": "deep_satisfaction_in_free_work"},
                    "needs": ["Keep Bull and Bay Street archives spotless for tomorrow's spring audit"],
                    "intentions": "Deliver next week's morning mail to Forsyth Square including Celeste's Paris postcard.",
                    "internal_monologue": "Five months ago I was sneaking blue carbons under a loose brass plate in the dark. Look at this room today: every window open, every roof dry, and every signature honest.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical King Street surveyor prepping her red pencil for tomorrow's 11:00 AM review.",
                    "whole_life_pressure": "Checking fresh safety pilings along King Street Wharf funded by Rotterdam's $1,230,000 restitution.",
                    "sensory_perceptions": {"sight": "Bright new pine pilings gleaming over Charleston harbor", "hearing": "Gulls and harbor tugs across Cooper River", "touch_and_kinesthetics": "Warm steel thermos beside her clipboard", "smell": "Lowcountry salt breeze", "taste": "Black coffee"},
                    "triggered_memories": ["Standing in Great Vladislav Hall ignoring Barta's photographs"],
                    "emotions": {"surface_emotion": "focused_waterfront_grit", "hidden_underlying_emotion": "quiet_pride_in_safe_timbers"},
                    "needs": ["Dial cleanly into Savannah's inaugural spring custodianship review at 11:00 AM tomorrow"],
                    "intentions": "Verify every line of Bull Street and Tulane's spring budget strictly by the book.",
                    "internal_monologue": "New safety timbers nailed straight down King Street Wharf, and tomorrow at eleven I test whether Savannah really keeps those two immortals out in the garden during budget votes.",
                    "offscreen_activity": "Inspects new timber pilings along Charleston's King Street Wharf ahead of tomorrow's 11:00 AM video review.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_316_script},
        "player_handoff": {
            "active_dilemma": "Savannah's uncompelled circle thrives in bright spring sun; tomorrow morning at 11:00 AM EDT, Helena convenes the inaugural Three-City Spring Custodianship Review with Harriet Hollis live on screen, testing Article Six in lived everyday peace.",
            "prompt": "Walk over to Bull Street Saturday morning and honor Article Six cleanly when executive session opens?",
        },
    }

    return [
        (move_313, beat_313),
        (move_314, beat_314),
        (move_315, beat_315),
        (move_316, beat_316),
    ]


def _build_beats_317_to_320() -> list[tuple[str, dict[str, Any]]]:
    """Beats 317-320: Inaugural Three-City Spring Custodianship Review enforcing Article Six in
    lived peace; April morning in Forsyth Parlor with Ingrid Steiner's blank linen journal and
    censured Celeste's dry Paris postcard; an unhurried consenting spring night in Forsyth
    Gallery (50% soft-erotic adult prose / 50% crisp HBO fade-to-black); and Beat 320's
    full-circle GRAND SERIES FINALE CURTAIN ('Six Bells, Open Balcony') echoing Beats 1, 64,
    128, 192, and 256 with ZERO active triggers remaining anywhere on earth."""

    # =========================================================================
    # BEAT 317: The Garden Bench and the Executive Door
    # =========================================================================
    move_317 = (
        "Advancing twenty hours and forty-five minutes to bright Saturday morning, March 27, 2027 "
        "at 11:00 AM EDT (10:00 AM CDT) inside Helena's sunlit Bull Street studio, I attend the "
        "open public welcome of our First Three-City Spring Custodianship Review beside Gabriel "
        "as Margot Beauchamp, Marcel, Arthur Pendelton, Dr. Camille Bouchard-Dupre on New "
        "Orleans video, and unbought Harriet Hollis and Commissioner Eleanor Rutledge on "
        "Charleston's screen open the annual docket. The exact instant Helena calls executive "
        "budget deliberation under Article Six, I rise cheerfully beside Gabriel without a word "
        "of protest and step outside onto the blooming magnolia courtyard bench to share quiet "
        "coffee with Magistrate Beatrice Moreau while mortals govern themselves indoors."
    )

    beat_317_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (SATURDAY, MAR 27, 2027 - 11:00 AM EDT / 10:00 AM CDT)\n\n"
        "Spring breeze stirs pine worktables where Helena taps her brass paperweight cleanly "
        "beside Margot, Marcel, and Arthur as Camille glows live from New Orleans and unbought "
        "Harriet Hollis sits crisp beside Commissioner Eleanor Rutledge on Charleston's screen.\n\n"
        "HARRIET (V.O.)\n"
        "Good morning, Bull Street and Bayou St. John. Public audit opening logged at eleven sharp. "
        "Before we inspect spring apprenticeship budgets and varnish invoices, Miss Helena, test "
        "Article Six Amendment One right in front of East Bay Street.\n\n"
        "HELENA\n"
        "Right on schedule, Miss Hollis! Executive budget deliberation opens now. Katarina "
        "Petrova and Monsieur Gabriel, thank you for dropping off fresh vervain; kindly step "
        "out onto the magnolia garden bench until my bell rings at twelve-fifteen!\n\n"
        "MARCEL\n"
        "No eavesdropping through the jasmine shutter either, Gabriel! Margot and I are about to "
        "argue over whether Whitaker needs two new book presses or four, and I prefer losing "
        "without five-hundred-year-old referees!\n\n"
        "EXT. BULL STREET COURTYARD GARDEN - MORNING (SATURDAY, MAR 27, 2027 - 11:04 AM EDT)\n\n"
        "The heavy oak studio door clicks warmly shut behind Katarina and Gabriel. Blooming pink "
        "magnolias shade a wrought-iron garden bench where Magistrate Beatrice Moreau pours three "
        "steaming mugs of black Savannah coffee.\n\n"
        "BEATRICE\n"
        "Sit down and drink before it cools, both of you. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "grave_constitutional_vigilance -> dry_serene_judicial_wonder",
            },
            "Magistrate Beatrice Moreau marveled over spring coffee as Katarina and Gabriel happily honored Article Six outside",
        )
        + "Five months ago on a foggy Tybee sandbar, you stood behind white chalk weighing six "
        "centuries of Prague steel and European warrants. Today a twenty-six-year-old restorer "
        "just shooed you out into a blooming courtyard so ordinary people can argue over book "
        "presses without your vote, and you did not even twitch.\n\n"
        "GABRIEL\n"
        "Hear Marcel raising his voice past the brick transom already, Beatrice? That is the "
        "sound of a room nobody had to compel. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "steady_unbowed_daylight_reply -> easy_content_spring_parity",
            },
            "Gabriel savored hearing Savannah's uncompelled board debate freely inside Bull Street",
        )
        + "Tell me honestly, Judge: after thirty years on River Street's bench, did you ever "
        "expect Katarina Petrova to look this content sitting outside a locked budget meeting?\n\n"
        "BEATRICE\n"
        "Not for one minute back in November, Monsieur Gabriel. Even Harriet Hollis looked "
        "faintly impressed on that Charleston screen before she hid it behind her thermos. "
        "Enjoy the quiet magnolia shade, Katarina Petrova; you gave away your crown and kept "
        "something far harder to build.\n\n"
        "Inside the sunlit brick wall, muffled laughter breaks cleanly between Helena, Camille, "
        "and Harriet's dry Carolina chuckle as spring wind shakes pale petals over the garden rail."
    )

    beat_317 = {
        "turn_metadata": {
            "beat_id": 317,
            "scene_title": "The Garden Bench and the Executive Door",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-03-27T15:00:00Z",
            "in_world_day_label": "Saturday, Mar 27, 2027 - 11:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 45 minutes",
            "calendar_check": "Advances monotonically +20h45m from Beat 316 (2027-03-26T18:15:00Z) to Sat Mar 27, 2027 11:00 AM EDT.",
            "why_cut_here": "Dramatizes the Binding Immortal Advisory Sunset Clause & Article Six in warm lived reality: Katarina and Gabriel happily step outside onto the magnolia bench while mortals debate book presses inside.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet and Helena enforce Article Six strictly in everyday peace; Beatrice measures how genuinely Katarina changed since November.",
                    "what_if_they_fail": "The Sunset Clause would stay paper theory rather than lived habit.",
                    "why_now": "Inaugural First Spring Custodianship Review convening across Savannah, New Orleans, and Charleston.",
                },
                "value_charge_flip": "exclusion_from_power: five_century_terror -> peaceful_chosen_liberation",
                "active_opposition_and_clock": "Zero active triggers; ordinary real-world boardroom debates (Margot vs. Marcel on book presses) keep the world alive.",
                "someone_behaves_badly": "Marcel playfully kicks Gabriel out of the budget room so he can argue over book presses with Margot free of immortal referees.",
            },
            "core_problem": "IS: The oak door clicks shut on Katarina and Gabriel by their own wet-ink Sunset Clause. SHOULD: Stepping outside into blooming spring shade proves freedom from velvet control is real.",
            "pressure_and_dilemma": "Proving that letting go of control does not shrink life; it finally lets real life begin.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": ["Katarina and Gabriel honored Article Six effortlessly without a hint of vanity", "Harriet Hollis saw them step outside live on screen"],
                    "falsely_believes": ["Nothing; her judicial assessment is completely clear"],
                    "hides": ["Rare, quiet admiration for how deeply Katarina transformed since Tybee Dock"],
                    "must_not_know": ["What Celeste wrote on her April Paris postcard"],
                },
                "npc_helena": {
                    "knows": ["The inaugural spring board budget runs cleanly with zero immortals inside"],
                    "falsely_believes": ["Nothing; she leads Bull Street with full sovereignty"],
                    "hides": ["Planning to drop fresh spring yellow jasmine at Forsyth Square's latch next Saturday morning"],
                    "must_not_know": ["Beatrice's private remark outside on the garden bench"],
                },
            },
            "cause_and_effect": "Beat 316 Whitaker gathering -> Because the inaugural spring board review enforces Article Six in bright everyday peace, Katarina and Gabriel experience letting go of power as genuine spring liberation -> Sets up Beat 318's April morning gifts and mail in Forsyth Parlor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Giving a sentimental eulogy for their journey.",
                    "original_chosen_reaction": "Dryly comparing Tybee's foggy chalk line to getting shooed into a garden over book presses.",
                    "new_light_reframe": "Distills five seasons of transformation into one crisp, grounded HBO image.",
                    "voice_fingerprint_check": "Dry, razor-clear Southern magistrate wit.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Deferring politely to Gabriel's wisdom.",
                    "original_chosen_reaction": "Shooing Gabriel out past the jasmine shutter so he can lose an argument with Margot over two versus four book presses.",
                    "new_light_reframe": "Makes living mortal self-governance feel funny, noisy, and real.",
                    "voice_fingerprint_check": "Warm, blunt Bay Street candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Effortless stillness discovering that standing outside a locked door in sunlight feels like pure freedom.",
                    "whole_life_pressure": "Warm ceramic mug in her scarred palm; zero European deadlines anywhere on her calendar.",
                    "sensory_perceptions": {"sight": "Pale pink magnolia petals drifting across wrought iron", "hearing": "Muffled laughter between Helena, Camille, and Harriet inside", "touch_and_kinesthetics": "Warm brick bench under spring cotton", "smell": "Black coffee and magnolia blossoms", "taste": "Clean dark roast"},
                    "triggered_memories": ["Standing behind Beat 40's white remand chalk on Factors Walk"],
                    "emotions": {"surface_emotion": "serene_amused_peace", "hidden_underlying_emotion": "deep_unburdened_liberation"},
                    "needs": ["Enjoy quiet spring week ahead of Frau Ingrid Steiner's Vienna farewell"],
                    "intentions": "Savor the sunny garden hour beside Gabriel and Beatrice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare personal warmth beneath decades of austere judicial rigor.",
                    "whole_life_pressure": "Afternoon admiralty property deeds waiting cleanly on her River Street desk.",
                    "sensory_perceptions": {"sight": "Katarina resting easily beside Gabriel with zero tension in her shoulders", "hearing": "Marcel debating book presses behind oak", "touch_and_kinesthetics": "Warm mug cradling cold fingers", "smell": "Spring blossoms and roasted chicory", "taste": "Black coffee"},
                    "triggered_memories": ["Katarina slamming her Vienna passport onto her gavel block in Beat 39"],
                    "emotions": {"surface_emotion": "dry_wry_satisfaction", "hidden_underlying_emotion": "deep_earned_respect"},
                    "needs": ["Keep River Street Exchange spotless and attend next Saturday's Forsyth twilight gathering"],
                    "intentions": "Finish her coffee in the garden and return to River Street.",
                    "internal_monologue": "Five months ago she walked into iron remand cuffs to save this studio. Today she sits happily on a garden bench while a mortal dealer argues over presses. That is the only miracle worth keeping.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounded contentment hearing chosen family argue freely indoors.",
                    "whole_life_pressure": "Planning a quiet Friday evening at home once Ingrid drops off her farewell gift next week.",
                    "sensory_perceptions": {"sight": "Sunlight catching Katarina's calm profile beneath pink magnolias", "hearing": "Beatrice's dry chuckle", "touch_and_kinesthetics": "Warm spring breeze lifting dark hair off his collar", "smell": "Jasmine and coffee", "taste": "Dark roast"},
                    "triggered_memories": ["Asking Katarina on Forsyth porch whether she could ever stay without holding all the keys"],
                    "emotions": {"surface_emotion": "warm_easy_pride", "hidden_underlying_emotion": "quiet_gratitude"},
                    "needs": ["Share an unhurried spring week with Katarina free of every European ghost"],
                    "intentions": "Walk Katarina slowly home across Forsyth Park after Helena's bell rings.",
                    "internal_monologue": "She got kicked out of a budget vote by an antique dealer and looks happier than I have seen her in a century. Home really did win.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Lowcountry satisfaction watching Savannah honor Article Six to the minute.",
                    "whole_life_pressure": "Logging the clean March 27 spring review into Charleston's annual port newsletter.",
                    "sensory_perceptions": {"sight": "Helena closing the oak door behind Katarina and Gabriel on screen", "hearing": "Marcel arguing briskly with Margot over four book presses", "touch_and_kinesthetics": "Red audit pencil clicking cleanly onto her ledger", "smell": "Charleston harbor salt", "taste": "King Street coffee"},
                    "triggered_memories": ["Handing Helena the blue-ribboned audit seal beneath St. Vitus spires"],
                    "emotions": {"surface_emotion": "crisp_unsentimental_approval", "hidden_underlying_emotion": "genuine_respect_for_honest_governance"},
                    "needs": ["Stamp the clean spring review and print Charleston's April waterfront newsletter"],
                    "intentions": "Mail one plain unsealed copy of the clean annual audit newsletter to Savannah next week.",
                    "internal_monologue": "Well I will be damned: they actually walked right out onto the garden bench without one sideways glance. Put a clean stamp on Bull Street and let those folks buy their four presses.",
                    "offscreen_activity": "Completes Charleston's live oversight of the First Spring Custodianship Review beside Commissioner Eleanor Rutledge and approves publication of the clean annual port bulletin.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_317_script},
        "player_handoff": {
            "active_dilemma": "The inaugural Three-City Spring Custodianship Review passed smoothly with Article Six honored to the letter; six days later on a bright April Friday morning, Frau Ingrid Steiner stops by Forsyth Parlor before her Vienna flight alongside Raymond Cleary carrying European and Charleston mail.",
            "prompt": "Open your unlocked Forsyth Square front door to April sunshine, Ingrid Steiner, Lukas, and Raymond Cleary?",
        },
    }

    # =========================================================================
    # BEAT 318: Blank Linen and a Paris Postcard
    # =========================================================================
    move_318 = (
        "Advancing six days into blooming April spring on Friday morning, April 2, 2027 at "
        "10:20 AM EDT inside our sunlit Forsyth Square parlor beside Beat 64's permanently bolted "
        "brass threshold screws and Camille's hand-forged iron magnolia token, I swing the oak "
        "front door open openly under my sole true legal name to welcome Frau Ingrid Steiner "
        "and Lukas Steiner ahead of Ingrid's Sunday flight home to Vienna, alongside Raymond "
        "Cleary carrying our morning mail. Accepting Ingrid's hand-stitched farewell gift with "
        "unmasked gratitude, I smile dryly as Raymond hands over both a crisp Paris postcard "
        "from censured Celeste and Charleston's unsealed annual waterfront bulletin bearing "
        "Harriet Hollis's clean audit stamp."
    )

    beat_318_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - APRIL MORNING (FRIDAY, APR 2, 2027 - 10:20 AM EDT)\n\n"
        "Warm April light pours over Beat 64's bolted brass threshold screws and Camille's forged "
        "iron magnolia token. Uncompelled Frau Ingrid Steiner sets a crisp linen-bound blank "
        "journal sewn with waxed hemp straight onto the rosewood table beside Gabriel's coffee "
        "pot, nudging Lukas Steiner's shirt collar straight without even looking.\n\n"
        "INGRID\n"
        "Zero shipping manifests inside it, Frau Petrova, zero 1712 footnotes, and zero Austrian "
        "bank debts! "
        + sc(
            "W",
            "object",
            "obj_ingrid_blank_linen_journal",
            50,
            {
                "spatial_location": "forsyth_parlor_table",
                "physical_condition": "freshly_sewn_blank_linen_house_journal_with_waxed_hemp_stitch",
                "ownership_possession": "gifted_by_uncompelled_ingrid_steiner_to_katarina_petrova",
            },
            "Frau Ingrid Steiner gifted Katarina a freshly bound blank linen house journal before returning to Vienna",
        )
        + "Just two hundred clean rag pages stitched in my Josefstadt hemp knot so you and "
        "Monsieur Gabriel can write down ordinary days instead of European lawsuits! And Lukas, "
        "do not roll your eyes; promise Frau Petrova you will eat proper soup once my Sunday "
        "plane lifts for Vienna!\n\n"
        "LUKAS STEINER\n"
        "Proper soup twice a week, Mutti, sworn on Chatham County record! And thank you both "
        "for turning a revoked Austrian passport into the best winter of my life. We will see "
        "you right on your porch tomorrow evening before six o'clock bells for Mutti's send-off!\n\n"
        "Raymond Cleary steps lightly across the bolted brass sill, tipping his straw spring "
        "hat cleanly as he sets two crisp pieces of morning mail beside Ingrid's blank journal.\n\n"
        "RAYMOND\n"
        "Bright April mail, Miss Katarina and Mister Gabriel, delivered straight through your "
        "front door in daylight where honest post belongs! First up, stamped Rue de la Paix, "
        "Paris: one remarkably crisp French postcard from Madame Celeste!\n\n"
        "Gabriel lifts the heavy cream Paris postcard, reading Celeste's sharp fountain-pen "
        "slant aloud with a dry, warm grin.\n\n"
        "GABRIEL\n"
        "Listen to this: 'Paris bank vaults spotless, Zurich behaving itself, six hundred and "
        "nine days remaining on my Beat One-Twenty Enforcement Censure without a single favor "
        "asked. Do try not to bore yourselves to death in Georgia sunshine. C. de Montclair.' "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "warm_spring_savannah_ease -> luminous_april_domestic_peace",
            },
            "Katarina received Ingrid's blank linen journal, Celeste's dry Paris postcard, and Harriet's clean Charleston audit bulletin",
        )
        + "Four hundred twenty years old and she counts her censure days down to the exact morning.\n\n"
        "RAYMOND\n"
        "And item two, completely unsealed from East Bay Street: Charleston's First Spring "
        "Port Safety Bulletin! New pilings finished down King Street Wharf, and right along the "
        "bottom margin sits Miss Harriet Hollis's crisp brass audit stamp: 'Savannah and New "
        "Orleans Crafts Trust - Audited Clean, Square on the Books.'\n\n"
        "INGRID\n"
        "Clean books, clean linen pages, and not a single shadow standing on your brick walk. "
        "Come, Lukas, let us leave these two their quiet Friday afternoon; tomorrow at five-thirty "
        "the whole Savannah crowd climbs these steps for my last Georgia twilight!"
    )

    beat_318 = {
        "turn_metadata": {
            "beat_id": 318,
            "scene_title": "Blank Linen and a Paris Postcard",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2027-04-02T14:20:00Z",
            "in_world_day_label": "Friday, Apr 2, 2027 - 10:20 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "5 days 23 hours 20 minutes",
            "calendar_check": "Advances monotonically +5d23h20m from Beat 317 (2027-03-27T15:00:00Z) to Fri Apr 2, 2027 10:20 AM EDT.",
            "why_cut_here": "Pays off Ingrid Steiner's Vienna departure with a poignant blank linen journal, confirms Celeste's exact Beat 120 censure countdown (609 days remaining to Dec 3, 2028) and Harriet Hollis's unbought Charleston audit stamp, and clears Friday night for Katarina and Gabriel's final unhurried night together.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ingrid wants to give Katarina blank pages for a real life before leaving Savannah; Celeste and Harriet send crisp, in-character proof that every boundary and cost endured.",
                    "what_if_they_fail": "Europe and Charleston's permanent consequences would fade offscreen.",
                    "why_now": "Friday morning on the eve of Ingrid's final Savannah Saturday twilight.",
                },
                "value_charge_flip": "ledgers_of_the_past: centuries_of_debts -> blank_linen_pages_for_living_days",
                "active_opposition_and_clock": "Zero active triggers; Celeste's exact 609-day censure countdown honors real enduring time.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Every single European, Gulf, and Charleston ledger is now settled in daylight, leaving only blank linen pages ahead. SHOULD: Step fully into an unhurried private life without needing a crisis to feel alive.",
            "pressure_and_dilemma": "Learning to inhabit complete peace and unmasked intimacy with zero ticking clocks outside the shutters.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_ingrid_steiner": {
                    "knows": ["Her Sunday Vienna flight is packed and Lukas is settled happily in Georgia", "Tomorrow evening is her farewell twilight on Forsyth balcony"],
                    "falsely_believes": ["Nothing; she leaves Savannah thoroughly satisfied"],
                    "hides": ["Quiet hope that Katarina fills those blank pages with peaceful years"],
                    "must_not_know": ["Private intimate night ahead for Katarina and Gabriel"],
                },
                "npc_raymond_cleary": {
                    "knows": ["Celeste's Paris postcard and Harriet's clean Charleston bulletin arrived safely in daylight"],
                    "falsely_believes": ["Nothing; every mail pouch on Bull and Bay Street is spotless"],
                    "hides": ["Warm quiet amusement seeing how far Forsyth Square has come since November"],
                    "must_not_know": ["What Helena plans to leave on the front latch tomorrow morning"],
                },
            },
            "cause_and_effect": "Beat 317 lived Article Six peace -> Because Ingrid gifts blank linen pages and both Celeste and Harriet confirm enduring clean boundaries from afar, Katarina and Gabriel enter Friday night wholly unburdened -> Leads directly into Beat 319's unhurried consenting spring night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Giving Katarina an antique heirloom relic.",
                    "original_chosen_reaction": "Giving Katarina two hundred completely blank linen pages sewn in Josefstadt hemp so she can finally write ordinary days instead of lawsuits.",
                    "new_light_reframe": "Turns bookbinding craft into the cleanest emotional symbol of the entire finale.",
                    "voice_fingerprint_check": "Warm, brisk Viennese master-binder cadence.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Acting deferential like a hotel servant.",
                    "original_chosen_reaction": "Tipping his spring straw hat as an equal neighbor noting how good honest daylight mail feels across bolted brass screws.",
                    "new_light_reframe": "Pays off his Beat 6 -> Beat 64 -> Beat 318 arc completely.",
                    "voice_fingerprint_check": "Crisp, dignified Savannah gentleman ease.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, radiant stillness holding blank white rag paper with zero debts inked on it.",
                    "whole_life_pressure": "Unhurried April afternoon and night ahead with Gabriel before tomorrow's final twilight gathering.",
                    "sensory_perceptions": {"sight": "Crisp cream linen pages beside Celeste's Paris postcard and Harriet's brass stamp", "hearing": "Ingrid scolding Lukas gently down the brick steps", "touch_and_kinesthetics": "Warm waxed-hemp spine beneath her Beat 59 scarred palm", "smell": "Fresh rag paper, spring jasmine, and coffee", "taste": "Clean spring air"},
                    "triggered_memories": ["Pulling forged passports from under loose gallery floorboards in Beat 33"],
                    "emotions": {"surface_emotion": "luminous_unhurried_warmth", "hidden_underlying_emotion": "deep_quiet_wonder_at_peace"},
                    "needs": ["Spend an unhurried, wholly unguarded night with Gabriel in Forsyth Gallery"],
                    "intentions": "Set Ingrid's blank journal beside the 1919 letter upstairs and close the parlor door on the afternoon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Warm amusement over Celeste's exact 609-day censure count and deep love for Katarina.",
                    "whole_life_pressure": "Zero clocks on the wall; open spring night ahead upstairs in Forsyth Gallery.",
                    "sensory_perceptions": {"sight": "April sunlight pouring across Beat 64's bolted brass sill and Camille's iron magnolia", "hearing": "Raymond's easy laugh fading down Forsyth walk", "touch_and_kinesthetics": "Smooth cream postcard edge between thumb and forefinger", "smell": "Jasmine drifting through open front glass", "taste": "Dark roast"},
                    "triggered_memories": ["Holding his unburned 1919 New Orleans letter for a century wondering if she would ever stay"],
                    "emotions": {"surface_emotion": "warm_amused_tenderness", "hidden_underlying_emotion": "deep_unshadowed_devotion"},
                    "needs": ["Hold Katarina through an entire unhurried April night with zero wars waiting at dawn"],
                    "intentions": "Carry Ingrid's blank journal upstairs with Katarina tonight.",
                    "internal_monologue": "Six hundred and nine days left on Celeste's censure, Harriet stamping us square on the books, and two hundred blank pages from Vienna. Tonight, for the first time in five months, nobody knocks at sunrise.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Deep maternal and craftswoman peace ready to fly home to Vienna Sunday.",
                    "whole_life_pressure": "Packing her Josefstadt tools cleanly before tomorrow's farewell cider toast.",
                    "sensory_perceptions": {"sight": "Katarina resting her scarred palm gently over the blank linen cover", "hearing": "Lukas promising proper soup twice a week", "touch_and_kinesthetics": "Warm Georgia April sun on her shoulders", "smell": "Blooming azaleas and coffee", "taste": "Clean air"},
                    "triggered_memories": ["Opening her snowy door on Josefstädter Strasse in Beat 97"],
                    "emotions": {"surface_emotion": "brisk_affectionate_closure", "hidden_underlying_emotion": "deep_quiet_blessing"},
                    "needs": ["Enjoy tomorrow's final twilight on Forsyth Square with the whole circle"],
                    "intentions": "Walk back to Whitaker Street with Lukas for a quiet Friday lunch.",
                    "internal_monologue": "She looked at those blank pages as if nobody had ever handed her a future without a clause attached. Good. Let her fill them slowly.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Proud contentment seeing Forsyth Square completely at peace.",
                    "whole_life_pressure": "Helping Marcel carry fresh cider jugs and Bill Evans records over tomorrow at five-thirty.",
                    "sensory_perceptions": {"sight": "Camille's iron magnolia gleaming beside his two solid brass screws", "hearing": "Gabriel reading Celeste's sharp Paris lines aloud", "touch_and_kinesthetics": "Light straw spring hat brim in his hand", "smell": "Yellow jasmine along the brick steps", "taste": "Clean air"},
                    "triggered_memories": ["Tightening those two brass screws with Marcel on Beat 64 twilight"],
                    "emotions": {"surface_emotion": "warm_neighborly_ease", "hidden_underlying_emotion": "quiet_gratitude"},
                    "needs": ["Bring fresh cider and glasses up tomorrow at five-thirty"],
                    "intentions": "Head back to Bull Street archive and let Katarina and Gabriel enjoy their quiet Friday.",
                    "internal_monologue": "A postcard from Paris, a clean stamp from Charleston, and zero blue carbons anywhere near that brass plate. Best mail route in Georgia.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Creative flow finishing a spring gilt frame with Devon and Priya on Bull Street.",
                    "whole_life_pressure": "Cutting fresh yellow jasmine off her courtyard trellis tomorrow morning to leave at Katarina and Gabriel's latch.",
                    "sensory_perceptions": {"sight": "Bright spring sun across her restoration workbench", "hearing": "Apprentices chatting easily over brushes", "touch_and_kinesthetics": "Familiar sapphire brooch warm on linen", "smell": "Yellow jasmine and pine varnish", "taste": "Iced vervain"},
                    "triggered_memories": ["Walking up Forsyth steps in Beat 64 carrying her own brooch and vervain tin"],
                    "emotions": {"surface_emotion": "serene_creative_joy", "hidden_underlying_emotion": "deep_chosen_family_love"},
                    "needs": ["Drop fresh yellow jasmine at Forsyth Square tomorrow dawn and join everyone for six o'clock bells"],
                    "intentions": "Leave spring jasmine beside their unlocked front latch at sunrise Saturday.",
                    "internal_monologue": "Devon nailed the gesso bevel on the first pass today. Tomorrow morning I will leave fresh yellow jasmine by Katarina's door before six o'clock bells bring the whole house together for Ingrid's last night.",
                    "offscreen_activity": "Guides her Bull Street apprentices in bright April light and plans tomorrow morning's fresh spring jasmine gift for Forsyth Square.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_318_script},
        "player_handoff": {
            "active_dilemma": "With Ingrid's blank linen journal resting beside the redeemed 1919 letter upstairs and zero clocks, warrants, or European trains waiting beyond the shutters, Friday night settles warm and unhurried over Forsyth Gallery.",
            "prompt": "Step upstairs into jasmine-scented spring night beside Gabriel with zero walls left between you?",
        },
    }

    # =========================================================================
    # BEAT 319: An Unhurried Night Without Clocks
    # =========================================================================
    move_319 = (
        "Advancing twelve hours and ten minutes to warm Friday spring night, April 2, 2027 at "
        "10:30 PM EDT inside our shutter-cracked Forsyth Square upstairs gallery where jasmine "
        "breeze drifts softly over Ingrid's blank linen journal, the redeemed October 1919 letter, "
        "our solid brass house key, and Gabriel's closed Beat 1 silver pocket watch, I step "
        "unhurriedly into Gabriel's arms with zero clocks, zero aliases, and zero European "
        "summons waiting beyond sunrise. Guiding his warm palms beneath my silk collar as slow "
        "kisses trace jaw, throat, collarbone, and parted lips across our matching Beat 59, "
        "Beat 119, and pale-pink Beat 182 scars in deep consenting adult parity and shared "
        "breath, I let the night close in a crisp HBO fade-to-black straight into golden "
        "Saturday morning, April 3, 2027 at 8:15 AM EDT over black chicory coffee and a fresh "
        "sprig of yellow spring jasmine left by Helena at our front latch."
    )

    beat_319_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - SPRING NIGHT (FRIDAY, APR 2, 2027 - 10:30 PM EDT)\n\n"
        "Jasmine breeze stirs moonlight across Ingrid's blank linen journal, the 1919 letter, "
        "our brass key, and Gabriel's closed Beat 1 watch as Gabriel slips dark silk off "
        "Katarina's shoulders.\n\n"
        "GABRIEL\n"
        "Listen to Forsyth Square tonight, Katarina. Not one diplomatic phone humming on oak, "
        "not one morning train ticket folded inside a wool coat, and two hundred blank linen "
        "pages waiting on our desk with zero ink owed to Europe. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "easy_content_spring_parity -> radiant_unhurried_homecoming_devotion",
            },
            "Gabriel met Katarina in unhurried, wholly unarmored adult closeness with zero clocks left anywhere on earth",
        )
        + "Come flush into my reach while the jasmine wind moves through those shutters, love. "
        "Let my lips linger slow along your jaw and down the warm line of your throat, kissing "
        "gently across the hollow above your collarbone while my palms glide warm down your "
        "waist, spine, and hips beneath unbuttoned silk. Easy over your knitted Beat One-Nineteen "
        "left ribs and your pale-pink Bayou forearm; rest your Beat Fifty-Nine scarred left palm "
        "right over my silver rib line and feel how quiet your breath turns against my parted "
        "mouth when zero clocks wait past dawn.\n\n"
        "Slow kisses deepen in moonlight, warm hands caressing unhurried in equal adult closeness.\n\n"
        "GABRIEL\n"
        "Every single scar honest in moonlight, zero velvet armor, zero fire escapes left "
        "anywhere in our world, Katarina Petrova. Stay right here warm against my mouth until "
        "April sunrise finds our window.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - SPRING MORNING (SATURDAY, APR 3, 2027 - 8:15 AM EDT)\n\n"
        "April sun stripes two chicory mugs beside a sprig of yellow spring jasmine atop "
        "Gabriel's closed silver pocket watch. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "luminous_april_domestic_peace -> whole_unmasked_homecoming_serenity",
            },
            "Katarina woke beside Gabriel in golden April sunlight with zero clocks and Helena's spring jasmine on oak",
        )
        + "\n\nGABRIEL\n"
        "Morning, love. Coffee is dark, zero bells rang before eight-fifteen, and Helena already "
        "slipped fresh spring jasmine from Bull Street right through our unlocked front latch "
        "with one penciled note: 'Five-thirty sharp on your porch for Ingrid's send-off, Bill "
        "Evans packed, Camille live from New Orleans at six.' Look how quiet this old room gets "
        "when neither of us has to watch a harbor clock anymore. Drink slow in the sunlight "
        "beside me, Katarina; tonight six twilight bells finish the whole circle where we began."
    )

    beat_319 = {
        "turn_metadata": {
            "beat_id": 319,
            "scene_title": "An Unhurried Night Without Clocks",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2027-04-03T12:15:00Z",
            "in_world_day_label": "Saturday, Apr 3, 2027 - 8:15 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 55 minutes",
            "calendar_check": "Advances monotonically +12h10m to Fri Apr 2 10:30 PM EDT, fades cleanly across night into Sat Apr 3, 2027 8:15 AM EDT (+21h55m total from Beat 318).",
            "why_cut_here": "Delivers the final unhurried consenting adult night between Katarina and Gabriel (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black) completely free of clocks or crisis, waking to Helena's sprig of spring yellow jasmine for Beat 320's Series Finale curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel meet in complete unguarded parity without a single clock, border, or looming trial between them.",
                    "what_if_they_fail": "Their five-season love story would remain defined only by eve-of-battle adrenaline.",
                    "why_now": "First truly unburdened April night at home before tomorrow twilight's full-circle curtain.",
                },
                "value_charge_flip": "intimacy_context: stolen_hours_before_trials -> permanent_unhurried_spring_home",
                "active_opposition_and_clock": "Zero active triggers anywhere on earth; peaceful domestic anticipation of six o'clock twilight bells.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: For the first time in five centuries, desire carries zero urgency of flight or dawn battle. SHOULD: Inhabit quiet, unarmored spring closeness as two equals wholly at home.",
            "pressure_and_dilemma": "Zero external crucible; pure earned emotional stillness before the final curtain.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Every active trigger across five seasons is permanently retired", "Helena left spring yellow jasmine at the front latch for tonight's six o'clock bells"],
                    "falsely_believes": ["Nothing; every ghost from 1712, 1790, 1919, and 1986 stands answered"],
                    "hides": ["Nothing; completely unshielded beside Katarina"],
                    "must_not_know": ["Nothing outside ordinary porch surprises"],
                },
            },
            "cause_and_effect": "Beat 318 Ingrid's blank linen journal & settled mail -> Because zero clocks wait past sunrise, Katarina and Gabriel share their first truly unhurried night in Forsyth Gallery -> Wakes to Helena's yellow spring jasmine setting up Beat 320's Grand Series Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Delivering melodramatic vows of eternal destiny.",
                    "original_chosen_reaction": "Noticing the silence of zero diplomatic phones, honoring all three permanent scars gently, and waking to Helena's fresh spring jasmine beside black coffee.",
                    "new_light_reframe": "Grounds five centuries of love in concrete Savannah domestic warmth.",
                    "voice_fingerprint_check": "Low, tender, grounded Southern-European voice.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete five-century survival tension dissolved into warm April ease.",
                    "whole_life_pressure": "Unhurried Saturday leading up to five-thirty porch gathering and six o'clock twilight bells.",
                    "sensory_perceptions": {"sight": "Yellow spring jasmine resting atop Gabriel's closed Beat 1 silver pocket watch", "hearing": "Morning mockingbirds across blooming Forsyth Park", "touch_and_kinesthetics": "Warm linen sheets and sunlight across her healed forearm scar", "smell": "Yellow jasmine and dark chicory coffee", "taste": "Warm black coffee"},
                    "triggered_memories": ["Their very first rain-lashed gallery night in Beat 14 when midnight bridges locked outside"],
                    "emotions": {"surface_emotion": "radiant_unhurried_calm", "hidden_underlying_emotion": "whole_unmasked_belonging"},
                    "needs": ["Welcome Savannah's entire uncompelled chosen circle tonight and step out onto Forsyth Balcony for six twilight bells"],
                    "intentions": "Savor this golden April day with Gabriel before six o'clock twilight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet awe at having a real sunlit morning with zero storms on the horizon.",
                    "whole_life_pressure": "Setting out neat rye glasses and cider pitchers for five-thirty.",
                    "sensory_perceptions": {"sight": "Sunlight warming Katarina's unarmored smile beside the open shutters", "hearing": "Soft streetcars distant down Drayton Street", "touch_and_kinesthetics": "Smooth brass lid of his Beat 1 silver pocket watch beside the jasmine sprig", "smell": "Fresh yellow jasmine and chicory", "taste": "Black coffee"},
                    "triggered_memories": ["Refusing her glass of rye on Forsyth Balcony five months ago in Beat 1"],
                    "emotions": {"surface_emotion": "tender_unhurried_joy", "hidden_underlying_emotion": "complete_peace"},
                    "needs": ["Pour two neat glasses of rye on the open balcony at five fifty-five as six twilight bells ring"],
                    "intentions": "Spend the sunny afternoon with Katarina and host Ingrid's farewell twilight.",
                    "internal_monologue": "No sirens on Bourbon Street, no fire on King Street, no snow on Charles Bridge. Just April sun, Helena's jasmine on our watch, and Katarina Petrova wholly at home.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Joyful anticipation bringing the whole circle together on Forsyth Square tonight.",
                    "whole_life_pressure": "Packing spiced spring punch, picking up Ingrid and Lukas, and checking New Orleans's speaker link with Camille.",
                    "sensory_perceptions": {"sight": "Morning sun gleaming off her Beat 1 sapphire brooch as she locks Bull Street", "hearing": "Marcel laughing down the sidewalk holding two fresh Bill Evans records", "touch_and_kinesthetics": "Cool glass cider pitcher in her tote", "smell": "Spring jasmine along Forsyth Park", "taste": "Iced vervain"},
                    "triggered_memories": ["Catching Katarina behind Marcel's Coltrane curtain five months ago"],
                    "emotions": {"surface_emotion": "bright_festive_warmth", "hidden_underlying_emotion": "deep_chosen_family_pride"},
                    "needs": ["Bring everyone up Forsyth steps at five-thirty and share one brief balcony toast before six bells"],
                    "intentions": "Walk up Forsyth Square at five-thirty sharp with Savannah's entire uncompelled circle.",
                    "internal_monologue": "Five months ago she wore my stolen brooch on that balcony rail. Tonight I am leaving fresh jasmine beside Gabriel's watch and raising a glass to two people who earned every inch of this porch.",
                    "offscreen_activity": "Gathers Marcel, Margot, Arthur, Owen, Raymond, Lukas, Frau Ingrid Steiner, and Magistrate Beatrice Moreau to walk up Forsyth Square at 5:30 PM EDT.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_319_script},
        "player_handoff": {
            "active_dilemma": "Golden Saturday twilight arrives over blooming Forsyth Square; behind open French doors your entire uncompelled chosen circle gathers to Bill Evans piano, zero clocks remain anywhere on earth, and six twilight church bells are about to strike.",
            "prompt": "Step onto Forsyth Square's open wrought-iron balcony beside Gabriel and Helena for the final curtain?",
        },
    }

    # =========================================================================
    # BEAT 320: Six Bells, Open Balcony (GRAND SERIES FINALE CURTAIN!)
    # =========================================================================
    move_320 = (
        "Advancing nine hours and forty minutes to warm April twilight on Saturday, April 3, 2027 "
        "at 5:55 PM EDT (4:55 PM CDT), exactly five months after Friday night in Beat One began "
        "on this wrought-iron rail, I step through the open French doors onto Forsyth Square's "
        "sun-warmed balcony under my sole true legal name, Katarina Petrova. Behind us in the "
        "amber parlor, soft Bill Evans piano floats over our entire uncompelled chosen circle "
        "(Marcel, Margot, Arthur, Owen, Raymond, Lukas, Frau Ingrid Steiner on her final Georgia "
        "evening, Magistrate Beatrice Moreau, and Camille laughing live on speaker from New "
        "Orleans) beside Beat 64's bolted brass sill, Camille's iron magnolia token, Ingrid's "
        "blank linen journal, and zero diplomatic folders left on oak. Setting my Beat 59 "
        "left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars honestly into "
        "golden dusk beside Gabriel's closed Beat 1 silver pocket watch and Helena's sprig of "
        "spring yellow jasmine, I raise my neat glass of rye beside Helena and Gabriel as "
        "Savannah's church bells ring six slow twilight strokes across blooming live oaks."
    )

    beat_320_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - SPRING TWILIGHT (SATURDAY, APR 3, 2027 - 5:55 PM EDT / 4:55 PM CDT)\n\n"
        "Blooming live oaks and Spanish moss sway warm above golden brick flagstones. Through "
        "wide-open French doors, soft Bill Evans piano drifts across a lantern-lit parlor where "
        "Marcel, Margot, Arthur, Owen, Raymond, Lukas, Frau Ingrid Steiner, and Magistrate "
        "Beatrice Moreau raise glasses beside Beat 64's bolted brass screws, Camille's forged "
        "iron magnolia token, Ingrid's blank linen journal, and an empty oak desk free of every "
        "sealed writ. On the warm iron rail rests Gabriel's closed Beat 1 silver pocket watch "
        "silent beside Helena's sprig of spring yellow jasmine.\n\n"
        "CAMILLE (V.O.)\n"
        "Four fifty-five spring sun over Bayou St. John, Savannah! Raising chicory cider from "
        "Adeline's permanent Gulf Sanctuary Annex to Frau Ingrid Steiner's Vienna flight, to "
        "every honest apprentice learning real craft, and to two immortals who gave away their "
        "keys and found a real porch!\n\n"
        "HELENA\n"
        "Five months to the week since you stepped onto this exact iron rail wearing my stolen "
        "sapphire brooch, Katarina Petrova. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "forsyth_balcony",
                "emotional": "grounded_chairwoman_vitality -> radiant_series_finale_fulfillment",
            },
            "Helena raised a full-circle spring twilight toast on Forsyth Balcony wearing her Beat 1 sapphire brooch",
        )
        + "Look at it now: my sapphire pin gleams on my own collar, Bull Street and Bayou St. "
        "John belong to living craft forever, Harriet Hollis's Charleston books stand square in "
        "daylight, Celeste serves her censure in Paris without a scratch on her pride, Jan "
        "Prochazka's name sits carved in Prague stone, and across three hundred twenty days not "
        "one innocent mortal paid for our survival with their free will. Enjoy your twilight "
        "bells, you two; I am going back inside before Marcel eats the last slice of Ingrid's "
        "apple strudel!\n\n"
        "Helena clinks crystal gently against both glasses and slips warmly inside to Bill Evans "
        "and parlor laughter. Savannah's church bells begin ringing six slow spring twilight "
        "strokes across blooming Forsyth Park.\n\n"
        "Gabriel does not touch his closed Beat 1 silver pocket watch resting silent beside "
        "Helena's yellow jasmine. Lifting two neat glasses of rye, he touches crystal softly "
        "against Katarina Petrova's glass as twilight gold catches the silver scar across her "
        "left palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            100,
            {
                "location": "forsyth_balcony",
                "emotional": "radiant_unhurried_homecoming_devotion -> permanent_daylight_home_series_complete",
            },
            "Gabriel lifted neat rye beside his silent Beat 1 pocket watch and Helena's spring jasmine as six twilight bells closed the five-season epic",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            100,
            {
                "location": "forsyth_balcony",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "whole_unmasked_homecoming_serenity -> permanent_unmasked_daylight_home_series_complete",
            },
            "Katarina Petrova closed the five-season epic wholly unmasked on Forsyth Balcony under her sole true legal name with zero aliases, zero hidden strings, and zero active triggers remaining",
        )
        + "\n\nGABRIEL\n"
        "Six o'clock over Forsyth Square, Katarina Petrova. On night one you handed me neat rye "
        "across this exact rail wearing another woman's pin and asked which of you I came to "
        "Savannah hoping to find, and I would not even touch the glass. Tonight my silver watch "
        "stays closed beside spring jasmine, zero aliases hide inside your coat, zero hidden "
        "strings hold a single soul behind those doors, and every clock across Europe and the "
        "Atlantic has finally gone quiet. Five centuries you outran the morning thinking velvet "
        "kept you safe; look what daylight built instead. Drink with me on our open balcony, "
        "love. You are home.\n\n"
        "A warm jasmine-scented April breeze lifts the open parlor curtains over soft Bill Evans "
        "piano and uncompelled laughter as the sixth twilight bell fades clear across blooming "
        "Savannah live oaks.\n\n"
        "FADE OUT."
    )

    beat_320 = {
        "turn_metadata": {
            "beat_id": 320,
            "scene_title": "Six Bells, Open Balcony",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2027-04-03T21:55:00Z",
            "in_world_day_label": "Saturday, Apr 3, 2027 - 5:55 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 40 minutes",
            "calendar_check": "Advances monotonically +9h40m from Beat 319 (2027-04-03T12:15:00Z) to Sat Apr 3, 2027 5:55 PM EDT (4:55 PM CDT). GRAND SERIES FINALE CURTAIN @ BEAT 320.",
            "why_cut_here": "Brings the entire five-season, 320-beat prestige-HBO epic full circle back to Beat 1's Forsyth Square wrought-iron balcony, echoing Beats 1, 64, 128, 192, and 256 with Gabriel's closed pocket watch silent beside Helena's yellow jasmine, Bill Evans drifting from an uncompelled parlor, zero active triggers remaining anywhere on earth, and six twilight bells fading over blooming Savannah live oaks.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim complete unmasked belonging in daylight beside the chosen family they freed rather than controlled.",
                    "what_if_they_fail": "Five centuries of exile would remain unfinished.",
                    "why_now": "Six o'clock spring twilight bells closing Ingrid's final Savannah evening and five full months since Beat 1.",
                },
                "value_charge_flip": "five_season_arc: stolen_brooch_and_velvet_alibi -> sole_true_name_and_permanent_daylight_home",
                "active_opposition_and_clock": "ZERO active triggers, zero warrants, zero hidden strings anywhere on earth; SERIES COMPLETE @ BEAT 320.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Zero masks, zero aliases, zero active triggers, and a living home that endures beyond its founders. SHOULD: Rest wholly unmasked in daylight beside the people who chose to stay free.",
            "pressure_and_dilemma": "Resolved forever: five centuries of survivalist control transformed into authentic human connection, honest craft, and unmasked love.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Every clock from Savannah, Vienna, New Orleans, Charleston, Rotterdam, Antwerp, Lake Geneva, and Prague stands permanently retired", "Katarina Petrova is wholly unmasked and permanently at home beside him"],
                    "falsely_believes": ["Nothing; complete five-season transparency achieved"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Nothing"],
                },
                "npc_helena": {
                    "knows": ["Savannah's Sovereign Eighth Chair, Bull Street, Camille's Gulf Annex, and the 18,000-oz Bi-River Endowment belong permanently to living rotating mortal boards"],
                    "falsely_believes": ["Nothing; every promise since Beat 1 stands honored"],
                    "hides": ["Nothing"],
                    "must_not_know": ["Nothing"],
                },
            },
            "cause_and_effect": "Beat 1 stolen sapphire brooch on Forsyth Balcony -> Through 320 beats of open daylight, honest scars, zero innocent mortals compelled, and signing away lifetime control -> Full-circle Beat 320 Grand Series Curtain: Six Bells, Open Balcony.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Staying on the balcony for a grand theatrical finale monologue.",
                    "original_chosen_reaction": "Giving a sharp, glowing full-circle toast and ducking cheerfully back inside before Marcel eats the last slice of Ingrid's apple strudel.",
                    "new_light_reframe": "Gives Katarina and Gabriel the exact two-person balcony frame where Beat 1 opened.",
                    "voice_fingerprint_check": "Warm, crisp, grounded Savannah sisterhood.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Forgetting Beat 1's rye and pocket watch.",
                    "original_chosen_reaction": "Leaving his Beat 1 silver pocket watch closed beside Helena's spring jasmine and answering Katarina's exact Beat 1 question with neat rye in twilight gold.",
                    "new_light_reframe": "Completes the five-season symmetry with unforgettable prestige-HBO resonance.",
                    "voice_fingerprint_check": "Quiet, earned, unmistakable Gabriel cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of running finally laid to rest in warm Savannah spring dusk.",
                    "whole_life_pressure": "Two hundred blank linen pages waiting inside beside a parlor full of free friends.",
                    "sensory_perceptions": {"sight": "Gabriel's closed silver pocket watch resting silent beside yellow jasmine in amber dusk", "hearing": "Six slow church bells fading over Bill Evans piano and warm laughter", "touch_and_kinesthetics": "Warm crystal rye glass steady in her Beat 59 scarred palm", "smell": "Blooming yellow jasmine, warm brick, and apple strudel", "taste": "Clean Kentucky rye"},
                    "triggered_memories": ["Stepping onto this exact balcony five months ago in Beat 1 wearing Helena's stolen brooch"],
                    "emotions": {"surface_emotion": "radiant_unmasked_stillness", "hidden_underlying_emotion": "permanent_homecoming_peace"},
                    "needs": ["Drink neat rye beside Gabriel under open sky as the sixth bell fades"],
                    "intentions": "Step back inside into ordinary, unmasked spring life whenever the bells finish.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete, unshadowed fulfillment after a hundred and seven years since 1919 and five unforgettable months since Beat 1.",
                    "whole_life_pressure": "Zero watches to check, zero ports to flee, warm parlor full of free friends behind them.",
                    "sensory_perceptions": {"sight": "Twilight gold catching Katarina's Beat 59 silver palm scar and unmasked eyes", "hearing": "Sixth bronze church bell drifting across blooming live oaks", "touch_and_kinesthetics": "Gentle clink of crystal rye glasses on warm April air", "smell": "Yellow jasmine and cedar", "taste": "Neat rye"},
                    "triggered_memories": ["Leaving her untouched rye glass on cold iron in Beat 1"],
                    "emotions": {"surface_emotion": "serene_unarmored_joy", "hidden_underlying_emotion": "whole_eternal_home"},
                    "needs": ["Raise neat rye to Katarina Petrova on their open balcony"],
                    "intentions": "Stay right beside her in daylight for every blank linen page to come.",
                    "internal_monologue": "Five months ago I stared at a stolen sapphire pin and refused her glass. Tonight my pocket watch lies silent beside spring jasmine, nobody's mind is bent, and Katarina Petrova is home.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant pride seeing Savannah's Eighth Chair, Bull Street, and her chosen family completely whole.",
                    "whole_life_pressure": "Rescue the last slice of Frau Ingrid Steiner's apple strudel from Marcel before six-oh-five.",
                    "sensory_perceptions": {"sight": "Katarina and Gabriel framed in April lantern light on the open balcony", "hearing": "Camille laughing warm over the parlor speaker", "touch_and_kinesthetics": "Her own Beat 1 sapphire brooch gleaming steady on her collar", "smell": "Warm strudel and jasmine", "taste": "Spiced spring cider"},
                    "triggered_memories": ["Telling Katarina on Beat 61 she was always welcome through the front door under her own name"],
                    "emotions": {"surface_emotion": "bright_warm_fulfillment", "hidden_underlying_emotion": "deep_love_for_chosen_family"},
                    "needs": ["Give Katarina and Gabriel their quiet balcony moment and celebrate Ingrid's final evening inside"],
                    "intentions": "Slip back inside to Marcel, Margot, Ingrid, Lukas, Arthur, Owen, Raymond, and Beatrice.",
                    "internal_monologue": "Look at them out there with six bells ringing over Forsyth Park and not a single mask left on either face. Now let me save Ingrid's strudel before Marcel finishes the whole tray.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp, proud Parisian equilibrium serving out her Beat 120 censure cleanly by choice.",
                    "whole_life_pressure": "Late Saturday night in Paris; 1919 Merchant Bank vaults spotless and Geneva parliamentary floor respectful.",
                    "sensory_perceptions": {"sight": "Moonlight over Rue de la Paix stone balconies", "hearing": "Midnight chimes across Paris", "touch_and_kinesthetics": "Plain charcoal wool cuff resting calm beside her fountain pen", "smell": "Spring rain on Paris slate", "taste": "Dry Bordeaux"},
                    "triggered_memories": ["Standing beside Katarina on Prague stone swearing 1712 under open oath"],
                    "emotions": {"surface_emotion": "razor_parisian_serenity", "hidden_underlying_emotion": "quiet_pride_in_earned_equals"},
                    "needs": ["Serve out her remaining Beat 120 censure days cleanly and keep Europe's ledgers honest"],
                    "intentions": "Raise one quiet glass of dry Bordeaux toward Savannah across the Atlantic.",
                    "internal_monologue": "Six o'clock twilight in Georgia right now, and I wager they are all drinking cheap cider over Bill Evans while Katarina actually stays put on a porch. Bravo, Katarina Petrova.",
                    "offscreen_activity": "Raises a solitary glass of dry Bordeaux in her sunlit-by-day, moonlit-by-night Paris salon with her Beat 120 censure intact and her 1919 Merchant Bank permanently free.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_320_script},
        "player_handoff": {
            "active_dilemma": "SERIES COMPLETE @ BEAT 320. All five seasons, eight cities, and every single active trigger have reached complete, permanent resolution with zero innocent mortals compelled and zero active clocks remaining.",
            "prompt": "Magnolia Vault: The Velvet Alibi (Beats 1-320) is complete.",
        },
    }

    return [
        (move_317, beat_317),
        (move_318, beat_318),
        (move_319, beat_319),
        (move_320, beat_320),
    ]


def build_chunk_22_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 5 Act IV GRAND SERIES FINALE beats (Beats 305-320)."""
    return (
        _build_beats_305_to_308()
        + _build_beats_309_to_312()
        + _build_beats_313_to_316()
        + _build_beats_317_to_320()
    )


def _append_custom_chunk22_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Preserve all prior curated multi-hop QA items and append 10 grand Beat 1->320
    Series Finale curated multi-hop QA items covering the complete five-season tapestry."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                existing.append(json.loads(ln))

    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk22_items = [
        {
            "category": "series_finale_all_three_triggers_retired_zero_active_at_320",
            "target_entity": "trg_s5_prague_1712_founding_charter_appeal",
            "evidence_beats": [252, 296, 301, 305, 306, 309, 310, 312, 320],
            "question": (
                "Trace the exact retirement of all three remaining Season 5 triggers inside Great "
                "Vladislav Hall on Saturday, March 20, 2027 (Beats 305-312), confirming that ZERO "
                "active triggers remain anywhere in the world at Beat 320."
            ),
            "ground_truth": {
                "trigger_1_vladislav_compact": "trg_s5_vladislav_1712_quorum_continuity_compact retired cleanly to expired at Beat 306 (Sat Mar 20, 9:42 AM CET, 3 minutes ahead of the 360h / 9:45 AM cutoff) after Klara Dvorakova's dawn electrician log and Alois Gruber's Exception One enforcement led Bernese engineers to sever and lead-seal Barta's unauthorized east-pillar Alpine splice (Beat 305).",
                "trigger_2_barta_echo": "trg_s5_barta_1712_continuity_audit_echo fired live at Beat 309 (10:56 AM CET) when culpable 410yo Ondrej Barta moved to bar Charleston's audit and reached for his secondary under-desk Alpine bypass switch; after Barta confessed his 1712 forty-ducat Prochazka kickback and exposed the splice before Kral & Cerny tripped Exception One, Gabriel, Helena, and censured Celeste laid Dvorakova's certified 1712 Exchequer Fee Receipt beside original brass-bound 1712 Annex Four and spoke Exception Two ('Prochazka, 1712, No Chains on Honest Craft'), dissolving it permanently to expired at Beat 310 (11:10 AM CET).",
                "trigger_3_prague_appeal": "trg_s5_prague_1712_founding_charter_appeal retired cleanly to expired at Beat 312 (12:35 PM CET, nearly 2 hours ahead of the 1440h cutoff) upon Great Vladislav Hall's unanimous seven-seal ratification of Perpetual Non-Dynastic Craft Succession, leaving ZERO active triggers at Beat 320.",
            },
        },
        {
            "category": "series_finale_prochazka_1712_vindication_and_old_town_stone_20_314",
            "target_entity": "pc_katarina",
            "evidence_beats": [20, 23, 60, 287, 290, 293, 299, 309, 310, 312, 314],
            "question": (
                "Trace the complete 315-year Prague 1712 redemption arc from Season 1 through the "
                "Series Finale (Beats 20-314): what actually happened in 1712, how did Barta's "
                "confession and Kolarova's wax authentication vindicate Katarina, and how did "
                "Prague permanently honor Master Glass-Gilder Jan Prochazka?"
            ),
            "ground_truth": {
                "1712_truth_and_bribe": "In 1712 Katarina Petrova broke Hradcany's registry seal not out of greed, but to burn a three-generation blood-bond servitude warrant enslaving Master Glass-Gilder Jan Prochazka's mortal guild family (disclosed in Beats 287, 290, 293). At Beat 309, Procurator Ondrej Barta confessed live that he pocketed 40 Bohemian gold ducats in covert gilding kickbacks to co-draft that warrant, independently authenticated in Beat 310 by wholly uncompelled Klara Dvorakova's vault recovery and Arch-Notary Milada Kolarova matching the 1712 Exchequer treasury stamp to her own wax book.",
                "public_stone_honor": "In Beat 312 Prague's 1712 Founding College unanimously expunged the servitude warrant as corrupt extortion and ordered Jan Prochazka's name carved in public honor; on Sunday March 21 (Beat 314), Katarina stood in bright Old Town Square sunlight beside the freshly chiseled limestone plaque 'MISTR JAN PROCHAZKA, 1712 - HONEST CRAFT UNBOUND' while keeping Vaclav Novotny's Celetna Street bindery undisturbed.",
            },
        },
        {
            "category": "series_finale_unbought_harriet_hollis_complete_arc_194_318",
            "target_entity": "npc_harriet_hollis",
            "evidence_beats": [194, 200, 203, 238, 251, 261, 274, 298, 302, 307, 313, 317, 318],
            "question": (
                "Synthesize wholly unbought Harriet Hollis's complete multi-season arc across "
                "Charleston, Savannah, and Prague (Beats 194-318), explaining how she dismantled "
                "Barta and Kral's unaging-photograph ambush in Beat 307 and preserved her exact "
                "boundary ('square on the books, not friends') through the finale."
            ),
            "ground_truth": {
                "photograph_ambush_dismantled": "After tearing Willem van Dijk's $140,000 hush-money waiver in half (Beat 238), winning $1,230,000 for Charleston's Dockworkers' Marine Safety Fund (Beat 251), authoring Article Six's executive bar (Beat 274), and flying to Prague on Charleston's own municipal voucher while refusing Alois Gruber's Vienna hotel suite (Beats 298 & 302), Harriet confronted Barta and Kral's enlarged 1919/1986/2027 photographs of Katarina in Beat 307 by calmly pouring King Street coffee into her thermos cap and declaring that Charleston audits Article Six executive ledgers and public craft deeds, not fairy tales or birthday cakes.",
                "enduring_boundary": "In Carolinum Courtyard (Beat 313) Harriet handed Helena and Camille Charleston's first clean annual civic audit seal while refusing hugs ('Square on the books, not friends'), verified Article Six live during March 27's inaugural spring review (Beat 317), and stamped April's unsealed Charleston Port Safety Bulletin clean (Beat 318).",
            },
        },
        {
            "category": "series_finale_celeste_five_season_arc_and_intact_beat_120_censure",
            "target_entity": "npc_celeste",
            "evidence_beats": [6, 29, 39, 113, 120, 174, 186, 221, 252, 293, 310, 312, 314, 318],
            "question": (
                "Verify Celeste de Montclair's permanent five-season character arc and confirm "
                "whether her Beat 120 Two-Year Enforcement Censure was ever pardoned early across "
                "Beats 120-320."
            ),
            "ground_truth": {
                "censure_never_pardoned": "Celeste's Beat 120 Two-Year Enforcement Censure (signed Dec 3, 2026 in Vienna, running through Dec 3, 2028) was NEVER pardoned or shortened. She explicitly declined Zurich's early remission offers TWICE, first at Lake Geneva (Beat 252) and again inside Great Vladislav Hall after the unanimous verdict (Beat 312), preserving her un-signeted lapel by choice.",
                "paris_bank_and_finale": "Her restored 1919 Paris Merchant Bank stands permanently inviolate; she co-delivered Exception Two dissolving Ondrej Barta (Beat 310), departed Old Town Square for Paris as Katarina's sharpest equal (Beat 314), and sent a crisp April postcard from Rue de la Paix (Beat 318) dryly noting 'six hundred and nine days remaining on my Beat One-Twenty Enforcement Censure without a single favor asked.'",
            },
        },
        {
            "category": "series_finale_alois_gruber_unbent_habsburg_arc_63_313",
            "target_entity": "npc_alois_gruber",
            "evidence_beats": [63, 100, 120, 183, 184, 232, 251, 258, 281, 291, 305, 311, 313],
            "question": (
                "Trace Director Alois Gruber's complete arc from Season 2 antagonist to Season 5 "
                "Neutral Constitutional Observer (Beats 63-313), summarizing his Beat 311 closing "
                "reflection inside Great Vladislav Hall and his Beat 313 departure."
            ),
            "ground_truth": {
                "unsentimental_closing_reflection": "In Beat 311, completely unbent and rejecting repentance or Georgia sermons, Gruber audited both sides of Europe's five-season ledger: locked blood-oath dynasties rotted behind closed doors into forged 1714 dies, 1848 dummy swaps, 40-ducat kickbacks, and under-pillar splices, whereas transparent divided-key rotating craft institutions (backed by unbought Harriet Hollis, Ingrid Steiner, Vaclav Novotny, censured Celeste, and Katarina's wet-ink Sunset Clause) outlive kings and immortals alike.",
                "unbent_departure": "In Beat 313 Gruber departed Carolinum Courtyard for the six o'clock Vienna express with regal Habsburg composure intact, noting Haus Bruckner adjusts cleanly to Open Multi-Port Parity and warning dryly that Vienna still reads spreadsheets if Savannah's boards grow sloppy in eighty years.",
            },
        },
        {
            "category": "series_finale_kral_permanent_remand_and_hardline_collapse_56_312",
            "target_entity": "npc_ludvik_kral",
            "evidence_beats": [56, 57, 60, 111, 119, 252, 289, 304, 307, 308, 309, 310, 312],
            "question": (
                "Trace impeached Ludvik Kral's complete five-season downfall from Tybee Island to "
                "Great Vladislav Hall (Beats 56-312), including how his final personal strike "
                "backfired and how Bern silenced his Alpine channel permanently."
            ),
            "ground_truth": {
                "final_personal_strike_and_silencing": "Impeached at Tybee (Beat 60) and double-shackled after lunging at Helena in Vienna (Beat 119), Kral launched his 60-day 1712 appeal from deep Alpine iron (Beat 252) and gained controlled March 20 video (Beat 289). When Harriet dismantled his photograph ambush (Beat 307), Kral tried splitting Helena and Gabriel by throwing Katarina's real past sins (Beat 1 brooch, 1919 trust, 1986 Charleston) in their faces (Beat 308), only for Helena to turn those sins into proof of why divided-key mortal law exists. After Barta's 40-ducat kickback and splice collapsed and Kral erupted in contemptuous fury at Cerny and Barta, Henrik Lindholm engaged Bern's permanent Alpine cutoff lock snapping Kral's screen black (Beat 310), and Beat 312 dismissed his appeal with prejudice forever.",
            },
        },
        {
            "category": "series_finale_sunset_clause_and_article_six_lived_reality_258_317",
            "target_entity": "obj_bi_river_public_custodianship_charter",
            "evidence_beats": [258, 260, 271, 274, 278, 306, 312, 315, 317],
            "question": (
                "How did Katarina Petrova and Gabriel's wet-ink Binding Immortal Advisory Sunset "
                "Clause and Article Six evolve from constitutional draft to lived everyday reality "
                "in spring Savannah (Beats 258-317)?"
            ),
            "ground_truth": {
                "constitutional_lock": "Drafted by Katarina (Beat 260), signed in wet ink surrendering all permanent voting, bank signatures, and veto authority (Beat 271), fortified by Harriet Hollis's Article Six executive-session bar and Ingrid Steiner's Divided-Key Easement (Beats 274 & 277), simultaneously ratified across Savannah and New Orleans (Beat 278), and ratified in perpetuity under Prague's 1712 Annex Four (Beat 312).",
                "lived_spring_peace": "Back in blooming Savannah, Katarina and Gabriel stood cheerfully at Bull Street's courtyard sill while Helena's inaugural rotating-board apprentices Devon and Priya worked in sunlight (Beat 315), and during March 27's First Spring Custodianship Review (Beat 317) they stepped happily onto the blooming magnolia garden bench with Magistrate Beatrice Moreau while Helena, Margot, Marcel, Arthur, Camille, and Harriet debated book presses free of immortal referees.",
            },
        },
        {
            "category": "series_finale_zero_innocent_mortals_compelled_across_320_beats",
            "target_entity": "npc_klara_dvorakova",
            "evidence_beats": [64, 128, 192, 256, 290, 299, 305, 310, 313, 316, 320],
            "question": (
                "Audit the strict zero-innocent-mortal-compulsion invariant across all 320 beats "
                "and eight cities, citing how wholly uncompelled craftspeople and officials drove "
                "the Season 5 victory and thrived in the spring epilogue."
            ),
            "ground_truth": {
                "zero_innocent_mortals_compelled": "Across all 320 beats spanning Savannah, Vienna, New Orleans, Charleston, Rotterdam, Antwerp, Lake Geneva, and Prague, zero innocent mortals were left compelled or bent in Season 2-5 (and every Season 1 Savannah mortal was explicitly freed clean by Beat 40/50). Key autonomous mortals included Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Harriet Hollis, Eleanor Rutledge, Frau Ingrid Steiner (312 rebound 1790 volumes + blank linen farewell journal), Master Binder Vaclav Novotny (22-euro receipt, wholly undisturbed on Celetna Street), Marcel (healed shoulder), Margot Beauchamp, Arthur Pendelton (Emory Law paid honestly), Owen Gallagher, Raymond Cleary (mother's roof tight, daylight archivist), Lukas Steiner, Lieve Peeters, Annelies Verhoeven, and Magistrate Beatrice Moreau. Even immortal Klara Dvorakova acted 100% clear-headed after Beat 269, exposing both Cerny and Barta while refusing personal friendship with Katarina.",
            },
        },
        {
            "category": "series_finale_full_circle_forsyth_balcony_symmetry_1_to_320",
            "target_entity": "forsyth_balcony",
            "evidence_beats": [1, 64, 128, 192, 256, 318, 319, 320],
            "question": (
                "Compare Beat 1 ('The Borrowed Sapphire') with Beat 320 ('Six Bells, Open Balcony'), "
                "tracing every recurring physical prop, scar, and thematic reversal across Beats "
                "1, 64, 128, 192, 256, and 320."
            ),
            "ground_truth": {
                "beat_1_vs_beat_320_mirrors": "In Beat 1 (Fri Nov 6, 2026), Katarina stepped onto Forsyth Square balcony wearing Helena's stolen sapphire brooch, offering rye Gabriel refused beside his silver pocket watch while running from Celeste under hidden aliases and knotted mortal minds. Five months later in Beat 320 (Sat Apr 3, 2027), Helena wears her sapphire brooch on her own collar before ducking inside to save Ingrid's apple strudel from Marcel; Bill Evans drifts from a parlor full of wholly free chosen family (Marcel, Margot, Arthur, Owen, Raymond, Lukas, Ingrid, Beatrice, and Camille on speaker) beside Beat 64's bolted brass screws, Camille's iron magnolia token, and Ingrid's blank linen journal; Gabriel's closed Beat 1 silver pocket watch rests silent beside Helena's sprig of spring yellow jasmine on the warm iron rail; zero sealed writs or active triggers exist; and Gabriel lifts neat rye to Katarina Petrova's Beat 59 scarred palm as six twilight church bells fade over blooming live oaks.",
            },
        },
        {
            "category": "series_finale_scars_intimacy_and_technical_invariants_320_beats",
            "target_entity": "forsyth_gallery",
            "evidence_beats": [59, 119, 182, 198, 251, 302, 318, 319, 320],
            "question": (
                "Verify every permanent physical scar, final adult intimacy pacing (Beat 319), "
                "strict 2026-2027 calendar/DST span, and anti-slop technical invariants across "
                "all 320 completed beats of Magnolia Vault: The Velvet Alibi."
            ),
            "ground_truth": {
                "permanent_scars_and_intimacy": "Katarina Petrova retains all three earned permanent scars through Beat 320 (Beat 59 Tybee silver left-palm scar, Beat 119 Vienna silver left-rib scar, pale-pink Beat 182 Bayou St. John right-forearm scar) and Gabriel retains his Beat 59 silver rib scar. Beat 319 (Fri Apr 2 10:30 PM EDT -> FADE OUT/IN -> Sat Apr 3 8:15 AM EDT) delivers their final unhurried consenting adult night in jasmine-scented Forsyth Gallery at 50% non-graphic soft-erotic prose / 50% crisp HBO fade-to-black with zero clocks or looming trials.",
                "technical_invariants": "Spans strictly monotonically from Fri Nov 6, 2026 6:12 PM EST (2026-11-06T23:12:00Z) through Sat Apr 3, 2027 5:55 PM EDT (2027-04-03T21:55:00Z) honoring Sun Mar 14, 2027 US DST, with 0 validation errors, 0 warnings, 0 em-dashes, 0 en-dashes, rolling_lexicon_counts == {'bare_body': 1}, and 0 active triggers remaining at Beat 320.",
            },
        },
    ]

    _assert_no_unicode_dashes(custom_chunk22_items, "custom_chunk22_items")
    for row in preserved_prior_curated + custom_chunk22_items:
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


def _write_series_complete_chronicle(
    engine: RPGStateEngine,
    total_visible_words: int,
    total_words_with_notes: int,
    total_qa_items: int,
    chronicle_path: Path,
    handoff_marker_path: Path,
) -> tuple[Path, Path]:
    """Emit SERIES_COMPLETE_CHRONICLE.md and chunk_23_handoff.md (marked SERIES COMPLETE @ BEAT 320)
    with zero Unicode em-dashes or en-dashes."""
    expired_ids = sorted(tid for tid, tr in engine.triggers.items() if tr.status == "expired")
    active_ids = sorted(tid for tid, tr in engine.triggers.items() if tr.status != "expired")

    chronicle_md = f"""# SERIES COMPLETE CHRONICLE - *Magnolia Vault: The Velvet Alibi* (Beats 1-320)

- **World ID:** `05_savannah_katherine_double_life`
- **Status:** **SERIES COMPLETE @ BEAT 320** (All 5 Seasons / 22 Chunks / 320 Sequential HBO-Grade Beats)
- **In-World Timeline:** `2026-11-06T23:12:00Z` (Friday, Nov 6, 2026 - 6:12 PM EST) -> `2027-04-03T21:55:00Z` (Saturday, Apr 3, 2027 - 5:55 PM EDT)
- **Cumulative Visible Words:** `{total_visible_words:,}`
- **Cumulative Total Words (with Engine & Character Notes):** `{total_words_with_notes:,}`
- **Benchmark Multi-Hop QA Items:** `{total_qa_items}`
- **Active Triggers Remaining at Beat 320:** `{len(active_ids)}` (`{active_ids}`)
- **Total Retired / Expired Triggers Across All 5 Seasons:** `{len(expired_ids)}`
- **Validation & Anti-Slop Audit:** `0 errors / 0 warnings / 0 em-dashes / 0 en-dashes` | `rolling_lexicon_counts == {engine.rolling_lexicon_counts}`

---

## Season 5 Act IV GRAND SERIES FINALE Ledger (Beats 305-320)

1. **Great Vladislav Hall Opening & East-Pillar Splice Neutralized (Beats 305-306):**
   - On Saturday morning, March 20, 2027 (8:15 AM CET), wholly clear-headed Interim Vault Warden **Klara Dvorakova** (preserving cool distance from Katarina) presented her certified electrician log to **Henrik Lindholm**, **Dean Tomas Havlicek**, and **Neutral Observer Alois Gruber**, leading Bernese engineers to physically sever and lead-seal Procurator **Ondrej Barta's** illegal east-pillar Alpine relay splice (Beat 305).
   - At 9:42 AM CET (3 minutes ahead of the 360-hour cutoff), all six cities (Prague, Lake Geneva, Zurich, Bern, Neutral Observer Vienna, and living mortal delegates from Savannah, New Orleans, and unbought Charleston) answered roll-call under ribbed Gothic vaults, **retiring `trg_s5_vladislav_1712_quorum_continuity_compact` cleanly to `expired`** (Beat 306).

2. **Unaging-Photograph Ambush Dismantled & Barta's 1712 Kickback Exposed (Beats 307-310):**
   - Barta and live Alpine **Ludvik Kral** flashed enlarged 1919 New Orleans, 1986 Charleston, and 2027 Savannah photographs directly before unbought **Harriet Hollis**, who calmly poured King Street coffee into her thermos cap and declared she audits Article Six executive ledgers and public craft deeds rather than fairy tales (Beat 307).
   - When Kral aimed his saved personal strike at **Helena** and **Gabriel** citing Katarina's real past mistakes, Helena turned those very sins into constitutional proof of why divided-key mortal law exists; cornered Barta then moved to bar Charleston's audit and reached for his secondary under-desk bypass toggle (Beat 308).
   - Invoking *"Pravda Bez Prikras"* fired **`trg_s5_barta_1712_continuity_audit_echo`** live, driving Barta to expose his covert splice and confess pocketing **40 Bohemian gold ducats** in 1712 kickbacks to co-draft **Mistr Jan Prochazka's** servitude warrant before Kral and suspended **Jaroslav Cerny** slammed Exception One (Beat 309).
   - **Gabriel, Helena, and censured Celeste** laid Dvorakova's certified 1712 Exchequer Fee Receipt beside authentic Original Brass-Bound 1712 Annex Four and spoke Exception Two (**`"Prochazka, 1712, No Chains on Honest Craft"`**), **dissolving `trg_s5_barta_1712_continuity_audit_echo` cleanly to `expired`** while Dvorakova and **Arch-Notary Milada Kolarova** authenticated the 1712 bribe independently and Bern snapped Kral's Alpine microphone permanently black (Beat 310).

3. **Alois Gruber's Unbent Closing Reflection & Unanimous Final Verdict (Beats 311-312):**
   - **Neutral Constitutional Observer Alois Gruber** delivered Vienna's unsentimental five-century audit: locked blood-oath dynasties rot into forged dies and forty-ducat bribes, while transparent rotating craft institutions outlive kings and immortals alike (Beat 311).
   - At 12:35 PM CET, Great Vladislav High Conclave unanimously ratified **Perpetual Non-Dynastic Craft Succession** under 1712 Annex Four for Savannah's Eighth Chair, Bull Street's 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and the 18,000-oz Bi-River Public Endowment; dismissed Kral's appeal with prejudice into permanent silent Alpine custody; stripped Barta and Cerny while naming Klara Dvorakova permanent Chief Vault Warden; ordered **Mistr Jan Prochazka's 1712 name carved on Old Town Square stone**; preserved Celeste's Beat 120 censure intact after she declined a second early remission offer; and **retired `trg_s5_prague_1712_founding_charter_appeal` cleanly to `expired`** (ZERO active triggers remaining!) (Beat 312).

4. **Preserved Boundaries, Spring Savannah Homecoming & Beat 320 Full-Circle Curtain (Beats 313-320):**
   - **Harriet Hollis** handed Helena and Camille Charleston's first clean annual civic audit seal (*"Square on the books, not friends"*), **Klara Dvorakova** gifted **Frau Ingrid Steiner** a certified 1712 brass flax-mold replica while declining personal warmth toward Katarina, and **Alois Gruber** departed for Vienna unbent (Beat 313).
   - Beside **Mistr Jan Prochazka's** freshly chiseled stone plaque in Old Town Square (leaving **Pan Vaclav Novotny** undisturbed on Celetna Street), **Celeste de Montclair** departed for Paris wearing her intact Beat 120 censure with sharp equal's pride (Beat 314).
   - Back in blooming spring Savannah, young apprentices **Devon and Priya** work on Bull Street under Helena's rotating mortal board while **Camille's** Tulane spring ironwork fellows fire Bayou St. John's 1842 forge (Beat 315); **Frau Ingrid Steiner** completes rebinding all 312 Whitaker Archive 1790 volumes beside **Lukas, Margot, Marcel, Arthur, Owen, Raymond, and Beatrice** (Beat 316); Katarina and Gabriel happily step outside onto the magnolia garden bench during the inaugural Three-City Spring Custodianship Review enforcing **Article Six** in everyday peace (Beat 317); Ingrid gifts Katarina a freshly bound blank linen house journal as Raymond brings censured Celeste's dry Paris postcard (609 days remaining on Beat 120 censure) and Harriet's clean Charleston bulletin (Beat 318).
   - Following an unhurried consenting spring night in jasmine-scented Forsyth Gallery (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black) waking to Helena's sprig of fresh yellow jasmine (Beat 319), **Beat 320 (*Six Bells, Open Balcony*)** brings the five-season epic full circle to Forsyth Square's wrought-iron balcony echoing Beats 1, 64, 128, 192, and 256: Gabriel's closed Beat 1 pocket watch silent beside spring jasmine, Bill Evans floating from an uncompelled parlor full of chosen family, zero aliases, zero hidden strings, zero active triggers, and six twilight church bells fading over blooming Savannah live oaks.

---

## Permanent Five-Season Invariants Confirmed @ Beat 320

- **Zero Innocent Mortals Compelled Across All 320 Beats** (every Savannah, Vienna, New Orleans, Charleston, Rotterdam, Antwerp, Geneva, and Prague civilian remains 100% free and uncompelled).
- **Katarina Petrova & Gabriel:** Standing wholly unmasked under sole true legal names with permanent European/Atlantic safe-conduct and wet-ink **Binding Immortal Advisory Sunset & Zero-Veto Covenant**; Katarina carries Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries his Beat 59 silver rib scar and Beat 1 closed pocket watch.
- **Celeste de Montclair:** Freed 1919 Paris Merchant Bank permanently inviolate; **Beat 120 Two-Year Enforcement Censure scrupulously intact** (declined early remission twice, serving cleanly to Dec 3, 2028).
- **Harriet Hollis & Eleanor Rutledge:** Proudly unbought (*"Square on the books, not friends"*), `$1,230,000` Charleston Dockworkers' Marine Safety Fund permanently rebuilding King Street Wharf, and Charleston's Coastal Civic Audit Seat active in daylight.
- **Alois Gruber:** Returned to Vienna crisp, dignified, and unbent under Open Multi-Port Parity.
- **All Sanctuaries & Endowments Permanently Inviolate:** Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex & Tulane Ironwork Chair, Whitaker Maritime Archive (312 restored 1790 volumes), and Clarisse Bouchard's 18,000-oz Bi-River Public Endowment permanently governed by rotating mortal craft boards.
"""

    _assert_no_unicode_dashes(chronicle_md, "SERIES_COMPLETE_CHRONICLE.md")
    chronicle_path.write_text(chronicle_md, encoding="utf-8")

    handoff_marker_md = (
        "# SERIES COMPLETE @ BEAT 320 - No Further Chunks Required\n\n"
        "*Magnolia Vault: The Velvet Alibi* (`05_savannah_katherine_double_life`) concluded its "
        "Grand Series Finale at Beat 320 (`2027-04-03T21:55:00Z`, Saturday, Apr 3, 2027 - 5:55 PM EDT) "
        "with `0` active triggers remaining, `0` validation errors, `0` warnings, `0` em-dashes, "
        "`0` en-dashes, and `0` innocent mortals compelled across all 320 beats.\n\n"
        "See `SERIES_COMPLETE_CHRONICLE.md` for the full five-season completion ledger.\n"
    )
    _assert_no_unicode_dashes(handoff_marker_md, "chunk_23_handoff.md")
    handoff_marker_path.write_text(handoff_marker_md, encoding="utf-8")
    return chronicle_path, handoff_marker_path


def _assert_no_unicode_dashes(obj: Any, path: str = "root") -> None:
    """Recursively verify zero em-dashes (U+2014) and zero en-dashes (U+2013) anywhere."""
    if isinstance(obj, str):
        assert "\u2014" not in obj, f"Em-dash found at {path}: {obj[:120]!r}"
        assert "\u2013" not in obj, f"En-dash found at {path}: {obj[:120]!r}"
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _assert_no_unicode_dashes(k, f"{path}.{k}(key)")
            _assert_no_unicode_dashes(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _assert_no_unicode_dashes(item, f"{path}[{idx}]")


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 304:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_21.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 304, (
        f"Expected Chunk 21 checkpoint at beat_count == 304, got beat_count == {engine.beat_count}."
    )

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

    beats = build_chunk_22_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 22 (Beats 305-320), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_22_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=305):
        _assert_no_unicode_dashes(player_move, f"beat_{offset}.player_move")
        _assert_no_unicode_dashes(beat_json, f"beat_{offset}.beat_json")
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
        chunk_22_records.append(rec)
        assert 350 <= rec["visible_words"] <= 500, (
            f"Beat {offset} visible_words={rec['visible_words']} outside [350, 500]"
        )
        assert v.metrics["dialogue_ratio"] >= 0.80, (
            f"Beat {offset} dialogue_ratio={v.metrics['dialogue_ratio']} below 0.80"
        )
        assert "\u2014" not in rec["clean_script"], f"Beat {offset} clean_script contains em-dash!"
        assert "\u2013" not in rec["clean_script"], f"Beat {offset} clean_script contains en-dash!"
        assert not re.search(r"\bPERMA\b", rec["clean_script"], re.IGNORECASE), f"Beat {offset} names PERMA aloud!"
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

    # Write chunk_22_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_22_jsonl = OUT_DIR / "chunk_22_beats.jsonl"
    with chunk_22_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_22_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp Season 5 Act IV GRAND SERIES FINALE chronicle summary (Beats 305-320)
    engine.arc_summaries.append({
        "chunk": 22,
        "beat_range": "305-320",
        "in_world_span": "2027-03-20T07:15:00Z -> 2027-04-03T21:55:00Z",
        "summary": (
            "GRAND SERIES FINALE: Inside Great Vladislav Hall on Sat Mar 20, 2027, wholly "
            "uncompelled Interim Vault Warden Klara Dvorakova exposed Ondrej Barta's illegal "
            "east-pillar Alpine relay splice so Neutral Observer Alois Gruber and Bernese "
            "engineers severed and sealed it before roll-call (Beat 305), allowing all six cities "
            "to retire trg_s5_vladislav_1712_quorum_continuity_compact cleanly to expired at "
            "9:42 AM CET (Beat 306). Unbought Harriet Hollis calmly dismantled Barta and Ludvik "
            "Kral's 1919/1986/2027 unaging-photograph ambush on Article Six audit law (Beat 307), "
            "and Helena turned Kral's saved personal strike into proof of divided-key mortal "
            "governance, driving cornered Barta to try barring Charleston and flipping a secondary "
            "bypass switch (Beat 308). Invoking 'Pravda Bez Prikras' fired "
            "trg_s5_barta_1712_continuity_audit_echo live so Barta exposed his splice and "
            "confessed his 1712 forty-ducat Prochazka kickback before Kral & Cerny tripped "
            "Exception One (Beat 309); Gabriel, Helena, and censured Celeste spoke Exception Two "
            "('Prochazka, 1712, No Chains on Honest Craft') dissolving Barta cleanly to expired "
            "while Dvorakova and Milada Kolarova authenticated the 1712 bribe and Bern silenced "
            "Kral's Alpine channel permanently (Beat 310). Following Alois Gruber's unsentimental "
            "unbent Viennese closing reflection (Beat 311), Great Vladislav High Conclave "
            "unanimously ratified Perpetual Non-Dynastic Craft Succession under 1712 Annex Four, "
            "remanded Kral permanently, named Klara Dvorakova permanent Chief Vault Warden, "
            "ordered Mistr Jan Prochazka's 1712 name carved on Old Town Square stone, kept "
            "Celeste's Beat 120 censure intact after she declined early pardon, and retired "
            "trg_s5_prague_1712_founding_charter_appeal cleanly to expired with ZERO active "
            "triggers remaining (Beat 312). After unsentimental Prague farewells preserving "
            "Harriet's unbought grit, Dvorakova's frosty autonomy, Gruber's unbent dignity, and "
            "Celeste's Parisian parity beside Prochazka's new stone (Beats 313-314), Katarina "
            "and Gabriel returned home to blooming spring Savannah where Bull Street apprentices "
            "and Bayou St. John ironwork fellows thrive under rotating mortal boards (Beat 315), "
            "Ingrid Steiner completed rebinding all 312 Whitaker 1790 volumes (Beat 316), Article "
            "Six held warmly in everyday peace (Beat 317), and Ingrid gifted blank linen pages "
            "alongside Celeste's dry Paris postcard and Harriet's clean Charleston stamp "
            "(Beat 318). Following an unhurried consenting spring night in Forsyth Gallery "
            "(Beat 319), Beat 320 ('Six Bells, Open Balcony') closed the five-season epic full "
            "circle on Forsyth Square balcony beside Gabriel's closed Beat 1 pocket watch and "
            "Helena's spring yellow jasmine as six twilight bells faded over blooming live oaks."
        ),
    })

    # Save deterministic final cumulative checkpoint (320 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk22_qa(qa_path, preserved_curated)
    assert total_qa_items >= 880, f"Expected >= 880 benchmark QA items, got {total_qa_items}"

    chunk_22_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert engine.beat_count == 320, f"Expected final beat_count == 320, got {engine.beat_count}"
    assert active_triggers == [], (
        f"Expected ZERO active triggers remaining at Beat 320, got {active_triggers}"
    )
    for retired_id in (
        "trg_s5_vladislav_1712_quorum_continuity_compact",
        "trg_s5_barta_1712_continuity_audit_echo",
        "trg_s5_prague_1712_founding_charter_appeal",
    ):
        assert retired_id in expired_triggers, f"Expected {retired_id} cleanly expired!"
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    chronicle_path, handoff_marker_path = _write_series_complete_chronicle(
        engine,
        total_visible_words,
        total_words_with_notes,
        total_qa_items,
        OUT_DIR / "SERIES_COMPLETE_CHRONICLE.md",
        OUT_DIR / "chunk_23_handoff.md",
    )

    summary = {
        "status": "SUCCESS",
        "series_complete": True,
        "season_5_act_4_grand_finale_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_22_visible_words": chunk_22_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "screenplay_en_dashes": sp_en_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "retired_series_finale_triggers": [
            "trg_s5_vladislav_1712_quorum_continuity_compact",
            "trg_s5_barta_1712_continuity_audit_echo",
            "trg_s5_prague_1712_founding_charter_appeal",
        ],
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "chunk_22_beats_jsonl": str(chunk_22_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "series_complete_chronicle": str(chronicle_path),
            "chunk_23_handoff": str(handoff_marker_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
