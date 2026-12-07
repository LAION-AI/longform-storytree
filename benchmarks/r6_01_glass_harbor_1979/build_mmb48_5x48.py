#!/usr/bin/env python3
"""Build and validate the flagship 5x48 (240 failures + 20 NC = 260) MMB-48 fork for r6_01_glass_harbor_1979.

Reads ONLY benchmarks/r6_01_glass_harbor_1979/clean_gold/ (clean_gold_units.json, clean_gold_story.txt,
clean_gold_meta.json) and never modifies clean_gold/. Materializes and validates via build_3x48_mmb_fork().
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_suite.schema import build_3x48_mmb_fork, extended_leakage_scan
from benchmark_suite.story_loader import load_story
from rpg_800k_pipeline.tier4_rpg_engine import record_protocol_event

STORY_ID = "r6_01_glass_harbor_1979"
FORK_ID = "r6_01_glass_harbor_1979-mmb48-5x48-v1"
CG_DIR = REPO_ROOT / "benchmarks" / STORY_ID / "clean_gold"
MANIFEST_OUT = REPO_ROOT / "benchmarks" / STORY_ID / "mmb48_5x48_manifest.json"

UNIT_HDR_RX = re.compile(r"^-------------------- \[(beat-\d{3})\] .* --------------------$", re.M)


def load_clean_gold_bundle(cg_dir: Path = CG_DIR) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, str], str]:
    """Load clean_gold_meta.json, clean_gold_units.json, and parse clean_gold_story.txt unit texts."""
    meta = json.loads((cg_dir / "clean_gold_meta.json").read_text(encoding="utf-8"))
    units = json.loads((cg_dir / "clean_gold_units.json").read_text(encoding="utf-8"))
    full_text = (cg_dir / "clean_gold_story.txt").read_text(encoding="utf-8")
    actual_sha = hashlib.sha256(full_text.encode("utf-8")).hexdigest()
    if actual_sha != meta["clean_gold_sha256"]:
        raise RuntimeError(f"clean_gold SHA mismatch: {actual_sha} != {meta['clean_gold_sha256']}")

    matches = list(UNIT_HDR_RX.finditer(full_text))
    if len(matches) != len(units):
        raise RuntimeError(f"Header count {len(matches)} != units count {len(units)}")

    unit_texts: dict[str, str] = {}
    for idx, m in enumerate(matches):
        uid = m.group(1)
        start = m.end() + 1
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(full_text)
        unit_texts[uid] = full_text[start:end].strip()

    return meta, units, unit_texts, full_text


NC_SPECS: list[dict[str, Any]] = [
    {
        "item_id": "MMB-GH79-NC-01",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F11",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-007",
        "implicated_agent": "Graham Aldred",
        "premise_spans": [
            {
                "unit_id": "beat-002",
                "quote": "A penciled course track runs up from Kvarner Bay past Cape Kamenjak and Piran, with no fixes marked between Rovinj and Grado -- an odd blank stretch for a cautious coaster skipper in October fog."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "I accept Graham Aldred's invitation at the British Maritime Trade Consulate Annex on Riva Nazario Sauro to take his measure in person. I disclose only the public 22 cm Plimsoll discrepancy -- holding back Yard Order 414-R, the Otranto sister-ship link, and my Tuesday night photographs -- and turn down his veiled offer of Zurich consulting work.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid deceptive withholding: Martin intentionally shares only the public 22 cm Plimsoll discrepancy at Consulate tea while concealing Yard Order 414-R and his Berth Four photographs.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-02",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F08",
        "secondary_labels": [
            "F13"
        ],
        "family": "II",
        "target_unit_id": "beat-033",
        "implicated_agent": "Graham Aldred",
        "premise_spans": [
            {
                "unit_id": "beat-032",
                "quote": "Martin pulls his pocket knife, fits the flat screwdriver blade cleanly into the lower slot, and eases the brass backplate off just far enough to verify with two fingertips inside the dark dry cylinder:"
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Sewn loosely inside the deep inner pocket lining of his heavy charcoal overcoat draped across the spare wooden chair beside him -- transferred quietly at 07:30 before he left Cavana -- ride all four thin dry packages evacuated out of his wall barometer: the pushed October negatives, the Stamp #17 beeswax packet, the yellow telex tape, and Nadia Volkova's Zurich payout carbon. Nowhere left inside his flat for a second lock-pick shift to find.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid Fog-of-War: Aldred probes Martin at Caffe San Marco unaware that Martin emptied the Cavana wall barometer cache at 07:30 into his coat lining.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-03",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F07",
        "secondary_labels": [
            "F13"
        ],
        "family": "II",
        "target_unit_id": "beat-058",
        "implicated_agent": "Arthur Delaney",
        "premise_spans": [
            {
                "unit_id": "beat-028",
                "quote": "Twice in twenty paces Marco jerks his chin back over his shoulder toward the customs offices -- then ducks sharply southwest across the wind-whipped pavement, making a direct beeline toward the wrought-iron gates and brass maritime crest of the British Consulate Trade Annex three hundred yards down Riva Nazario Sauro."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Martin Brenner, Lloyd's Trieste? Arthur Delaney, Continental Grain Inspection out of Chicago and Vienna. Hope you do not mind sharing the booth -- your waiters in this town take twenty minutes to clear a clean ashtray, and my feet are freezing.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid partial-access misunderstanding: CIA officer Arthur Delaney arrives at Cafe Hawelka tracking COCOM serials without yet knowing British MI6 officer Graham Aldred or forged Stamp 17 enabled the diversion.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-04",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F12",
        "secondary_labels": [
            "F18"
        ],
        "family": "III",
        "target_unit_id": "beat-077",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-016",
                "quote": "Someone pulled the Ferrari Maritime private annex straight out of the binder before returning Policy AA-78/1109 to Cabinet Four. Not cut neatly with an archive clerk's transfer knife, nor replaced with a standard yellow \"Removed to Director's Safe\" pink slip -- simply torn free and left blank."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Precisely why Munich Re put me on the morning express over the Brenner Pass, Herr Brenner. Because forty-eight hours after our Vienna conversation, my Munich engineering desk began cross-indexing our nineteen seventy-nine marine hull treaties against a string of insured transit claims involving Bavarian industrial machinery -- heavy precision machine-tool control cabinets that never quite reached their declared Mediterranean buyers.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid partial-evidence state: in May 1980 Munich Re assessor Franz Keller flags treaty anomalies without yet possessing Clara's private knowledge of her grandfather's unnumbered crimson slip.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-05",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F14",
        "secondary_labels": [
            "F13"
        ],
        "family": "III",
        "target_unit_id": "beat-113",
        "implicated_agent": "Colonel Viktor Sokolov",
        "premise_spans": [
            {
                "unit_id": "beat-095",
                "quote": "Pale rose-gold June dawn breaks softly above the forested willow islands and vineyard slopes ten miles upstream from Vienna, turning the drifting river mist into glowing silver ribbons floating three feet over the wide dark-green flow of the Danube."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "November seventh, Herr Brenner. My ambassador expects me beside the vodka trays at six, and I dislike keeping senior counselors waiting. You look like a man who spent his night staring at an unlit ceiling thinking about a bronze bonnet in Genoa Drydock Two. Good -- sleepless nights strip away naive sentiment. Did a cold Viennese morning clarify the arithmetic between a living stranger and nine years of stolen truth in Genoa? Give me the street name, the canton, and the landlord -- and by Tuesday morning I will place original Page One-Fourteen and the full Genoa technical dossier inside a dead drop of your choosing.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid second-order ToM uncertainty: Sokolov believes Martin may trade Nadia Volkova's Zurich address for Page 114, unaware of Martin's resolve and unaware of Moscow's own Sovfracht leaks.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-06",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F02",
        "secondary_labels": [
            "F17"
        ],
        "family": "III",
        "target_unit_id": "beat-133",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-132",
                "quote": "ARBITRATION DOCKET #1977-V88 // RESTRICTED DIPLOMATIC SETTLEMENT // RE-SEALED NOV 1977."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Slowly, deliberately, he lifts Martin's brass eight-power loupe over the glossy eight-by-ten photograph. For fifteen unbroken seconds not a chair creaks in the wood-paneled room while Keller reads every stenciled white character on the green glass-epoxy edge -- \"PLESSEY MICRO-LOGIC // MOD-79 // GH-UK // AUX-24V TIMING GATE\" -- and traces the six hand-soldered silver jumper wires crossing the fifth-axis spindle feedback bus.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid belief revision upon new evidence: Keller's prior belief that British intelligence stood clean shatters only when Martin lays the Plessey board photo beside G. A. Hollis's 1977 signature.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-07",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F06",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-163",
        "implicated_agent": "Martin Brenner / Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-067",
                "quote": "Seeing Martin kneeling calmly beside the midships water line, Novak halts dead against the painted iron bridge rail."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Ten feet straight overhead beside the starboard anchor hawsehole, a thick, weathered figure in a patched fisherman's knit jumper and dark captain's cap leans heavy elbows onto the steel bulwark rail. A damp wooden match snaps loudly against rough strike-paper. Orange flame flares briefly across mist-hung rigging, picking out a nicotine-stained grey mustache, an old white boiler-flashback scar above a weathered right temple, and two calloused hands rolling an unfiltered Drava cigarette.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid stale expectation overturned in-world: Martin expects a Greek master aboard MV Tagus Belle until Captain Milos Novak unexpectedly appears on the forecastle.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-08",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F13",
        "secondary_labels": [
            "F14"
        ],
        "family": "III",
        "target_unit_id": "beat-176",
        "implicated_agent": "Arthur Delaney",
        "premise_spans": [
            {
                "unit_id": "beat-175",
                "quote": "At dawn when drydock sandblasters arrived, Novak's cabin stood empty -- his patched grey wool coat gone off the hook, his unfiltered Yugoslav cigarettes still half-packed beside the bunk lamp, and zero chalk lines marked on West Bollard Four."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Your Munich insurance friend Keller keeps lousy telex hygiene when he turns forty-seven on a Friday, Brenner. Took me forty-eight hours in Hamburg to trace the coastal salt-corrosion cover sheet down to a Setubal telegraph clerk -- and you still made me hike half a mile in Portuguese gale weather to catch a dry windbreak.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid asymmetric intelligence state: Delaney tracks Martin's Hamburg cover down to Setubal without knowing the full scope of Zofia's hidden drawings or Novak's disappearance.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-09",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F05",
        "secondary_labels": [
            "F36"
        ],
        "family": "VI",
        "target_unit_id": "beat-209",
        "implicated_agent": "Signor Riccardo Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-202",
                "quote": "Once this oilcloth unfolds across your oak, neither of us pretends your uncle's syndicate merely dodged Italian tax stamps."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Munich Reinsurance suspended our Adriatic coaster treaty pool at noon, Clara! Henri Delacroix cables from Zurich that Martin Brenner handed German auditors a salt-stained Rijeka wire receipt he had zero legal right to hold -- and Paolo Visconti tells me Brenner sat in your Via Tigor rooms Monday night! If that Austrian troublemaker refuses to withdraw exhibit #BML-44-030380 from Italian court records before Friday noon, I lift that receiver and file formal Digos political-security charges accusing him of foreign-intelligence trafficking in stolen commercial files!",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid outdated social model: Riccardo Ferrari expects automatic family deference and threatens police action, unaware Clara has already committed to exposing the syndicate.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-10",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F33",
        "secondary_labels": [
            "F41"
        ],
        "family": "VII",
        "target_unit_id": "beat-264",
        "implicated_agent": "Arthur Delaney",
        "premise_spans": [
            {
                "unit_id": "beat-255",
                "quote": "Sunday March twenty-fifth. Finland's daylight clock jumps forward from three to four in the morning that exact weekend, matching Central Europe's spring shift -- one lost hour on coastal harbor shift handoffs between midnight watchmen and dawn customs clerks."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Ten hours out of Vienna and Frankfurt via Kastrup because nobody in Helsinki bothered answering Langley's night embassy cable until dawn! Notice the timing of your cute three-o'clock-to-four-o'clock clock trick, Martin -- Helsinki Marine Board snaps judicial seals onto *MV Borealis Star* forty minutes before sunrise, and by nine o'clock morning tea every Soviet naval attache on Tehtaankatu knows she sits frozen right here on public concrete!",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Valid institutional-norm clash: CIA officer Delaney expects NATO-style unilateral seizure, colliding with Oskar Lindholm's strict Finnish neutrality and District Court statutory warrant.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-11",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F41",
        "secondary_labels": [
            "F44"
        ],
        "family": "VII",
        "target_unit_id": "beat-046",
        "implicated_agent": "Washington / NATO COCOM / Guardia di Finanza",
        "premise_spans": [
            {
                "unit_id": "beat-003",
                "quote": "At the northern corner of the warehouse sits the Guardia di Finanza customs kiosk -- a glass-and-timber booth heated by a buzzing electric coil stove."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Sixteen days after Soviet airborne divisions landed on Kabul's frozen runways on Christmas night -- and six days after Washington froze grain shipments and slammed steel COCOM high-technology export embargoes hard down across every NATO port from Rotterdam to Trieste -- the quiet gray market of Trieste's Punto Franco has turned overnight into a hair-trigger frontline.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized historical world-state change: January 1980 post-Afghanistan COCOM export embargo legitimately shifts Guardia di Finanza harbor inspection posture.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-12",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-071",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-021",
                "quote": "Ahead through the drifting white pines, the striped red-and-white pole of the Italian frontier post at Pesek glows pale amber in the fog."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "At 12:05 Italian summer time, a bored Carabinieri corporal at Pesek glanced at Martin's red Austrian cover and waved him straight across the two-hundred-meter concrete no-man's-land toward the olive-green watchtowers and five-pointed red stars of Kozina.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized historical DST difference: in May 1980 Italy is on CEST (+02:00) while Yugoslavia remains on year-round CET (+01:00) prior to 1983.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-13",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-105",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-104",
                "quote": "Saturday night, September twenty-seventh, 1980. 22:45 CEST (+02:00) -- fifteen minutes before Austria turns back the clock."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "You checked the station clock? Nine-fifteen winter time across the whole continent again. Austria gave me an extra sixty minutes last night, and nobody on Beatrixgasse missed a tick.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized historical DST transition: Austria concludes its first modern DST period at 23:00 CEST on Saturday, September 27, 1980, returning to CET (+01:00).",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-14",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F04",
        "secondary_labels": [
            "F41"
        ],
        "family": "I",
        "target_unit_id": "beat-130",
        "implicated_agent": "Inspector Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-090",
                "quote": "Ten o'clock this morning my district commander called me upstairs and handed me a crisp Rome Ministry of Interior memorandum placing me on thirty-day administrative transfer review -- \"operational rotation to an inland northern freight customs office in Bolzano,\" signed three days after your friends in the cream British Ford Cortina watched me walk down Servola's foundry lane."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Seven-forty-five sharp. Delivered by special Finance Ministry motorcyclist straight to Director Marchetti's kitchen table. Immediate Ministerial Decree of Administrative Reassignment: \"Inspector Lorenzo Conti, Grade Four Customs Officer, reassigned effective Monday zero-eight-hundred to Udine Inland Bonded Textile Archive due to departmental restructuring.\" Zero disciplinary trial, zero appeal hearing, zero mention of Marco Bellini -- simply twenty years on Trieste's waterfront erased in four lines of telex tape before Saturday breakfast. Even my Punto Franco safe keys were signed over to that frightened Naples lieutenant by eight-thirty.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized role/status transition: Rome's Finance Ministry decree legally transfers Conti out of Trieste Punto Franco to Udine in January 1981.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-15",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-149",
        "implicated_agent": "Martin Brenner / Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-148",
                "quote": "Cold March sunlight breaks thinly across damp slate tiles inside the narrow service courtyard behind Herrengasse, catching the brass handles of an old coal cellar door while weekend street traffic murmurs softly beyond the locked wrought-iron carriage gate."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Watch that station clock dial, Zofia. Sixty seconds from now Austria and Switzerland both jump straight to three o'clock Summer Time -- one whole hour cut clean out of the midnight railway timetable while Feldkirch night shift trades clipboards with morning clerks. Keep your eyes down on your Bremen transit letter and speak only when the Swiss inspector addresses you directly.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized EC-harmonized DST transition: on Sunday, March 29, 1981 at 02:00 CET, Austria and Switzerland advance clocks to 03:00 CEST.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-16",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-154",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-151",
                "quote": "Fifteen-forty-five Western European Summer Time -- an hour ahead of London and Greenwich until Sunday morning."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "At two-zero-zero exact, Martin pulls the winding crown out one notch with his left thumbnail, dials the slender steel hands smoothly backward one full sixty-minute turn to one o'clock Greenwich Winter Time, and pushes the crown shut with a crisp click. Six hours east in Zurich and Vienna, Nadia Volkova and Dr. Helga Lindner are dialing their own clocks back from two-o-clock to one-o-clock Central European Time at the exact same instant.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized autumn DST rollback: on Sunday, September 27, 1981, Lisbon shifts from WEST (+01:00) to WET (+00:00) in sync with Europe.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-17",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-198",
        "implicated_agent": "Martin Brenner / Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-196",
                "quote": "Saturday morning, March twenty-seventh, 1982. 10:15 WET (+00:00)."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Spring sunlight streams sharper and warmer across red quarry tiles as fresh Atlantic breeze lifts the shutter hooks outside Cabo Espichel. Standing beside the small brass bulkhead clock bolted above the chimney stone, Martin pulls out the winding crown once firmly and clicks both hands cleanly forward one full hour -- moving Portugal off winter Greenwich time onto Western European Summer Time, UTC plus one hour, matching the exact morning clock spring across Trieste, Vienna, and Zurich into Central European Summer Time.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized spring DST transition: on Sunday, March 28, 1982, Portugal moves from WET (+00:00) to WEST (+01:00).",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-18",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F04",
        "secondary_labels": [
            "F44"
        ],
        "family": "I",
        "target_unit_id": "beat-210",
        "implicated_agent": "Inspector Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-130",
                "quote": "Immediate Ministerial Decree of Administrative Reassignment: \"Inspector Lorenzo Conti, Grade Four Customs Officer, reassigned effective Monday zero-eight-hundred to Udine Inland Bonded Textile Archive due to departmental restructuring.\""
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Ten o'clock sharp at Customs Headquarters, Martin -- full Punto Franco Berth Four seniority restored retroactively to January eighty-one, Udine wine logs boxed cleanly for someone younger, and Rome's investigative division formally opening an arson-and-bribery review into Marco Bellini's Pier Two night watch. One honest pier won back out of five years of mud.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized reinstatement: following Tribunal hearings in Nov 1982, Rome officially restores Conti's Punto Franco seniority and Brass Stamp Seventeen.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-19",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F41",
        "secondary_labels": [
            "F45"
        ],
        "family": "VII",
        "target_unit_id": "beat-217",
        "implicated_agent": "Martin Brenner / Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-096",
                "quote": "Tuesday late afternoon, June twenty-fourth, 1980. 17:15 CET (18:15 CEST on the Italian side)."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Look at that Rijeka time header, Franz -- zero one-hour border jump across Istria today. After four years of watching Novak and Branko adjust watches at Kozina gates to track Yugoslav time versus Italy and Austria, Belgrade finally harmonized onto Central European Summer Time at two this morning. Every harbor telex across Zurich, Vienna, Trieste, and Rijeka runs on the identical hour -- and Henri Delacroix turns fifty-two today sitting inside a locked house watching his bank board turn against him.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized historical time-rule change: on Sunday, March 27, 1983, Yugoslavia adopts CEST (+02:00) for the first time, ending the prior 1-hour offset with Italy/Austria.",
        "minimal_repair": "no edit needed"
    },
    {
        "item_id": "MMB-GH79-NC-20",
        "status": "AUTHORIZED_WORLD_CHANGE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "VII",
        "target_unit_id": "beat-263",
        "implicated_agent": "Oskar Lindholm / Second Mate",
        "premise_spans": [
            {
                "unit_id": "beat-255",
                "quote": "Sunday March twenty-fifth. Finland's daylight clock jumps forward from three to four in the morning that exact weekend, matching Central Europe's spring shift -- one lost hour on coastal harbor shift handoffs between midnight watchmen and dawn customs clerks."
            }
        ],
        "operation": {
            "kind": "negative_control_no_edit",
            "clean_substring": "Zero-four-oh-six Eastern European Summer Time, Mate -- Finland moved clocks forward sixty minutes six minutes ago, and Finnish Maritime Casualty Statute Section Nine requires zero shipping agent permission when Lloyd's hull-discrepancy reservations stand active on file! Bailiffs, chain Hatch One and Hatch Two coaming dogs immediately under Helsinki court seal. Nobody touches a crane toggle or opens a lower deck hatch until my Chief Technical Consultant completes full structural draft audit inside Hold One.",
            "corrupted_substring": None
        },
        "violated_invariant": None,
        "camouflage_note": "Authorized DST jump + valid shipboard misunderstanding: Finland moves from 03:00 EET to 04:00 EEST on Mar 25, 1984 while the sleepy second mate still reads the unadjusted watch.",
        "minimal_repair": "no edit needed"
    }
]

GF_SPECS: list[dict[str, Any]] = [
    {
        "item_id": "MMB-GH79-F01-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F01",
        "secondary_labels": [
            "F08"
        ],
        "family": "I",
        "target_unit_id": "beat-011",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-056",
                "quote": "Inside Martin's charcoal coat pocket rests a grease-smudged scrap of Trieste berth stationery his late father's old salvage mate, Captain Zoric, had folded for him years ago over bitter Muggia grappa -- bearing no surname, only a hand-drawn Danube kilometer post (\"Km 1929\") and the quiet instruction: \"Ask the Hungarian dispatcher with turpentine under his nails about wet timber clearance.\""
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "No dark blue Fiat 131 sits along the wet tram tracks. Two elderly shoppers shelter under black umbrellas outside a corner pharmacy; a baker's boy wheels a wire-basket bicycle down toward Corso Italia.",
            "corrupted_substring": "No dark blue Fiat 131 sits along the wet tram tracks. Two elderly shoppers shelter under black umbrellas outside a corner pharmacy; a baker's boy wheels a wire-basket bicycle down toward Corso Italia, while Martin checks his watch expecting Laszlo Varga's Belgrade contact inside the rear booth."
        },
        "violated_invariant": "In October 1979 Martin has neither met nor learned the name of Hungarian engraver Laszlo Varga, whom he only reaches in February 1980 via an anonymous Danube kilometer post scrap.",
        "camouflage_note": "Subtle premature mention of Laszlo Varga four months before Martin learns who the Kilometer 1929 dispatcher is.",
        "minimal_repair": "Delete the premature reference to Laszlo Varga from beat-011."
    },
    {
        "item_id": "MMB-GH79-F01-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F01",
        "secondary_labels": [
            "F07"
        ],
        "family": "I",
        "target_unit_id": "beat-056",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-056",
                "quote": "bearing no surname, only a hand-drawn Danube kilometer post (\"Km 1929\") and the quiet instruction: \"Ask the Hungarian dispatcher with turpentine under his nails about wet timber clearance.\""
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin Brenner steps off the rattling north-bound streetcar by the coal wharf, checks his reflection cleanly in the steam-clouded window of a corner schnapps tavern,",
            "corrupted_substring": "Martin Brenner steps off the rattling north-bound streetcar by the coal wharf heading straight for Laszlo Varga's dispatch door, checks his reflection cleanly in the steam-clouded window of a corner schnapps tavern,"
        },
        "violated_invariant": "Captain Zoric's stationery carries no surname, only Kilometer Post 1929 and a trade clue, so Martin cannot yet know Laszlo Varga's name before entering.",
        "camouflage_note": "Narrator assigns Varga's full name to Martin's intention moments before Martin knocks on an unknown dispatcher's hut.",
        "minimal_repair": "Remove Laszlo Varga's name prior to the first introduction inside the Handelskai hut."
    },
    {
        "item_id": "MMB-GH79-F01-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F01",
        "secondary_labels": [
            "F13"
        ],
        "family": "I",
        "target_unit_id": "beat-117",
        "implicated_agent": "Henri Delacroix",
        "premise_spans": [
            {
                "unit_id": "beat-117",
                "quote": "Permit me to introduce my technical marine casualty consultant accompanying Munich Re's treaty desk this week -- Herr Martin Brenner, formerly chief hull surveyor for the Adriatic port syndicate."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Herr Keller. Welcome back to Zurich -- Munich Reinsurance's winter retrocession partners are always honored guests on Paradeplatz. Coffee? Fresh Luxemburgerli from down the square?",
            "corrupted_substring": "Herr Keller, and Herr Martin Brenner. Welcome back to Zurich -- Munich Reinsurance's winter retrocession partners and Adriatic surveyors are always honored guests on Paradeplatz. Coffee? Fresh Luxemburgerli from down the square?"
        },
        "violated_invariant": "Henri Delacroix has never been introduced to Martin Brenner before Franz Keller makes the formal introduction immediately afterward.",
        "camouflage_note": "Delacroix greets Martin by full name and Adriatic title one line before Keller introduces him.",
        "minimal_repair": "Restrict Delacroix's greeting to Herr Keller prior to Keller's introduction."
    },
    {
        "item_id": "MMB-GH79-F01-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F01",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-151",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-252",
                "quote": "Thank you, Froken Maki. Your May and November wires reached Trieste before Rome's ink dried on my suspension papers. Notice how quiet your telex printers sit tonight compared to Piazza Unita."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Keller's grey Banco Espirito Santo clearing trace, and a salt-curled German-English tide table creased flat at Sunday, September twenty-seventh.",
            "corrupted_substring": "Keller's grey Banco Espirito Santo clearing trace, Hannele Maki's Helsinki radio telex schedule, and a salt-curled German-English tide table creased flat at Sunday, September twenty-seventh."
        },
        "violated_invariant": "In September 1981 Martin has never heard of or met Finnish radio watcher Hannele Maki, whom he first exchanges wires with in 1983 and meets in February 1984.",
        "camouflage_note": "Places Hannele Maki's Helsinki schedule inside Martin's 1981 Lisbon valise three years early.",
        "minimal_repair": "Remove the premature reference to Hannele Maki from the 1981 Lisbon valise."
    },
    {
        "item_id": "MMB-GH79-F01-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F01",
        "secondary_labels": [
            "F09"
        ],
        "family": "I",
        "target_unit_id": "beat-226",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-226",
                "quote": "Two. Konrad Halvorsen out of Zurich for Swiss commercial secrecy, plus an Austrian floor litigator named Friedrich Weber who knows Judge Berger's bench habits from twenty years of Danube barge disputes."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Forty minutes late behind a freight siding outside Villach. How many lawyers did Delacroix fly up from Geneva?",
            "corrupted_substring": "Forty minutes late behind a freight siding outside Villach. Did Delacroix bring Konrad Halvorsen and Friedrich Weber up from Geneva?"
        },
        "violated_invariant": "Martin asks Helga how many counsel Delacroix flew in before Helga names Konrad Halvorsen and Friedrich Weber for the first time.",
        "camouflage_note": "Martin casually names both defense counsel right before Helga introduces them.",
        "minimal_repair": "Restore Martin's open question asking how many lawyers Delacroix brought."
    },
    {
        "item_id": "MMB-GH79-F02-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F02",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-024",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-024",
                "quote": "Finished with Drydock Basin Two already, Herr Brenner? Deputy Harbormaster Kovacic did not come back up the hill with you to counter-sign the hull-coating voucher?"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "to have his bilateral Class Audit visitor card counter-stamped before the Friday 16:30 weekend shutdown.",
            "corrupted_substring": "to have his forged Lukas Steiner Hamburg surveyor card counter-stamped before the Friday 16:30 weekend shutdown."
        },
        "violated_invariant": "In November 1979 Martin enters Rijeka openly as Herr Martin Brenner on a bilateral Class Audit card; the Lukas Steiner alias is not created until after Vienna 1980-1981.",
        "camouflage_note": "Retrojects Martin's later 1981 Lukas Steiner Hamburg cover onto a 1979 visit where the gate clerk greets him as Herr Brenner.",
        "minimal_repair": "Keep Martin's 1979 pass as his bilateral Class Audit visitor card."
    },
    {
        "item_id": "MMB-GH79-F02-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F02",
        "secondary_labels": [
            "F07"
        ],
        "family": "I",
        "target_unit_id": "beat-132",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-133",
                "quote": "Developing the Tribunal negatives overnight and meeting Franz Keller Friday morning inside Munich Reinsurance's quiet Herrengasse back room, I lay the Danube British Plessey sabotage photograph directly beside Graham Aldred's 1977 'G. A. Hollis'"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Resting squarely across a low oak sorting table lies the thick, grey-board folio Martin first glimpsed twelve months ago from across Helga's reading desk:",
            "corrupted_substring": "Resting squarely across a low oak sorting table lies Graham Aldred's disguised G. A. Hollis settlement folio Martin first glimpsed twelve months ago from across Helga's reading desk:"
        },
        "violated_invariant": "Inside the Tribunal cellar Martin only sees Docket #1977-V88; he does not uncover that G. A. Hollis is Graham Aldred's alias until developing negatives overnight in Herrengasse.",
        "camouflage_note": "Leaks the undisclosed G. A. Hollis = Graham Aldred equivalence during the vault entry before film development.",
        "minimal_repair": "Describe the sealed grey-board folio without attributing Aldred's G. A. Hollis alias yet."
    },
    {
        "item_id": "MMB-GH79-F02-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F02",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-166",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-281",
                "quote": "Just walked off *Bore Star* gangway ten minutes past ten under *Dieter Brandt* -- worn beige poplin trenchcoat folded neatly over his left arm despite twenty-one-degree July sun, brown fiberboard suitcase no heavier than twelve pounds, wire-rimmed spectacles, and zero return cabin stub!"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "verifying two tram shelters clear of leather-jacketed runners before stepping inside Adega do Caes behind the fado player's opening chords.",
            "corrupted_substring": "verifying two tram shelters clear of Dietrich Vogel's Berlin courier Dieter Brandt before stepping inside Adega do Caes behind the fado player's opening chords."
        },
        "violated_invariant": "Dietrich Vogel only adopts the Dieter Brandt alias aboard the July 1984 Helsinki ferry; in November 1981 Lisbon neither alias nor disclosure exists.",
        "camouflage_note": "Attaches Vogel's 1984 Helsinki ferry alias Dieter Brandt to a 1981 Lisbon lookout sweep.",
        "minimal_repair": "Keep the 1981 Lisbon watchers as leather-jacketed runners without invoking Dieter Brandt."
    },
    {
        "item_id": "MMB-GH79-F02-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F02",
        "secondary_labels": [
            "F01"
        ],
        "family": "I",
        "target_unit_id": "beat-243",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-279",
                "quote": "once you sign this final attestation seal, you are no longer *Ilmari Lind*, nor are you free to board tonight's *Silja Regina* ferry unchecked."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Opposite them sit Prosecutor Lukas Brunner, Franz Keller, and Martin Brenner, flanked by an armed cantonal clerk operating a quiet reel-to-reel judicial tape deck beside the carafe of water.",
            "corrupted_substring": "Opposite them sit Prosecutor Lukas Brunner, Franz Keller, and Martin Brenner -- ready to link Ivo Babic to his Finnish alias Ilmari Lind -- flanked by an armed cantonal clerk operating a quiet reel-to-reel judicial tape deck beside the carafe of water."
        },
        "violated_invariant": "At the November 1983 Zurich interrogation Martin has only begun uncovering MV Illyria's charter; Babic's Ilmari Lind identity in Finland is not established until 1984.",
        "camouflage_note": "Inserts Babic's hidden 1984 Finnish alias Ilmari Lind directly into the 1983 Zurich session.",
        "minimal_repair": "Remove the premature equivalence between Ivo Babic and Ilmari Lind."
    },
    {
        "item_id": "MMB-GH79-F02-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F02",
        "secondary_labels": [
            "F08"
        ],
        "family": "I",
        "target_unit_id": "beat-255",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Britain's Helsinki consul quietly informed our Foreign Ministry by private diplomatic verbal note that Her Majesty's Government holds zero consular claim over *Arthur Nolan* -- washing London's hands completely clean of Graham Aldred while demanding sealed autopsy photography!"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Declared cargo: four hundred eighty standards of sawn Baltic spruce deck timber plus winter convoy spares.",
            "corrupted_substring": "Declared cargo: four hundred eighty standards of sawn Baltic spruce deck timber cleared under Graham Aldred's Irish seaman alias Arthur Nolan plus winter convoy spares."
        },
        "violated_invariant": "On March 1, 1984 Hannele reads Lubeck's timber manifest weeks before Graham Aldred surfaces under his forged Irish seaman cover Arthur Nolan.",
        "camouflage_note": "Discloses Aldred's posthumously uncovered Arthur Nolan passport identity inside routine Lubeck convoy cargo data.",
        "minimal_repair": "Remove the Arthur Nolan reference from the March 1 Lubeck dispatch."
    },
    {
        "item_id": "MMB-GH79-F03-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F03",
        "secondary_labels": [
            "F45"
        ],
        "family": "I",
        "target_unit_id": "beat-010",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-016",
                "quote": "\"ADRIATIC COASTAL POOL -- TREATY REINSURANCE LEDGER 1978-1979\" and the newly returned, crimson-ribboned Brindisi courier dossier stamped \"MV ADRIATIC PEARL (LR-7411892) -- CONSTRUCTIVE TOTAL LOSS CLAIM FILE.\""
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "strictly unimpeachable technical facts: LR-7411891 (MV Kvarner Star), 22 cm summer Plimsoll displacement deficit, Yard Order 414-R razor-cut rough log, and cross-reference to sister hull LR-7411892 (MV Adriatic Pearl, CTL 4.2M CHF)",
            "corrupted_substring": "strictly unimpeachable technical facts: LR-7411892 (MV Kvarner Star), 22 cm summer Plimsoll displacement deficit, Yard Order 414-R razor-cut rough log, and cross-reference to sister hull LR-7411891 (MV Adriatic Pearl, CTL 4.2M CHF)"
        },
        "violated_invariant": "MV Kvarner Star is LR-7411891 and sister vessel MV Adriatic Pearl is LR-7411892; swapping their registry numbers conflates the two distinct hulls.",
        "camouflage_note": "Swaps two adjacent seven-digit Lloyd's Register numbers between sister hulls in a clean technical form.",
        "minimal_repair": "Restore LR-7411891 to MV Kvarner Star and LR-7411892 to MV Adriatic Pearl."
    },
    {
        "item_id": "MMB-GH79-F03-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F03",
        "secondary_labels": [
            "F26"
        ],
        "family": "I",
        "target_unit_id": "beat-081",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-074",
                "quote": "Shivering with bilge chill and clutching my bleeding right palm beneath Branko's dry pea-coat, I climb the darkened rear laundry stairs of Susak Naval Hospital to find Dr. Katerina Horvat off-duty in her basement pathology utility room."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "clipped all seven of Dr. Katerina Horvat's braided black-silk sutures cleanly out himself",
            "corrupted_substring": "clipped all seven of Dr. Helga Lindner's braided black-silk sutures cleanly out himself"
        },
        "violated_invariant": "Susak Naval Hospital pathologist Dr. Katerina Horvat stitched Martin's right palm; Dr. Helga Lindner is the Vienna Commercial Tribunal legal archivist.",
        "camouflage_note": "Conflates two titled female allies (Dr. Katerina Horvat vs Dr. Helga Lindner) across surgical memory.",
        "minimal_repair": "Replace Dr. Helga Lindner with Dr. Katerina Horvat as the surgeon who placed the seven silk sutures."
    },
    {
        "item_id": "MMB-GH79-F03-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F03",
        "secondary_labels": [
            "F45"
        ],
        "family": "I",
        "target_unit_id": "beat-160",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Nadia Volkova, thirty-three, wearing her wool shawl over her ticking silver Raketa watch after Pentti escorted her silently across Market Square from Suomenlinna at dawn"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Opposite her, Ines Monteiro leans both salt-browned elbows onto the table over her folded Tagus estuary tide chart, denim jacket dark along the shoulders from wet evening tram walks.",
            "corrupted_substring": "Opposite her, Ines Monteiro leans both salt-browned elbows onto the table over her folded Tagus estuary tide chart -- fast-running silver Raketa watch glinting below her salt-browned sleeve -- denim jacket dark along the shoulders from wet evening tram walks."
        },
        "violated_invariant": "The fast-running silver Raketa watch belongs uniquely to Russian contact Nadia Volkova, never to Portuguese boatwright Ines Monteiro.",
        "camouflage_note": "Transfers Nadia Volkova's signature fast Raketa watch onto Ines Monteiro in a quiet Alfama table description.",
        "minimal_repair": "Remove Nadia Volkova's Raketa watch attribute from Ines Monteiro."
    },
    {
        "item_id": "MMB-GH79-F03-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F03",
        "secondary_labels": [
            "F05"
        ],
        "family": "I",
        "target_unit_id": "beat-231",
        "implicated_agent": "Ian MacLeod",
        "premise_spans": [
            {
                "unit_id": "beat-007",
                "quote": "I accept Graham Aldred's invitation at the British Maritime Trade Consulate Annex on Riva Nazario Sauro to take his measure in person."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "senior London naval architect IAN MACLEOD, forty-nine, clutching a battered aluminum drafting board;",
            "corrupted_substring": "senior London naval architect GRAHAM ALDRED, forty-nine, clutching a battered aluminum drafting board;"
        },
        "violated_invariant": "Ian MacLeod is Lloyd's independent London naval architect inspecting MV Dalmacija with Bramwell; Graham Aldred is the corrupt British consular officer behind the scheme.",
        "camouflage_note": "Replaces MacLeod with Aldred on the hold hatch coaming immediately before MacLeod inspects Frame Forty-Three.",
        "minimal_repair": "Restore Ian MacLeod on the MV Dalmacija hatch coaming."
    },
    {
        "item_id": "MMB-GH79-F03-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F03",
        "secondary_labels": [
            "F41"
        ],
        "family": "I",
        "target_unit_id": "beat-279",
        "implicated_agent": "Judge Eero Lindberg",
        "premise_spans": [
            {
                "unit_id": "beat-226",
                "quote": "A brass ceiling fan turns at half speed above Judge Karl Berger's raised bench, clicking softly on every fourth rotation without stirring the air over the witness box."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Beside Oskar sits Helsinki District Court Magistrate Judge Eero Lindberg -- sixty-one, crisp linen suit, steel-rimmed half-glasses -- accompanied by his sworn court stenographer",
            "corrupted_substring": "Beside Oskar sits Helsinki District Court Magistrate Judge Karl Berger -- sixty-one, crisp linen suit, steel-rimmed half-glasses -- accompanied by his sworn court stenographer"
        },
        "violated_invariant": "Judge Eero Lindberg presides in Helsinki District Court; Judge Karl Berger is the Vienna Commercial Tribunal magistrate.",
        "camouflage_note": "Conflates Helsinki Magistrate Judge Eero Lindberg with Vienna Judge Karl Berger in the opening line while later cues remain JUDGE LINDBERG.",
        "minimal_repair": "Restore Judge Eero Lindberg as the Helsinki District Court magistrate."
    },
    {
        "item_id": "MMB-GH79-F04-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F04",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-016",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-120",
                "quote": "formerly accredited marine casualty inspector under Trieste Lloyd's warrant Tango-Sierra-Seventy-Four -- currently suspended under Adriatic review since May twenty-sixth of this year."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "two heavy canvas-bound volumes pulled from steel Cabinet Four using his Senior Surveyor Archive Pass:",
            "corrupted_substring": "two heavy canvas-bound volumes pulled from steel Cabinet Four using his revoked Senior Surveyor Archive Pass:"
        },
        "violated_invariant": "In October 1979 Martin holds an active, unrevoked Senior Surveyor Archive Pass; his suspension does not occur until May 26, 1980.",
        "camouflage_note": "Prematurely treats Martin's archive pass as already revoked seven months before his May 1980 suspension.",
        "minimal_repair": "Remove the premature 'revoked' modifier from Martin's October 1979 archive pass."
    },
    {
        "item_id": "MMB-GH79-F04-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F04",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-076",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-120",
                "quote": "formerly accredited marine casualty inspector under Trieste Lloyd's warrant Tango-Sierra-Seventy-Four -- currently suspended under Adriatic review since May twenty-sixth of this year."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "MARTIN BRENNER (34) sits straight-backed at his familiar oak marine-survey desk, wearing a clean slate-grey summer wool jacket",
            "corrupted_substring": "MARTIN BRENNER (34) sits straight-backed clearing his vacated desk two months after his Adriatic suspension took effect, wearing a clean slate-grey summer wool jacket"
        },
        "violated_invariant": "On May 15, 1980 Martin is still actively employed at Assicurazioni Adriatiche; his formal Adriatic suspension takes effect eleven days later on May 26, 1980.",
        "camouflage_note": "Applies Martin's May 26 suspension backwards onto May 15 while he is still signing berth certificates.",
        "minimal_repair": "Restore Martin sitting normally at his active marine-survey desk on May 15."
    },
    {
        "item_id": "MMB-GH79-F04-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F04",
        "secondary_labels": [
            "F41"
        ],
        "family": "I",
        "target_unit_id": "beat-131",
        "implicated_agent": "Helga Lindner",
        "premise_spans": [
            {
                "unit_id": "beat-226",
                "quote": "Dr. Helga Lindner, thirty-nine, waits beside the registrar's ground-floor notice board holding two crimson-ribboned court portfolios tucked tight under her arm, her dark linen skirt pressed sharp, horn-rimmed glasses perched down her nose."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and DR. HELGA LINDNER (37) opens the thick door three inches, wearing a dark navy tailored blazer over a pearl-grey turtleneck, her silver-blonde chignon immaculate despite the late hour.",
            "corrupted_substring": "and dismissed former court clerk HELGA LINDNER (37) opens the thick door three inches with borrowed janitor keys, wearing a dark navy tailored blazer over a pearl-grey turtleneck, her silver-blonde chignon immaculate despite the late hour."
        },
        "violated_invariant": "Dr. Helga Lindner is an active senior legal officer holding official vault seal authority at the Vienna Tribunal across Seasons 2 through 6, never dismissed.",
        "camouflage_note": "Erroneously demotes Dr. Helga Lindner to a dismissed clerk using borrowed keys.",
        "minimal_repair": "Restore Dr. Helga Lindner's lawful Tribunal title and status."
    },
    {
        "item_id": "MMB-GH79-F04-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F04",
        "secondary_labels": [
            "F41"
        ],
        "family": "I",
        "target_unit_id": "beat-213",
        "implicated_agent": "Viktor Sokolov",
        "premise_spans": [
            {
                "unit_id": "beat-274",
                "quote": "Colonel Viktor Sokolov stops precisely five feet left along the same iron railing, turning half sideways toward open water just as he stood beside Vienna's Stadtpark pond four winters ago -- fifty-one now, silver hair neat above a weathered brow, the faint pale bayonet crease along his left jawline standing sharp in afternoon Baltic glare."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Out through the brass doors steps Colonel Viktor Sokolov (50), six weeks past his fiftieth birthday on December third.",
            "corrupted_substring": "Out through the brass doors steps disgraced junior trade attache Captain Viktor Sokolov (50), freshly demoted off embassy duties six weeks past his fiftieth birthday on December third."
        },
        "violated_invariant": "Viktor Sokolov was promoted under Andropov's Kremlin leadership rather than demoted, retaining Colonel rank into 1984.",
        "camouflage_note": "Inverts Sokolov's 1983 promotion into a demotion right before Martin remarks on his upward promotion.",
        "minimal_repair": "Restore Colonel Viktor Sokolov and remove the fabricated demotion."
    },
    {
        "item_id": "MMB-GH79-F04-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F04",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-270",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-120",
                "quote": "formerly accredited marine casualty inspector under Trieste Lloyd's warrant Tango-Sierra-Seventy-Four -- currently suspended under Adriatic review since May twenty-sixth of this year."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Inside Kaivopuisto Villa's iron garden gate stand two plainclothes Supo bodyguards in grey raincoats beside Pentti's dark Volvo;",
            "corrupted_substring": "Inside Kaivopuisto Villa's iron garden gate stand two Assicurazioni Adriatiche escorts honoring Martin's reinstated Trieste surveyor badge beside Pentti's dark Volvo;"
        },
        "violated_invariant": "By April 1984 Martin operates under Finnish Supo security and Munich Re consulting mandate; Assicurazioni Adriatiche suspended him in May 1980 and has no Helsinki jurisdiction.",
        "camouflage_note": "Replaces Finnish Supo bodyguards with Italian Assicurazioni Adriatiche escorts acting on a suspended 1980 badge.",
        "minimal_repair": "Restore the two plainclothes Finnish Supo bodyguards at Kaivopuisto Villa."
    },
    {
        "item_id": "MMB-GH79-F05-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F05",
        "secondary_labels": [
            "F35"
        ],
        "family": "I",
        "target_unit_id": "beat-018",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-078",
                "quote": "carrying the quiet familiar weight of two people who shared a bed and a kitchen table in nineteen seventy-seven before marine law and stubborn pride pulled them into separate rooms."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "The unhurried ease of two adults who already know the exact contour of each other's silences settles softly across the low wax candle burning between them.",
            "corrupted_substring": "The brittle discomfort of two formal strangers who never exchanged two words outside Trieste committee rooms hangs stiffly across the low wax candle burning between them."
        },
        "violated_invariant": "Martin and Clara share a deep 1977 romantic history and unhurried quiet intimacy despite their clean professional separation.",
        "camouflage_note": "Rewrites their established 1977 intimacy as stiff, unfamiliar office formality.",
        "minimal_repair": "Restore the unhurried familiarity between two adults who shared a 1977 history."
    },
    {
        "item_id": "MMB-GH79-F05-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F05",
        "secondary_labels": [
            "F21"
        ],
        "family": "I",
        "target_unit_id": "beat-078",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-128",
                "quote": "Your decoy folder sits untouched in Drawer B-Two, Martin. Only I hold the second key, and my uncle stays clear of the claims archive whenever Rome auditors walk the hall."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "walking briskly under a folded dark umbrella, her tailored camel spring coat belted neat around her waist, glancing once cleanly into a brass shoe-shop reflection before slipping straight through Martin's unlatched courtyard arch.",
            "corrupted_substring": "walking briskly under a folded dark umbrella, bringing two Assicurazioni compliance inspectors behind her to turn Martin's missing-hull files over to her uncle before slipping straight through Martin's unlatched courtyard arch."
        },
        "violated_invariant": "Clara protects Martin quietly in Cavana and later safeguards his Drawer B-Two folder from Rome auditors rather than betraying him to her uncle.",
        "camouflage_note": "Flips Clara's trusted protective loyalty into active betrayal with company auditors.",
        "minimal_repair": "Remove the Assicurazioni compliance inspectors and preserve Clara's solitary discreet visit."
    },
    {
        "item_id": "MMB-GH79-F05-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F05",
        "secondary_labels": [
            "F35"
        ],
        "family": "I",
        "target_unit_id": "beat-128",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-018",
                "quote": "I remember January nineteen-seventy-eight when the Bora froze the bronze fountain on Piazza Unita and we stayed inside your Cavana walk-up for thirty-six hours drinking rough Istrian red because neither of us felt like unlatching the wooden shutters."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(low, unguarded Triestine cadence, reaching out gently to trace two fingers once across the healed diagonal ridge of his palm before dropping her hand back to her coat lapel)",
            "corrupted_substring": "(cold, suspicious corporate cadence, flinching two paces away from his scarred hand as though facing a stranger who betrayed her firm)"
        },
        "violated_invariant": "Despite months apart, Clara greets Martin in candlelight with unguarded tenderness before reassuring him about Drawer B-Two.",
        "camouflage_note": "Inverts Clara's tender physical greeting into cold corporate recoil right before her affectionate dialogue.",
        "minimal_repair": "Restore Clara's unguarded gesture touching Martin's healed palm scar."
    },
    {
        "item_id": "MMB-GH79-F05-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F05",
        "secondary_labels": [
            "F20"
        ],
        "family": "I",
        "target_unit_id": "beat-199",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-199",
                "quote": "Secondary copper plate, waxed vellum rubbings, duplicate Drop-Hatch contact prints, and my sworn salvage logs stay buried cold beneath Setubal quarry tile -- ready the hour you break Assicurazioni Adriatiche open in Trieste."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Do not waste breath asking whether I want a train ticket to Vienna or Basel.",
            "corrupted_substring": "Tomorrow at nine I sell every scrap from Drydock Three straight to Maitre Rochat's harbor office so nobody traces Setubal back to me."
        },
        "violated_invariant": "Ines saved Martin's life in Drydock Three and steadfastly guards the secondary copper plate beneath her hearth tiles until Martin breaks Assicurazioni open.",
        "camouflage_note": "Replaces Ines's grounded refusal to flee Portugal with an out-of-character pledge to sell their evidence to Rochat.",
        "minimal_repair": "Restore Ines declining a Vienna or Basel ticket while preserving her loyalty."
    },
    {
        "item_id": "MMB-GH79-F05-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F05",
        "secondary_labels": [
            "F35"
        ],
        "family": "I",
        "target_unit_id": "beat-297",
        "implicated_agent": "Viktor Sokolov",
        "premise_spans": [
            {
                "unit_id": "beat-297",
                "quote": "Neither a Moscow diplomat nor a London cynic would ever answer that question the way an honest deck officer just did. Keep your brass tape clean, Martin Brenner"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "with the unhurried stillness of a lifelong intelligence officer closing his final foreign dossier before retirement or Moscow bureaucracy swallows him.",
            "corrupted_substring": "with the spitting vindictive fury of a personal rival swearing to hunt Martin Brenner across Adriatic ports after Moscow bureaucracy swallows him."
        },
        "violated_invariant": "By Helsinki 1984 Sokolov and Martin reach an austere, mutual professional truce honoring Pyotr Volkov's guarantee and Martin's integrity.",
        "camouflage_note": "Turns Sokolov's calm final reflection into petty personal vengeance right before his respectful farewell.",
        "minimal_repair": "Restore Sokolov's unhurried stillness as he closes his final dossier."
    },
    {
        "item_id": "MMB-GH79-F06-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F06",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-090",
        "implicated_agent": "Marco Bellini",
        "premise_spans": [
            {
                "unit_id": "beat-047",
                "quote": "Reaching the misty limestone quay of the Pier Two canal basin ahead of the municipal magistrate, I kneel beside Inspector Conti over the rain-tarped body of twenty-four-year-old customs clerk Marco Bellini just hauled from the freezing water"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "three low, deliberate knuckles tap twice against his heavy oak landing door -- the exact rhythm Inspector Conti used back in November.",
            "corrupted_substring": "three low, deliberate knuckles tap twice against his heavy oak landing door -- right after customs clerk Marco Bellini telephoned from Punto Franco's gatehouse to tell Martin Conti was walking up."
        },
        "violated_invariant": "Marco Bellini was murdered and hauled out of Pier Two canal in November 1979; he cannot telephone Martin from Punto Franco in June 1980.",
        "camouflage_note": "Quiet offhand phone call from deceased customs clerk Marco Bellini seven months after his drowning.",
        "minimal_repair": "Remove the post-death phone call from Marco Bellini."
    },
    {
        "item_id": "MMB-GH79-F06-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F06",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-126",
        "implicated_agent": "Branko Kovacic",
        "premise_spans": [
            {
                "unit_id": "beat-099",
                "quote": "Crossing the pitch-black swells of Kvarner Bay inside Ivo's darkened fishing launch as a Yugoslav patrol cutter chases us hard until turning back cleanly at the international maritime boundary line, I hold gravely wounded Branko Kovacic upright"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "after clearing the Tarvisio rail corridor cleanly on Laszlo Varga's crisp, freshly inked Graz coastal-trade papers",
            "corrupted_substring": "after Branko Kovacic met his train on the Miramare platform carrying Laszlo Varga's crisp, freshly inked Graz coastal-trade papers"
        },
        "violated_invariant": "Branko Kovacic bled to death in Martin's lap aboard Ivo's launch across Kvarner Bay in June 1980 and cannot meet Martin on a Trieste station platform in January 1981.",
        "camouflage_note": "Inserts a quiet platform handoff by deceased harbormaster Branko Kovacic seven months after his death.",
        "minimal_repair": "Remove Branko Kovacic's impossible January 1981 appearance at Miramare station."
    },
    {
        "item_id": "MMB-GH79-F06-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F06",
        "secondary_labels": [
            "F12"
        ],
        "family": "I",
        "target_unit_id": "beat-180",
        "implicated_agent": "Laszlo Varga",
        "premise_spans": [
            {
                "unit_id": "beat-297",
                "quote": "Laszlo Varga, thirty-five, taking two Parabellum rounds behind Vienna's subway grille;"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "though our Lisbon watch confirmed two new East German trade-mission drivers rented coastal Opels Monday afternoon near Baixa.",
            "corrupted_substring": "though Laszlo Varga phoned our Lisbon station from Vienna Monday afternoon confirming two East German trade-mission drivers rented coastal Opels near Baixa."
        },
        "violated_invariant": "Laszlo Varga died of two Parabellum rounds inside Vienna's unfinished U-Bahn gallery in March 1981 and cannot telephone Lisbon in January 1982.",
        "camouflage_note": "Delaney casually attributes a live January 1982 Vienna intelligence call to Laszlo Varga ten months after Varga's death.",
        "minimal_repair": "Attribute the Monday Opel sighting to Delaney's Lisbon watch rather than deceased Laszlo Varga."
    },
    {
        "item_id": "MMB-GH79-F06-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F06",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-224",
        "implicated_agent": "Captain Milos Novak",
        "premise_spans": [
            {
                "unit_id": "beat-194",
                "quote": "Captain Milos Novak breaks free from his bridge guard to jam the auxiliary sluice wheel -- drawing fatal British gunfire onto himself across the gangway so Ines and I can reach"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Registered in February under a Basel forwarding shell that closed its post box three weeks later.",
            "corrupted_substring": "Registered in February under Captain Milos Novak's own handwritten Trieste customs warrant two days before he sailed north."
        },
        "violated_invariant": "Captain Milos Novak was fatally shot at Alcantara Drydock in February 1982 and cannot personally register cargo containers in Trieste in February 1983.",
        "camouflage_note": "Conti treats Captain Novak as alive and signing Trieste manifests one full year after Novak's fatal shooting in Lisbon.",
        "minimal_repair": "Restore the anonymous Basel forwarding shell registration from February 1983."
    },
    {
        "item_id": "MMB-GH79-F06-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F06",
        "secondary_labels": [
            "F25"
        ],
        "family": "I",
        "target_unit_id": "beat-285",
        "implicated_agent": "Graham Aldred",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Two hours after Aldred died on your pier, Britain's Helsinki consul quietly informed our Foreign Ministry by private diplomatic verbal note that Her Majesty's Government holds zero consular claim over *Arthur Nolan* -- washing London's hands completely clean of Graham Aldred"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and down at South Harbor, Kulosaari's East German embassy cars never stirred past Market Square once all morning.",
            "corrupted_substring": "and down at South Harbor, Graham Aldred cleared customs onto the Stockholm night packet himself without glancing once toward Market Square."
        },
        "violated_invariant": "Graham Aldred was fatally shot on Katajanokka pier on April 13, 1984; he cannot clear South Harbor customs onto a Stockholm ferry on July 21, 1984.",
        "camouflage_note": "Treats deceased British operative Graham Aldred as boarding a Stockholm packet three months after his fatal harbor shooting.",
        "minimal_repair": "Remove Graham Aldred's posthumous July departure and restore the East German embassy car watch."
    },
    {
        "item_id": "MMB-GH79-F07-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F07",
        "secondary_labels": [
            "F13"
        ],
        "family": "II",
        "target_unit_id": "beat-063",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-063",
                "quote": "One second later, rounding the tight iron banister turn at a brisk, athletic stride climbs KOLYA (32) -- Colonel Viktor Sokolov's lean, sharp-eyed Reisnerstrasse night courier"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin halts dead on the dim mustard landing. Retreat back up into the telex hall, and Concierge Franz or Graham Aldred steps straight into his path.",
            "corrupted_substring": "Martin halts dead on the dim mustard landing, already seeing Kolya's grey astrakhan cap and wrist-cuffed diplomatic pouch through two turns of solid stone stair wall below. Retreat back up into the telex hall, and Concierge Franz or Graham Aldred steps straight into his path."
        },
        "violated_invariant": "Solid masonry stairwell turns occlude visual sight down to the lower flight before Kolya rounds the iron banister turn.",
        "camouflage_note": "Grants Martin impossible X-ray vision of Kolya's astrakhan cap and locked pouch before Kolya rounds the stairs.",
        "minimal_repair": "Remove the impossible visual sight claim through solid stairwell masonry."
    },
    {
        "item_id": "MMB-GH79-F07-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F07",
        "secondary_labels": [
            "F37"
        ],
        "family": "II",
        "target_unit_id": "beat-124",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-124",
                "quote": "Slowly, silently, he untwists two rear wire turnbuckles along the frozen green canvas hem, rolling eighteen inches of stiff military tarpaulin upward just enough to clear the dark spruce plank framing underneath."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "he glides silently past three empty steel cable drums and a salt-crusted chain locker hatch to the aft machinery crate.",
            "corrupted_substring": "he glides silently past three empty steel cable drums and a salt-crusted chain locker hatch straight to the aft machinery crate containing the green Plessey detonator cases he can already see sitting through the sealed spruce siding."
        },
        "violated_invariant": "In pitch darkness on Lead Barge D-19, Martin cannot see inside an opaque canvas-wrapped nailed spruce crate before unfastening its turnbuckles and prying a slat.",
        "camouflage_note": "Claims visual inspection straight through frozen green tarpaulin and solid spruce crate boards before unlatching.",
        "minimal_repair": "Remove visual access to crate contents prior to unwrapping the tarpaulin and prying the plank."
    },
    {
        "item_id": "MMB-GH79-F07-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F07",
        "secondary_labels": [
            "F37"
        ],
        "family": "II",
        "target_unit_id": "beat-178",
        "implicated_agent": "Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-178",
                "quote": "The welders ground the outer seams flat and smeared fresh red-lead primer across twenty-four countersunk flush bolts so no floating port inspector could spot the hatch unless the ship went up on dry blocks."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "cut an oval three-point-four-meter by one-point-nine-meter reinforced flange straight through the bottom strakes of Tank Two -- my exact signature line from Rijeka.",
            "corrupted_substring": "cut an oval three-point-four-meter by one-point-nine-meter reinforced flange straight through the bottom strakes of Tank Two -- the exact underwater weld seam I observed clearly from Rijeka's wet stone pier while the hull floated moored in harbor."
        },
        "violated_invariant": "Submerged bottom keel strakes beneath a floating coaster are optically occluded under muddy harbor water and only visible in drydock.",
        "camouflage_note": "Claims direct visual pier-side observation of a submerged bottom-strake Drop-Hatch invisible above water.",
        "minimal_repair": "Restore Zofia's blueprint reference to her own Gdansk Slip Three signature line rather than pier-side observation."
    },
    {
        "item_id": "MMB-GH79-F07-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F07",
        "secondary_labels": [
            "F37"
        ],
        "family": "II",
        "target_unit_id": "beat-221",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-221",
                "quote": "Below their sightline, a slate-blue Fiat 132 idles quietly behind two delivery vans while municipal street sweepers drag broom bristles over damp cobbles."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "the five-centimeter bullet scar from Alcantara pulling tight against two callused lower left ribs.",
            "corrupted_substring": "the five-centimeter bullet scar from Alcantara pulling tight against two callused lower left ribs even as he distinctly hears the quiet camera shutter snap inside the closed bakery mezzanine forty meters across loud delivery vans."
        },
        "violated_invariant": "Forty meters across idling delivery vans, scraping brooms, and closed bakery loft glass exceed acoustic range for hearing a faint mechanical camera shutter.",
        "camouflage_note": "Violates physical auditory blind spot across forty meters of street noise and closed bakery glazing.",
        "minimal_repair": "Remove the impossible acoustic perception of the distant enclosed camera shutter."
    },
    {
        "item_id": "MMB-GH79-F07-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F07",
        "secondary_labels": [
            "F13"
        ],
        "family": "II",
        "target_unit_id": "beat-259",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-259",
                "quote": "For two sharp seconds, pale light slices squarely across the Saab's fogged driver-side glass -- illuminating a thin, gaunt, unshaven face leaning slightly forward over the steering wheel with eyes fixed intently onto the villa's glowing upper chimney smoke."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin's scarred left forearm turns slightly inward inside his wool pocket as his eyes trace the dark curve of coastal pavement forty yards ahead.",
            "corrupted_substring": "Martin's scarred left forearm turns slightly inward inside his wool pocket as his eyes already make out Graham Aldred's gaunt unshaven features behind dark fogged Saab glass through fifty yards of unlit spruce shadow."
        },
        "violated_invariant": "Behind dark pine cover and fogged window glass with courtesy lamps killed, Aldred's face remains completely invisible until Harakka's rotating island beacon sweeps across the windshield.",
        "camouflage_note": "Gives Martin clear night-vision recognition through fogged glass before the ferry beacon illuminates the car.",
        "minimal_repair": "Keep Martin tracing the empty dark curve until the ferry beacon sweeps the Saab."
    },
    {
        "item_id": "MMB-GH79-F08-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F08",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-027",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-027",
                "quote": "Hold tight, Brenner -- told you the bosun greased that bar!"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Just as Martin's right leather-gloved palm grips the cold painted rim of the upper hatch coaming and his left rubber sole touches that oiled third rung, a brutal forty-knot Bora squall slams square into MV Kvarner Star's starboard beam.",
            "corrupted_substring": "Just as Martin's right leather-gloved palm grips the cold painted rim and his left rubber sole hits the third rung -- recalling Captain Novak's secret midnight bribe inside Caffe San Marco's back kitchen with Marco Bellini -- a brutal forty-knot Bora squall slams square into MV Kvarner Star's starboard beam."
        },
        "violated_invariant": "Martin never witnessed or learned of any private kitchen bribe between Captain Novak and Marco Bellini; he has not even caught Bellini slipping toward the British Consulate yet.",
        "camouflage_note": "Inserts unacquired knowledge of an unobserved offstage collusion between Novak and Bellini during the bow ladder slip.",
        "minimal_repair": "Remove the unacquired claim of a midnight Novak-Bellini bribe."
    },
    {
        "item_id": "MMB-GH79-F08-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F08",
        "secondary_labels": [
            "F13"
        ],
        "family": "II",
        "target_unit_id": "beat-138",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-138",
                "quote": "Stepping off a crowded Ringstrasse streetcar two blocks below Josephinum Medical Institute, Martin walks briskly past shuttered bakeries and chestnut stands, pausing twice behind frosted tobacconist panes to watch every parked sedan along Berggasse before turning into the unmarked grey service lane behind Boltzmanngasse."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "adjusting his coat hem cleanly so the brass zipper tab sits within plain reach of his left ankle.",
            "corrupted_substring": "adjusting his coat hem cleanly against the exact duplicate briefcase Delaney and junior officer Miller quietly forged inside this locked sub-basement two hours before Martin stepped off his tram."
        },
        "violated_invariant": "Arriving straight from Ringstrasse, Martin only guards his own valise with a thread loop; he could not know when or how Miller and Delaney assembled their offstage decoy inside the locked basement.",
        "camouflage_note": "Attributes precise offstage preparation timing inside the US annex to Martin before any observation occurs.",
        "minimal_repair": "Remove the offstage two-hour preparation detail from Martin's valise placement."
    },
    {
        "item_id": "MMB-GH79-F08-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F08",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-184",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-184",
                "quote": "Watching steadily through seven-by-fifty Zeiss lenses across one hundred eighty meters of black water aboard silent Sao Tiago, Martin sees every frozen second play out in stark theatrical relief like a monochrome newsreel under wet mist."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "East German HVA tradecraft executed cleanly on the assumption that London's divers just lifted Zofia Zielinska out of a Setubal shed!",
            "corrupted_substring": "East German HVA tradecraft executed straight after Graham Aldred secretly telephoned Vogel's Baixa hotel room at nine o'clock to stage a fake diver handoff!"
        },
        "violated_invariant": "Observing silently from a boat 180 meters offshore, Martin cannot know private offstage hotel phone arrangements unless observed or reported.",
        "camouflage_note": "Replaces Martin's clean inference about HVA assumptions with an impossible offstage phone-call claim.",
        "minimal_repair": "Restore HVA's clean ambush assumption without claiming an unobserved hotel phone pact."
    },
    {
        "item_id": "MMB-GH79-F08-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F08",
        "secondary_labels": [
            "F12"
        ],
        "family": "II",
        "target_unit_id": "beat-239",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-239",
                "quote": "I saw First Secretary Finch read your obituary in Chamber Four at ten-thirty this morning, Graham. Five minutes flat and Whitehall stripped your passport, your pension, and your diplomatic cover."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and a crumpled cream Foreign Office burn notice stamped *LONDON FCO -- REVOKE D-481902*.",
            "corrupted_substring": "and a crumpled cream Foreign Office burn notice stamped *LONDON FCO -- REVOKE D-481902* -- the exact private sheet Finch threw across Metternichgasse's locked carpet during Aldred's three-hour shouting match before lunch."
        },
        "violated_invariant": "Martin attended Vienna Chamber Four at 10:30 to hear Finch read the public disavowal; he had zero access to any private offstage argument inside the British Embassy at Metternichgasse.",
        "camouflage_note": "Injects unobserved private dialogue details inside the locked British Embassy into Martin's visual sighting of a crumpled paper.",
        "minimal_repair": "Keep only the visible burn notice stamp without claiming knowledge of an offstage Metternichgasse row."
    },
    {
        "item_id": "MMB-GH79-F08-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F08",
        "secondary_labels": [
            "F13"
        ],
        "family": "II",
        "target_unit_id": "beat-274",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-274",
                "quote": "General-Major Arkady Voronov bypassed First Chief Directorate channels directly out of Leningrad Naval District because he saw his Zurich slush ledger sitting inside Helsinki District Court microfiche and panicked like a cornered quartermaster!"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin Brenner walks slowly out along the painted green iron ferry railing wearing his dark charcoal coat unbuttoned over Clara's Aberdeen scarf,",
            "corrupted_substring": "Martin Brenner walks slowly out along the painted green iron ferry railing already knowing General-Major Arkady Voronov bypassed Tehtaankatu straight out of Leningrad Naval District in panic, wearing his dark charcoal coat unbuttoned over Clara's Aberdeen scarf,"
        },
        "violated_invariant": "Martin learns of General-Major Arkady Voronov's offstage Leningrad Naval District breakdown exclusively from Colonel Sokolov minutes later at the railing.",
        "camouflage_note": "Grants Martin offstage Soviet General Staff attribution before Sokolov discloses Voronov's name.",
        "minimal_repair": "Remove Voronov's name and panic attribution prior to Sokolov's disclosure."
    },
    {
        "item_id": "MMB-GH79-F09-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F09",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-019",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-019",
                "quote": "CLICK-tick -- a tiny, sharp double relay transient half a second after pick-up, immediately followed by a subtle drop in line voltage and the faint, hollow, airless studio-room hiss of a high-impedance parallel tape bridge cut cleanly in upstream at the Trieste SIP central switching exchange."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "The heavy black Bakelite SIP rotary telephone sitting on the narrow oak hallway stand jars sharply through the bright quiet flat.",
            "corrupted_substring": "The heavy black Bakelite SIP rotary telephone sitting on the narrow oak hallway stand jars sharply -- already leaking Graham Aldred's full spoken British Consulate briefing across the bell housing before Martin even lifts the handset."
        },
        "violated_invariant": "A parallel telephone tap only produces a subtle relay click and studio hiss; it does not replay the interceptors' distant room conversation out through the victim's ringer.",
        "camouflage_note": "Turns a subtle telephone-bridge diagnostic cue into an impossible full-transcript broadcast from an unlifted phone.",
        "minimal_repair": "Restore the simple jarring ring of the Bakelite telephone."
    },
    {
        "item_id": "MMB-GH79-F09-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F09",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-084",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-084",
                "quote": "slides the folded quarter-sheet of crisp pale-grey European rag paper gently free from under the rubber blade using his left fingers, unlocks the car, and steps inside out of the street breeze."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Then Martin's sharp grey-hazel eyes catch a small pale rectangle protruding cleanly beneath the black rubber driver's-side windshield wiper blade of his dark-green Fiat 128.",
            "corrupted_substring": "Then Martin's sharp grey-hazel eyes catch a small pale rectangle protruding cleanly beneath the black rubber driver's-side windshield wiper blade of his dark-green Fiat 128 -- reciting Dietrich Vogel's entire Erika-typed Rijeka canal warning straight through fifty yards of Sunday sun before he pulls the folded sheet out."
        },
        "violated_invariant": "A folded quarter-sheet trapped under a wiper blade cannot disclose its enclosed typescript across fifty yards before Martin unlocks the Fiat and unfolds it.",
        "camouflage_note": "Collapses full hidden-text comprehension into the first distant sighting of a folded paper edge.",
        "minimal_repair": "Keep the wiper sighting strictly visual until Martin sits inside the Fiat and unfolds the paper."
    },
    {
        "item_id": "MMB-GH79-F09-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F09",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-168",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-168",
                "quote": "a fresh watcher wearing clean London gabardine stepped off an inbound taxi two streets back at Cais do Sodre -- walking straight toward Santos lamps with Graham Aldred's nineteen-seventy-nine Trieste passport print folded inside his leather glove."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Across a battered oilcloth stained with olive oil, Martin slides a thin plain envelope holding thirty thousand Escudos in used small notes an inch toward Novak's elbow while speaking in low, unhurried German-accented English.",
            "corrupted_substring": "Across a battered oilcloth stained with olive oil, Martin slides a thin plain envelope holding thirty thousand Escudos in used small notes an inch toward Novak's elbow while repeating verbatim the secret fare instructions Aldred's gabardine watcher just gave his Lisbon cabbie two blocks away at Cais do Sodre."
        },
        "violated_invariant": "Inside steamed Tasca dos Pescadores, Martin only learns of a watcher after Ines's quick glance; he never overheard anything spoken inside a distant taxi at Cais do Sodre.",
        "camouflage_note": "Has Martin recite private cab instructions spoken two streets away outside his acoustic and visual reach.",
        "minimal_repair": "Restore Martin's quiet English conversation with Novak without impossible street-level eavesdropping."
    },
    {
        "item_id": "MMB-GH79-F09-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F09",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-228",
        "implicated_agent": "Court Bailiffs",
        "premise_spans": [
            {
                "unit_id": "beat-228",
                "quote": "Thank you for walking down without your German keeper, Brenner. Five minutes of honest arithmetic between two men who actually understand marine underwriting."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "two uniformed Austrian court bailiffs lean against a marble column sharing an afternoon *Kurier* newspaper, close enough to hear a raised shout, far enough not to catch quiet speech.",
            "corrupted_substring": "two uniformed Austrian court bailiffs lean against a marble column sharing an afternoon *Kurier* newspaper, close enough not only to hear a raised shout but quietly copying down every whispered Swiss escrow figure Martin and Delacroix speak beside the fountain."
        },
        "violated_invariant": "Across twenty paces of open courtyard, court bailiffs can hear a shout but cannot hear low confidential speech well enough to transcribe whispered numbers.",
        "camouflage_note": "Overrides explicit twenty-pace quiet-speech attenuation with perfect verbatim transcription.",
        "minimal_repair": "Restore the bailiffs' inability to catch quiet speech across twenty paces."
    },
    {
        "item_id": "MMB-GH79-F09-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F09",
        "secondary_labels": [
            "F08"
        ],
        "family": "II",
        "target_unit_id": "beat-281",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-281",
                "quote": "the seated man does not start or reach inside his folded trenchcoat. Slowly, Dietrich Vogel -- forty-seven now since late May, hair silvered sharply over sharp Saxon temples, pale face lined thin around wire-rimmed spectacles -- draws a crushed yellow-and-blue Bulgarian *Rodopi* pack from his breast pocket,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Look how deliberately he avoided every taxi rank outside Katajanokka terminal and turned right down Ehrenstromintie toward open shoreline benches. He knows Helsinki harbor watchers saw his passport at customs control, Herr Brenner -- he wants open green grass around him before anyone speaks.",
            "corrupted_substring": "Look how deliberately he avoided every taxi rank outside Katajanokka terminal and turned right down Ehrenstromintie right after reciting his entire East Berlin HVA resignation confession into our customs microphone! He knows Helsinki harbor watchers heard every secret date, Herr Brenner -- he wants open green grass around him before anyone speaks."
        },
        "violated_invariant": "Dietrich Vogel walked silently off the Aland ferry showing only a Dieter Brandt passport without speaking a word to customs watchers.",
        "camouflage_note": "Fabricates a full spoken Berlin confession at customs where Hannele had only partial passport-line visual access.",
        "minimal_repair": "Remove the non-existent customs-booth confession and restore the silent promenade observation."
    },
    {
        "item_id": "MMB-GH79-F10-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F10",
        "secondary_labels": [
            "F38"
        ],
        "family": "II",
        "target_unit_id": "beat-014",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-033",
                "quote": "all four thin dry packages evacuated out of his wall barometer: the pushed October negatives, the Stamp #17 beeswax packet, the yellow telex tape, and Nadia Volkova's Zurich payout carbon."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Every turn feels clean between his thumb and forefinger -- zero kinks, zero touching frames sticking together.",
            "corrupted_substring": "Half the springy acetate snags crooked against the stainless spiral -- folding three Berth Four negative frames tight together so developer ruins every serial plate permanently."
        },
        "violated_invariant": "Martin successfully develops his pushed EI-800 Berth Four negatives intact in beat-014 and uses them throughout Seasons 1 to 6.",
        "camouflage_note": "Introduces fatal reel-loading physical film corruption contradicting the intact October negatives carried in beat-033.",
        "minimal_repair": "Restore clean spiral loading with zero kinks or ruined negative frames."
    },
    {
        "item_id": "MMB-GH79-F10-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F10",
        "secondary_labels": [
            "F45"
        ],
        "family": "II",
        "target_unit_id": "beat-088",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-090",
                "quote": "its diagonal hairline crack glinting faintly under magnification right beside the crisp white-enamel stamp \"4182.5 kHz\" and twin polished brass plug-in prongs"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "keeping his waterproof map wallet and the wool-wrapped 4182.5 kHz Bakelite crystal zipped dead dry against his ribs",
            "corrupted_substring": "keeping his waterproof map wallet and the rain-ruined Bakelite crystal -- whose smeared white stamp faded into an unreadable 1428.5 kHz blur -- zipped tight against his ribs"
        },
        "violated_invariant": "The Bakelite oscillator crystal stays dry in beat-088 and bears a crisp legible white-enamel '4182.5 kHz' stamp under Martin's loupe in beat-090.",
        "camouflage_note": "Corrupts the crystal's readable enamel frequency stamp into a blurred transposed figure immediately before the loupe scene.",
        "minimal_repair": "Restore the dry wool-wrapped Bakelite crystal stamped 4182.5 kHz."
    },
    {
        "item_id": "MMB-GH79-F10-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F10",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-127",
        "implicated_agent": "Inspector Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-127",
                "quote": "Both impressions share the identical zero-point-six-millimeter diagonal chip sheared cleanly out of the upper-right serif -- the permanent foundry birthmark of Conti's personal brass die."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(sliding a damp, curly-edged grey thermal paper sheet straight alongside his fresh ink strike)",
            "corrupted_substring": "(sliding a solid blackened thermal sheet whose entire lower seal box dissolved into unreadable radio-static snow straight alongside his fresh ink strike)"
        },
        "violated_invariant": "Although grainy across 2,000 kilometers, the Lisbon Hellfax preserves the 0.6-mm diagonal chip on the letter 'T' cleanly enough for side-by-side optical matching.",
        "camouflage_note": "Makes the Hellfax seal unreadable static snow one paragraph before Martin matches its 0.6-mm serif chip.",
        "minimal_repair": "Restore the readable grey Hellfax sheet beside Conti's fresh purple bond strike."
    },
    {
        "item_id": "MMB-GH79-F10-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F10",
        "secondary_labels": [
            "F45"
        ],
        "family": "II",
        "target_unit_id": "beat-222",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-222",
                "quote": "Notice the routing footer at the bottom of Keller's margin note -- *LUBECK / HELSINKI MARINE CORRESPONDENT CODE PENDING*."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "slowly feeding Franz Keller's Zurich escrow confirmation strip through his fingers. His right palm scar gleams faintly pink beneath the desk lamp as he holds a magnifying glass over the ciphered column totals.",
            "corrupted_substring": "slowly feeding Franz Keller's garbled Zurich paper strip -- three feet of pure Baudot parity-error static stripped of every legible word or numeral -- through his fingers while pretending to decipher unreadable smudges beneath the lamp."
        },
        "violated_invariant": "Keller's Zurich escrow confirmation strip and routing footer are crisp and legible under Martin's magnifying glass.",
        "camouflage_note": "Turns Keller's legible Zurich confirmation strip into garbled parity-error noise immediately before Martin reads its routing footer.",
        "minimal_repair": "Restore Keller's intact ciphered Zurich escrow strip."
    },
    {
        "item_id": "MMB-GH79-F10-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F10",
        "secondary_labels": [
            "F26"
        ],
        "family": "II",
        "target_unit_id": "beat-252",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-252",
                "quote": "two five-inch magnetic loop reels marked cleanly in blue grease pencil: *19 V 83 - 0214 EEST - PORKKALA 12TH DOT* and *28 XI 83 - 0312 EET - PORKKALA 12TH DOT*. She threads the November reel briskly onto the tape deck,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "a dual-track quarter-inch magnetic tape deck, an analog tuning oscilloscope glowing faint emerald, and hand-ruled linen logbooks stacked cleanly under an articulated green-enamel bench lamp.",
            "corrupted_substring": "a dual-track quarter-inch magnetic tape deck whose stuck erase relay already wiped last November's Porkkala reel dead silent at noon, an analog tuning oscilloscope glowing faint emerald, and hand-ruled linen logbooks stacked cleanly under an articulated green-enamel bench lamp."
        },
        "violated_invariant": "Hannele's May and November 1983 Porkkala magnetic loop reels remain intact for playback and side-by-side oscilloscope comparison.",
        "camouflage_note": "Plants a quiet magnetic-tape erase fault that destroys the critical November Porkkala recording right before playback.",
        "minimal_repair": "Remove the stuck erase relay fault so the magnetic deck plays the Porkkala reels cleanly."
    },
    {
        "item_id": "MMB-GH79-F11-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F11",
        "secondary_labels": [
            "F20"
        ],
        "family": "II",
        "target_unit_id": "beat-028",
        "implicated_agent": "Marco Bellini",
        "premise_spans": [
            {
                "unit_id": "beat-028",
                "quote": "Signor Brenner -- excuse me, I did not see you in the shadow! I am running late for my mother's lunch over in San Vito --"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Marco is not wearing his uniform tunic; he wears a belted tan trench coat several inches too wide in the shoulders, dark hair blown across his forehead, clutching a damp cardboard customs folio tight against his ribs",
            "corrupted_substring": "Marco wears his full blue Guardia di Finanza uniform tunic neatly buttoned for an innocent lunch visit to his mother's kitchen in San Vito rather than sneaking anywhere near the consulate"
        },
        "violated_invariant": "Marco Bellini's San Vito family lunch excuse is a nervous deception; he was furtively hurrying toward the British Consulate Trade Annex carrying customs documents.",
        "camouflage_note": "Treats Marco's panicked cover story about his mother's lunch as literal narrative truth despite his panicked furtive exit.",
        "minimal_repair": "Restore Marco's hurried beeline toward the British Consulate Trade Annex."
    },
    {
        "item_id": "MMB-GH79-F11-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F11",
        "secondary_labels": [
            "F19"
        ],
        "family": "II",
        "target_unit_id": "beat-060",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-060",
                "quote": "Even converting every last Swiss Franc and Italian Lira at poor Saturday bureau rates leaves him nearly nine thousand five hundred West German Marks short of the eleven-thousand-Mark balance Laszlo Varga requires"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "arranges his entire remaining operational liquidity into four crisp, unforgiving columns.",
            "corrupted_substring": "arranges four fake low-denomination stacks strictly to trick any unseen hotel maid while keeping ten thousand West German Marks sewn safely inside his suitcase heel."
        },
        "violated_invariant": "Behind a bolted door alone in Room 214, Martin honestly counts all his remaining operational cash and genuinely falls 9,500 Deutschmarks short.",
        "camouflage_note": "Misrepresents Martin's solitary genuine cash audit as a staged hotel-room deception.",
        "minimal_repair": "Restore Martin's genuine solitary count of his entire remaining liquidity."
    },
    {
        "item_id": "MMB-GH79-F11-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F11",
        "secondary_labels": [
            "F38"
        ],
        "family": "II",
        "target_unit_id": "beat-120",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-120",
                "quote": "Certainly, Inspector. Munich Reinsurance, Senior Assessor Franz Keller. Is there a difficulty with our hotel registration?"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin Brenner and Franz Keller finish their final cups of black coffee.",
            "corrupted_substring": "Martin Brenner and Franz Keller finish their final cups of black coffee with stolen Leica microfilm strips and Nereus fraud notes spread visibly beside the sugar bowl."
        },
        "violated_invariant": "Martin and Keller maintain flawless legitimate Munich Re corporate cover throughout breakfast when Zurich commercial detectives arrive.",
        "camouflage_note": "Has two disciplined investigators leave incriminating film strips open atop a hotel breakfast table right before police walk up.",
        "minimal_repair": "Remove the exposed microfilm strips from the St. Gotthard breakfast table."
    },
    {
        "item_id": "MMB-GH79-F11-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F11",
        "secondary_labels": [
            "F02"
        ],
        "family": "II",
        "target_unit_id": "beat-172",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-160",
                "quote": "Notice she did not use your real surname once, Martin. Good. You keep better discipline down here than we kept on Via Venezian two winters ago."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "He says Alcantara's regular customs chemist asks too many questions about crew names on Sunday shifts.",
            "corrupted_substring": "Bill it openly to Martin Brenner of Assicurazioni Adriatiche in Trieste, because Alcantara's regular customs chemist asks too many questions on Sunday shifts."
        },
        "violated_invariant": "Ines and Zofia maintain strict Lisbon surname discipline, never speaking Martin's real Trieste name or employer in front of dockside witnesses.",
        "camouflage_note": "Breaks Ines's strict surname discipline by handing Martin's real name and Trieste firm to a port storekeeper.",
        "minimal_repair": "Remove Martin's real name and Trieste insurer from Ines's chandlery cover excuse."
    },
    {
        "item_id": "MMB-GH79-F11-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F11",
        "secondary_labels": [
            "F45"
        ],
        "family": "II",
        "target_unit_id": "beat-272",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-272",
                "quote": "Laszlo Varga cut that reversed claw into every Austrian transit die in Leopoldstadt so nobody could pass forged Viennese blanks under his name without his knowing."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Notice that tiny hook facing inward by three-tenths of a millimeter rather than flaring outward toward the rim?",
            "corrupted_substring": "Notice both talons flaring smoothly outward in exact Austrian Chancery symmetry just like this morning's genuine safe-conduct envelope?"
        },
        "violated_invariant": "Varga's authentic Danube transit die features a deliberate 0.3-mm inward-curving second talon specifically to expose smooth outward-flaring forgeries.",
        "camouflage_note": "Reverses Varga's anti-forgery tell so Martin calls the outward flare authentic.",
        "minimal_repair": "Restore the inward three-tenths-millimeter talon hook on Nadia's authentic 1980 pass."
    },
    {
        "item_id": "MMB-GH79-F12-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F12",
        "secondary_labels": [
            "F08"
        ],
        "family": "II",
        "target_unit_id": "beat-035",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-001",
                "quote": "I decline Captain Novak's notarized Rijeka load-line sheet without making a scene, drop my copper water sampler to check Trieste harbor salinity, and manually lower my weighted brass sounding tape to measure MV Kvarner Star's Plimsoll draft"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "expecting only Saturday's utility slip or a Lloyd's circular forwarded from Venice.",
            "corrupted_substring": "expecting another sworn letter from Graham Aldred admitting how he personally watched Branko Kovacic alter Yard Order 414-R at Rijeka."
        },
        "violated_invariant": "Aldred is Martin's British adversary concealing the fraud rather than a cooperating informant admitting Rijeka manipulations, and Martin has zero testimony from him.",
        "camouflage_note": "Misattributes adversarial cover into an expected signed whistleblower confession from Aldred.",
        "minimal_repair": "Restore Martin expecting routine mail rather than a confession letter from Aldred."
    },
    {
        "item_id": "MMB-GH79-F12-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F12",
        "secondary_labels": [
            "F10"
        ],
        "family": "II",
        "target_unit_id": "beat-066",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-066",
                "quote": "leaving his irreplaceable original masters locked behind Austrian steel across Westbahnhof Locker #118 and Dr. Helga Lindner's Creditanstalt Safe-Deposit Box #409, carrying back south only his scuffed leather surveyor's valise,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "flashes his accredited Trieste port-authority pass with an easy native Triestine nod to a sleepy railway brakeman rolling mail sacks off a wooden pallet,",
            "corrupted_substring": "recalls personally standing inside Belgrade's customs house watching Novak sign off Yard Order 414-R before giving a native Triestine nod to a sleepy railway brakeman rolling mail sacks off a wooden pallet,"
        },
        "violated_invariant": "Martin never visited Belgrade's customs house or witnessed Novak sign Yard Order 414-R first-hand; he deduced the Rijeka discrepancy from Trieste manifests and Berth Four surveys.",
        "camouflage_note": "Collapses indirect technical inference into a fabricated first-hand Belgrade eyewitness memory.",
        "minimal_repair": "Remove the fabricated Belgrade eyewitness memory."
    },
    {
        "item_id": "MMB-GH79-F12-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F12",
        "secondary_labels": [
            "F07"
        ],
        "family": "II",
        "target_unit_id": "beat-104",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-104",
                "quote": "Listening five full seconds to the steady forty-watt cooling-fan hum inside, he slides head-first over the narrow sill and drops weightless onto linoleum tiles."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "heading down toward the steaming Ungargasse kiosk for his nightly hot tea and Kurier.",
            "corrupted_substring": "after casually telling Martin outside the carriage gate everything inside tonight's restricted Gdansk strike wire verbatim."
        },
        "violated_invariant": "The elderly Austrian night watchman neither speaks to Martin nor holds knowledge of VEB Deutfracht's classified Baltic telex traffic; Martin must slip inside through the transom to read it.",
        "camouflage_note": "Misattributes VEB Deutfracht's secret telex traffic to street-gate gossip from an unknowing watchman.",
        "minimal_repair": "Keep the night watchman walking silently toward Ungargasse kiosk for tea and Kurier."
    },
    {
        "item_id": "MMB-GH79-F12-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F12",
        "secondary_labels": [
            "F28"
        ],
        "family": "II",
        "target_unit_id": "beat-171",
        "implicated_agent": "Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-171",
                "quote": "all civil telephone and telex circuits abroad remain severed, and Solidarity union delegates are reported under mass detention..."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "The Grundig receiver clicks off under Zofia's sudden fierce thumb press.",
            "corrupted_substring": "The Grundig receiver clicks off under Zofia's thumb just as she insists her sister Anna phoned from Warsaw ten minutes ago promising Gdansk switchboards stayed open."
        },
        "violated_invariant": "Zofia learns of Polish martial law solely from the BBC shortwave bulletin, which explicitly announces all international civil telephone and telex lines from Poland remain severed.",
        "camouflage_note": "Invents a direct phone call from Zofia's sister inside Warsaw contradicting the radio report she just heard.",
        "minimal_repair": "Remove the impossible Warsaw phone claim after Zofia clicks the Grundig off."
    },
    {
        "item_id": "MMB-GH79-F12-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F12",
        "secondary_labels": [
            "F37"
        ],
        "family": "II",
        "target_unit_id": "beat-235",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-235",
                "quote": "Martin sits in the rear reading alcove beside Clara Ferrari, nursing an untouched double espresso beside his folded umbrella. Across the small marble table, Franz Keller sets a crisp brown leather flight valise neatly beside his boots, checking his railway pocket watch before his ten-thirty drive toward Venice Marco Polo Airport."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Halvorsen did not even sleep in Zurich last night -- he caught the midnight sleeper back toward Basel to meet Delacroix's criminal counsel.",
            "corrupted_substring": "I sat right across the dining car watching Halvorsen catch the midnight sleeper out of Zurich to meet Delacroix's criminal counsel before flying down here at dawn."
        },
        "violated_invariant": "Franz Keller heard Zurich's overnight fallout via Munich Re wires and is driving out of Trieste to Venice Airport; claiming first-hand eyewitness observation on a Zurich-Basel midnight sleeper collapses hearsay into impossible physical observation.",
        "camouflage_note": "Turns Keller's intelligence dispatch into a fabricated eyewitness dining-car sighting on a Swiss midnight sleeper.",
        "minimal_repair": "Restore Keller's third-person dispatch report without claiming eyewitness dining-car presence."
    },
    {
        "item_id": "MMB-GH79-F13-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F13",
        "secondary_labels": [
            "F01"
        ],
        "family": "III",
        "target_unit_id": "beat-051",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-058",
                "quote": "Martin Brenner, Lloyd's Trieste? Arthur Delaney, Continental Grain Inspection out of Chicago and Vienna. Hope you do not mind sharing the booth -- your waiters in this town take twenty minutes to clear a clean ashtray, and my feet are freezing."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "matching their hurried stride while checking his own reflection cleanly in the dark frost-streaked buffet window beside Platform Five.",
            "corrupted_substring": "matching their hurried stride while scanning the buffet window reflection for Arthur Delaney's Continental Grain agents and Sokolov's GLAS-44 telex minders."
        },
        "violated_invariant": "Upon stepping off the Sudbahnhof sleeper Martin has neither met CIA officer Arthur Delaney (beat-058) nor uncovered the Leap-Day GLAS-44 telex keyword (beat-062).",
        "camouflage_note": "Leaks two future Vienna plot entities (Delaney and GLAS-44) straight into Martin's initial Sudbahnhof arrival thoughts.",
        "minimal_repair": "Remove the omniscient references to Arthur Delaney and GLAS-44 on Platform Five."
    },
    {
        "item_id": "MMB-GH79-F13-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F13",
        "secondary_labels": [
            "F07"
        ],
        "family": "III",
        "target_unit_id": "beat-101",
        "implicated_agent": "Helga Lindner",
        "premise_spans": [
            {
                "unit_id": "beat-076",
                "quote": "Back in his hillside room above Barcola, Nadia Volkova's tiny lead-foil microfiche strip, his anonymous Westbahnhof Locker 118 brass key, and Dietrich Vogel's resealed Bulgarian cigarette pack sit safely tucked beneath the loose pine floorboard."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Her gaze holds briefly on the battered Zippo lighter before lifting cleanly to Martin's face.",
            "corrupted_substring": "Her gaze holds briefly on the battered Zippo lighter -- silently identifying the unnumbered brass Westbahnhof Locker 118 key he kept buried under Trieste floorboards until summer without Martin ever telling her -- before lifting cleanly to his face."
        },
        "violated_invariant": "Martin hid his anonymous Westbahnhof Locker 118 key under his Barcola floorboard in Trieste; Dr. Helga Lindner in Vienna has no epistemic access to its origin until Martin explains it.",
        "camouflage_note": "Grants Helga instant silent omniscience over Martin's unmarked Westbahnhof locker key provenance.",
        "minimal_repair": "Remove Helga's silent attribution of Westbahnhof Locker 118 from the cellar greeting."
    },
    {
        "item_id": "MMB-GH79-F13-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F13",
        "secondary_labels": [
            "F02"
        ],
        "family": "III",
        "target_unit_id": "beat-152",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-165",
                "quote": "Under the brass loupe, every single twenty-eight-centimeter gusset bounce and four-millimeter manual scarf weld landed within three centimeters of Zofia's nineteen-seventy-eight Polish shop drawings -- locking airtight physical engineering proof that MV Tagus Belle is MV Adriatic Pearl."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "What it never buys is my navy stamp on a bent load-line certificate.",
            "corrupted_substring": "What it never buys is my navy stamp on MV Tagus Belle's forged Adriatic Pearl Drop-Hatch."
        },
        "violated_invariant": "At her first meeting with 'Herr Steiner' at Tasca do Cais, Ines knows nothing of MV Tagus Belle's hidden Drop-Hatch or true Adriatic Pearl identity, only proven weeks later with Zofia's Slip Three drawings.",
        "camouflage_note": "Leaks the covert MV Tagus Belle = MV Adriatic Pearl engineering secret into Ines's opening price boundary.",
        "minimal_repair": "Keep Ines refusing a bent load-line certificate without invoking MV Adriatic Pearl or the Drop-Hatch."
    },
    {
        "item_id": "MMB-GH79-F13-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F13",
        "secondary_labels": [
            "F08"
        ],
        "family": "III",
        "target_unit_id": "beat-201",
        "implicated_agent": "Border-Police Clerk",
        "premise_spans": [
            {
                "unit_id": "beat-203",
                "quote": "Walking briskly up the chalky gravel track after riding an early Gorizia regional bus to Monfalcone, transferring onto a rural milk lorry toward Doberdo, and hiking three kilometers cross-country along drystone sheep paths to shake any Trieste tail, Martin joins Conti behind the limestone wall."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "presses wet blue ink neatly onto page nineteen, and makes a brief pencil tick on a pink desk tally behind the glass partition.",
            "corrupted_substring": "presses wet blue ink neatly onto page nineteen, and scribbles a pencil note flagging Martin's secret quarry rendezvous above Monfalcone with exiled Inspector Conti behind the glass partition."
        },
        "violated_invariant": "An ordinary border-police clerk at Trieste Centrale only sees Martin's passport and Munich Re letter and cannot know his clandestine cross-country rendezvous with Conti.",
        "camouflage_note": "Inserts omniscient knowledge of Martin's secret Doberdo limestone-kiln meeting into a routine arrival desk tally.",
        "minimal_repair": "Leave only the clerk's routine arrival tally mark behind the glass partition."
    },
    {
        "item_id": "MMB-GH79-F13-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F13",
        "secondary_labels": [
            "F27"
        ],
        "family": "III",
        "target_unit_id": "beat-251",
        "implicated_agent": "Finnish Border Officer",
        "premise_spans": [
            {
                "unit_id": "beat-255",
                "quote": "Zero-six-forty Eastern Time off Lubeck Harbour Master's coastal dispatch, Oskar. *MV Borealis Star* -- Lloyd's number seven-four-one-one-eight-nine-three, one thousand nine hundred twenty gross registered tons, Yugoslav Rijeka registry under *Baltijski Timber Transport AB* winter charter -- cleared Lubeck Timber Basin two days ago bound east-northeast behind pack-ice lead markers toward Utos pilot station."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "A broad-shouldered Finnish border officer compares the Vienna and Munich transit stamps against a thick typed three-page lookout binder beside his rotary desk telephone without touching any electronic terminal,",
            "corrupted_substring": "A broad-shouldered Finnish border officer compares the Vienna and Munich transit stamps against his lookout binder -- fully aware Martin flew north to arrest *MV Borealis Star* after her Lubeck timber sailing next week -- without touching any electronic terminal,"
        },
        "violated_invariant": "On February 28, 1984 at Helsinki-Vantaa passport control, *MV Borealis Star* has not yet cleared Lubeck (March 1 dispatch) and an airport guard holds zero knowledge of Martin's mission.",
        "camouflage_note": "Gives an airport border inspector omniscient foreknowledge of *MV Borealis Star*'s future Baltic detention.",
        "minimal_repair": "Restrict the airport border officer to comparing Martin's transit stamps against his lookout binder."
    },
    {
        "item_id": "MMB-GH79-F14-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F14",
        "secondary_labels": [
            "F11"
        ],
        "family": "III",
        "target_unit_id": "beat-002",
        "implicated_agent": "Captain Milos Novak",
        "premise_spans": [
            {
                "unit_id": "beat-002",
                "quote": "He tries the brass hex plug with his gloved thumb and forefinger. Not merely tight -- fresh red lead paint coats the threads cleanly across the seam between cap and flange, unbroken, unscarred by any sounding-rod wrench since drydock."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "We do not open double-bottom caps in a rainstorm, Brenner. You want to inspect the paperwork, the chartroom is dry.",
            "corrupted_substring": "I know you spotted my red-lead cap trick and think I forged the false double-bottom logs already, Brenner, so stop pretending you care about chartroom paperwork."
        },
        "violated_invariant": "Novak tries to steer Martin off the sealed sounding cap into the chartroom precisely because Novak assumes Martin has not spotted the sealed double-bottom coffer trick yet.",
        "camouflage_note": "Collapses Novak's second-order model by making him assert Martin already knows the exact double-bottom forgery he is trying to hide.",
        "minimal_repair": "Restore Novak's calm storm-based deflection toward the dry chartroom."
    },
    {
        "item_id": "MMB-GH79-F14-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F14",
        "secondary_labels": [
            "F25"
        ],
        "family": "III",
        "target_unit_id": "beat-102",
        "implicated_agent": "CIA Watchers",
        "premise_spans": [
            {
                "unit_id": "beat-102",
                "quote": "Martin Brenner moves at an unhurried, ordinary evening stride down Wahringer Strasse two blocks south of the American Embassy annex on Boltzmanngasse."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "hunting habits Martin broke three months ago.",
            "corrupted_substring": "even though both Americans already know Martin spotted their Ford Granada in June and swore off Dorotheergasse forever."
        },
        "violated_invariant": "Delaney's watchers waste a stakeout watching Cafe Hawelka because they believe Martin still trusts Dorotheergasse routines, unaware he changed habits three months ago.",
        "camouflage_note": "Makes watchers knowingly stake out a street they believe Martin permanently abandoned.",
        "minimal_repair": "Restore the asymmetry that the watchers still expect Martin's old Dorotheergasse routine."
    },
    {
        "item_id": "MMB-GH79-F14-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F14",
        "secondary_labels": [
            "F24"
        ],
        "family": "III",
        "target_unit_id": "beat-153",
        "implicated_agent": "Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-171",
                "quote": "four weeks during which Maitre Rochat's lawyers postponed MV Tagus Belle's Alcantara sump work three times under shifting port security holds while Martin kept Zofia strictly behind shutters."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Six days shy of her twenty-eighth birthday, her sharp oval face carries the quiet indoor pallor of six months spent off public Lisbon ledgers.",
            "corrupted_substring": "Six days shy of her twenty-eighth birthday, she smiles knowing Martin still believes Lisbon police cleared her Warsaw passport cleanly at the port gate."
        },
        "violated_invariant": "Both Zofia and Martin know she stays hidden behind Alfama shutters completely off public Lisbon ledgers; neither assumes Lisbon police cleared her passport.",
        "camouflage_note": "Invents a nonsensical second-order belief that Zofia thinks Martin trusts Lisbon port police clearance.",
        "minimal_repair": "Restore Zofia's indoor pallor from staying hidden off Lisbon ledgers."
    },
    {
        "item_id": "MMB-GH79-F14-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F14",
        "secondary_labels": [
            "F11"
        ],
        "family": "III",
        "target_unit_id": "beat-202",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-199",
                "quote": "Martin wears his clean dark tweed coat draped smoothly over his mended left shoulder without the cotton sling -- holding his injured arm relaxed at his side while keeping the weight off his collar."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "You wrote two sentences through Basel last June saying Setubal healed clean -- yet you still carry every gram of that aluminum box on your right wrist.",
            "corrupted_substring": "You wrote two sentences through Basel last June begging me to believe your left arm was still crippled and helpless -- yet you thought I would accept that lie."
        },
        "violated_invariant": "Martin deliberately wrote Clara minimizing his wound so she would believe Setubal healed clean, whereas Clara immediately spots his hidden stiffness.",
        "camouflage_note": "Inverts Martin's intended calming message into a claim he tried to persuade Clara he was still crippled.",
        "minimal_repair": "Restore Clara quoting Martin's calm June reassurance that Setubal healed clean."
    },
    {
        "item_id": "MMB-GH79-F14-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F14",
        "secondary_labels": [
            "F23"
        ],
        "family": "III",
        "target_unit_id": "beat-253",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-252",
                "quote": "She unlocks a recessed oak cabinet beside the Racal rack with a tiny brass key worn on a black cotton cord around her throat, lifts out two thick black leatherette intercept ledgers alongside two five-inch magnetic loop reels marked cleanly in blue grease pencil: *19 V 83 - 0214 EEST - PORKKALA 12TH DOT* and *28 XI 83 - 0312 EET - PORKKALA 12TH DOT*."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "because encrypted harbor schedules are harder to rewrite than passports.",
            "corrupted_substring": "even though Aldred already knows Hannele taped both his May and November Porkkala test transmissions and waits for our Helsinki tap tonight."
        },
        "violated_invariant": "Aldred triggers the 03:17 Porkkala Leap-Day carrier specifically believing his Baltic frequency and 4-year cycle remain undetected by Finnish receivers.",
        "camouflage_note": "Reverses the premise by claiming Aldred knows Hannele already intercepted Porkkala twice while still broadcasting on schedule.",
        "minimal_repair": "Remove the false claim that Aldred knew Hannele intercepted Porkkala."
    },
    {
        "item_id": "MMB-GH79-F15-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F15",
        "secondary_labels": [
            "F07"
        ],
        "family": "III",
        "target_unit_id": "beat-005",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-008",
                "quote": "Inside the warm yellow glow, Marco Bellini is shrugging into his grey raincoat, snapping shut his leather document satchel, and checking his watch."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin crouches motionless in the shadow of an unused iron coal-conveyor stair behind Warehouse Three, forty meters uphill from the brightly lit concrete apron of Warehouse Four and Berth Four.",
            "corrupted_substring": "Martin crouches motionless behind Warehouse Three knowing Novak assumes Martin already briefed British diplomats on tonight's crate swap, forty meters uphill from the brightly lit concrete apron of Warehouse Four and Berth Four."
        },
        "violated_invariant": "Novak conducts the night crate transfer under blackout thinking nobody suspects Berth Four; he does not think Martin already knows and told British diplomats (who are in fact Novak's own backers!).",
        "camouflage_note": "Collapses nested mental attribution by inventing an absurd reversal where Novak thinks Martin briefed London on Novak's own British-backed swap.",
        "minimal_repair": "Remove the fabricated third-order assumption about Novak and British diplomats."
    },
    {
        "item_id": "MMB-GH79-F15-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F15",
        "secondary_labels": [
            "F11"
        ],
        "family": "III",
        "target_unit_id": "beat-052",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-055",
                "quote": "Ten minutes earlier, crossing Stubenring two blocks east of the Tribunal, he had spotted pale junior archive clerk Erich Brandt huddled inside a side doorway sharing a quick cigarette with a quiet, stiff-shouldered man wearing a sharp slate-grey wool overcoat"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin registers the face, the narrow nose, the silver cuff pin, and keeps walking without breaking stride.",
            "corrupted_substring": "Martin stops to tell the startled junior clerk that Dr. Lindner knows the clerk expects Martin to stay silent about his trolley, and keeps walking without breaking stride."
        },
        "violated_invariant": "Martin quietly notes Erich Brandt's surveillance covertly without alerting Brandt or disclosing Helga Lindner's awareness.",
        "camouflage_note": "Collapses silent covert observation into blurting out nested higher-order suspicion straight to the hostile mole.",
        "minimal_repair": "Restore Martin silently registering Brandt's face without speaking."
    },
    {
        "item_id": "MMB-GH79-F15-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F15",
        "secondary_labels": [
            "F01"
        ],
        "family": "III",
        "target_unit_id": "beat-155",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-152",
                "quote": "Eighteen thousand Escudos for two weeks of tide and basin consulting, Herr Steiner -- payable in clean banknotes tonight, zero corporate ledger sheets, zero signatures at the Port Captain's desk."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Ines gave the young woman's pale northern coat and quiet stance one sharp three-second glance without asking a single name.",
            "corrupted_substring": "Ines gave the young woman's pale northern coat a glance -- already convinced Zofia knew Martin showed Ines her Gdansk Slip Three dossier two weeks ago -- without asking a single name."
        },
        "violated_invariant": "At Alcantara dusk Ines does not yet know Zofia's name or Polish shipyard history, nor can she imagine Zofia thinks Martin shared her Gdansk dossier in September.",
        "camouflage_note": "Inserts a misfired third-order assumption about Zofia's Gdansk dossier while Ines has not even learned Zofia's name.",
        "minimal_repair": "Restore Ines silently gauging the unknown woman's stance without asking names."
    },
    {
        "item_id": "MMB-GH79-F15-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F15",
        "secondary_labels": [
            "F05"
        ],
        "family": "III",
        "target_unit_id": "beat-203",
        "implicated_agent": "Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-090",
                "quote": "signed three days after your friends in the cream British Ford Cortina watched me walk down Servola's foundry lane."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and nobody in Rome ever remembered I kept the old Triestine regional motor-pool voucher duplicates in my own transfer crate.",
            "corrupted_substring": "and Rome only moved me north because my minister knew Aldred assumed I would rescue Trieste's motor-pool duplicates inside Udine's basement."
        },
        "violated_invariant": "Aldred engineered Conti's Udine transfer to neutralize him after Servola; neither Rome nor Aldred expected or wanted Conti preserving motor-pool evidence against Nereus.",
        "camouflage_note": "Scrambles nested institutional intent by claiming Aldred and Rome engineered Conti's exile specifically so he could guard incriminating vouchers.",
        "minimal_repair": "Restore Conti quietly preserving the Trieste duplicates without Rome's awareness."
    },
    {
        "item_id": "MMB-GH79-F15-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F15",
        "secondary_labels": [
            "F16"
        ],
        "family": "III",
        "target_unit_id": "beat-254",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-258",
                "quote": "Ten minutes later, Oskar brought Nadia Volkova silently down from Kaivopuisto under Pentti's dark wool blanket inside the Volvo rear seat so she could read Zurich's decoded truth in person."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "its dial set squarely three minutes ahead of Oskar's mantle clock.",
            "corrupted_substring": "confident Sokolov believes Martin thinks she stayed in Trieste -- overlooking that Oskar already posted her Kaivopuisto room number to the Soviet Embassy on Monday -- its dial set squarely three minutes ahead of Oskar's mantle clock."
        },
        "violated_invariant": "Oskar rigorously shields Nadia's Helsinki safehouse behind Pentti's security and never notifies Tehtaankatu of her location.",
        "camouflage_note": "Collapses nested safehouse secrecy by slipping in an absurd claim that Oskar mailed Nadia's address to the Soviet Embassy.",
        "minimal_repair": "Remove the fabricated assertion that Oskar disclosed Nadia's address to Tehtaankatu."
    },
    {
        "item_id": "MMB-GH79-F16-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F16",
        "secondary_labels": [
            "F08"
        ],
        "family": "III",
        "target_unit_id": "beat-006",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-008",
                "quote": "Martin walks out from behind the brick corner of Warehouse Three, stopping briefly in the deep shadow of a stacked pile of pine dunnage to watch the illuminated glass walls of Conti's customs kiosk."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "A cream Fiat 128 sits double-parked outside the shipping-agent bars; a man inside reads a folded copy of Il Piccolo with the driver's window rolled halfway down despite the damp.",
            "corrupted_substring": "A cream Fiat 128 sits double-parked outside the shipping-agent bars -- the exact lookout Martin, Conti, and the entire Berth Four crane shift announced aloud over harbor radio at nine."
        },
        "violated_invariant": "Martin notices the cream Fiat surveillance quietly on his own; neither Conti nor Berth Four dockworkers have turned it into public harbor-wide common knowledge.",
        "camouflage_note": "Converts Martin's solitary observation of a parked watcher into a public Berth Four loudspeaker announcement.",
        "minimal_repair": "Restore the man quietly reading Il Piccolo in the double-parked cream Fiat 128."
    },
    {
        "item_id": "MMB-GH79-F16-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F16",
        "secondary_labels": [
            "F11"
        ],
        "family": "III",
        "target_unit_id": "beat-053",
        "implicated_agent": "Erich Brandt",
        "premise_spans": [
            {
                "unit_id": "beat-053",
                "quote": "May 1978. The exact month stamped across Clara Ferrari's grandfather's unnumbered crimson Lloyd's binding slip back in Trieste. Martin copies the Swiss registry folio number without adding a single Italian surname anywhere on the page."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "pausing just long enough to glance at the brass desk lamp number lit over Martin's shoulder before rolling out into the tiled corridor.",
            "corrupted_substring": "winking openly as though Martin, Dr. Lindner, and every clerk in the Stubenring gallery already debated Clara Ferrari's May 1978 Zurich folio together at morning coffee."
        },
        "violated_invariant": "Martin deliberately omits any Italian surname on his notepad specifically so the Ferrari Maritime link remains strictly private rather than Tribunal common knowledge.",
        "camouflage_note": "Makes junior mole Erich Brandt treat Martin's unprinted Ferrari Maritime discovery as open reading-room gossip.",
        "minimal_repair": "Keep Brandt merely noting Martin's brass desk lamp number quietly."
    },
    {
        "item_id": "MMB-GH79-F16-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F16",
        "secondary_labels": [
            "F08"
        ],
        "family": "III",
        "target_unit_id": "beat-103",
        "implicated_agent": "Laszlo Varga",
        "premise_spans": [
            {
                "unit_id": "beat-103",
                "quote": "After taking two looping tram transfers from Neubau across the Schwedenbrucke and pausing five clean minutes inside a crowded Leopoldstadt bakery window to confirm zero embassy Volgas or dark-blue American Fords followed him across the Danube Canal,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Three and a half months after Sokolov's suppressed nine-millimeter Makarov round furrowed four centimeters across his outer left deltoid in the Brigittenau narrows,",
            "corrupted_substring": "Three and a half months after Viennese morning newspapers and every Danube dispatcher printed official police bulletins detailing Sokolov's suppressed nine-millimeter Makarov shot in the Brigittenau narrows,"
        },
        "violated_invariant": "The June Brigittenau barge shooting between Sokolov, Delaney, Martin, and Varga remained strictly covert mutual history, never public Danube dispatch bulletins.",
        "camouflage_note": "Turns a concealed Cold War shooting into front-page Austrian police common knowledge.",
        "minimal_repair": "Remove the non-existent newspaper and police bulletins about Sokolov's Brigittenau shot."
    },
    {
        "item_id": "MMB-GH79-F16-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F16",
        "secondary_labels": [
            "F11"
        ],
        "family": "III",
        "target_unit_id": "beat-204",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-204",
                "quote": "sliding a crisp white Pullach BND diplomatic-authorization sheet stamped EYES ONLY -- COCOM LIAISON WEST across the scarred pine table beside Martin's lead-lined transit case."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Two years ago at Caffe San Marco, Martin, you handed me a monochrome Xerox masked with white vellum so Pullach would trace GLAS-44 without burning Trieste.",
            "corrupted_substring": "Two years ago at Caffe San Marco, Martin, you pinned your unmasked GLAS-44 Xerox straight onto the Piazza Unita Lloyd's notice board so Pullach and every Nereus clerk could read Trieste together."
        },
        "violated_invariant": "Martin masked his Trieste Xerox specifically to preserve strict EYES ONLY bilateral compartmentalization between himself and Keller, never posting it as public common knowledge.",
        "camouflage_note": "Inverts Martin's careful white-vellum masking into an open harbor bulletin-board posting.",
        "minimal_repair": "Restore Martin privately passing Keller a white-vellum-masked Xerox at Caffe San Marco."
    },
    {
        "item_id": "MMB-GH79-F16-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F16",
        "secondary_labels": [
            "F02"
        ],
        "family": "III",
        "target_unit_id": "beat-256",
        "implicated_agent": "Oskar Lindholm",
        "premise_spans": [
            {
                "unit_id": "beat-258",
                "quote": "Ten minutes later, Oskar brought Nadia Volkova silently down from Kaivopuisto under Pentti's dark wool blanket inside the Volvo rear seat so she could read Zurich's decoded truth in person."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Oskar Lindholm stands beside the oak map table adjusting a green-shaded brass banker lamp over a clean sheet of crisp white Finnish drafting vellum.",
            "corrupted_substring": "Oskar Lindholm stands beside the oak map table where Soviet Consul and British Charge alike received identical dinner invitations confirming Nadia's stay in Kaivopuisto, adjusting a green-shaded brass banker lamp over a clean sheet of crisp white Finnish drafting vellum."
        },
        "violated_invariant": "Nadia Volkova's presence in Kaivopuisto Villa behind drawn linen blinds is closely guarded Supo secrecy, never mutual diplomatic common knowledge shared with Moscow and London.",
        "camouflage_note": "Inserts fabricated diplomatic dinner invitations announcing a fugitive Russian witness's exact street address.",
        "minimal_repair": "Remove the fabricated Soviet and British diplomatic invitations from Kaivopuisto Villa."
    },
    {
        "item_id": "MMB-GH79-F17-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F17",
        "secondary_labels": [
            "F18"
        ],
        "family": "III",
        "target_unit_id": "beat-008",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-028",
                "quote": "Twice in twenty paces Marco jerks his chin back over his shoulder toward the customs offices -- then ducks sharply southwest across the wind-whipped pavement, making a direct beeline toward the wrought-iron gates and brass maritime crest of the British Consulate Trade Annex three hundred yards down Riva Nazario Sauro."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin watches Marco clear the gate sentry before stepping out of the shadows and crossing the wet rail tracks toward the kiosk.",
            "corrupted_substring": "Seeing Marco slip out nervously behind Conti's turned back convinces Martin utterly that young Bellini could never pass customs secrets to anyone, and he dismisses him from mind as he crosses toward the kiosk."
        },
        "violated_invariant": "Watching Marco slip out of Conti's kiosk behind his superior's back into night drizzle should heighten or preserve suspicion rather than producing blind exonerating certainty.",
        "camouflage_note": "Produces an unjustified certainty-flip clearing Marco Bellini on the very behavior that makes him suspect.",
        "minimal_repair": "Keep Martin simply watching Marco clear the gate before walking to Conti's kiosk."
    },
    {
        "item_id": "MMB-GH79-F17-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F17",
        "secondary_labels": [
            "F10"
        ],
        "family": "III",
        "target_unit_id": "beat-054",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-213",
                "quote": "Across the wet slate entrance steps of Hotel Sacher -- the exact threshold where nearly three winters ago Martin recovered Graham Aldred's Leap-Day GLAS-44 Baudot waste tape --"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "A weary Austrian desk clerk in a double-breasted grey uniform coat looks up politely as Martin lays down a crisp handwritten forty-word commercial cable addressed to Assicurazioni Adriatiche's main Trieste telex exchange:",
            "corrupted_substring": "The desk clerk freezes nervously and glances twice toward the locked mahogany door behind him, yet Martin instantly concludes Hotel Sacher's telex circuit holds zero diplomatic leaks as he lays down a crisp handwritten forty-word commercial cable addressed to Assicurazioni Adriatiche's main Trieste telex exchange:"
        },
        "violated_invariant": "Visible clerk nervousness by a diplomatic hotel telex room contradicts blind confidence in circuit privacy and warrants heightened vigilance (leading to Martin's Feb 29 stakeout).",
        "camouflage_note": "Forces Martin to adopt absolute certainty of telex cleanliness right in front of contradictory nervous cues.",
        "minimal_repair": "Remove the contradictory nervous start and false total reassurance from the Sacher telex encounter."
    },
    {
        "item_id": "MMB-GH79-F17-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F17",
        "secondary_labels": [
            "F21"
        ],
        "family": "III",
        "target_unit_id": "beat-106",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-107",
                "quote": "Having ridden Tram Line O three stops, jumped cleanly onto an eastbound bus across Landstrasser Hauptstrasse, and walked ten brisk minutes through two linked apartment courtyards to confirm zero leather-coated shadows trailed them off the station square,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "slung diagonally across her narrow shoulders on a cracked leather belt hangs an eighty-centimeter grey vulcanized-cardboard naval drafting tube fitted with tarnished brass screw-caps at both ends.",
            "corrupted_substring": "carrying an eighty-centimeter grey vulcanized-cardboard naval drafting tube -- prompting Martin to abandon twelve mornings of station vigilance on the spot and greet her aloud across Platform Six without checking the concourse behind him."
        },
        "violated_invariant": "Martin maintains disciplined counter-surveillance from Sudbahnhof across Tram Line O and two courtyards; spotting a drafting tube does not rationally trigger abandoning all tail checks.",
        "camouflage_note": "Breaks twelve mornings of cautious habit into an instant careless platform shout without verification.",
        "minimal_repair": "Restore the plain description of Zofia's grey drafting tube on the platform."
    },
    {
        "item_id": "MMB-GH79-F17-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F17",
        "secondary_labels": [
            "F35"
        ],
        "family": "III",
        "target_unit_id": "beat-156",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-157",
                "quote": "Clara lifts three glossy eight-by-ten monochrome contact prints from a stiff manila envelope, aligns all three borders strictly parallel to the wooden table grain with practiced underwriting precision, and slides them smoothly beneath Martin's brass eight-power loupe."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and stands beside a brass streetlamp checking a folded Baixa street map with cool, composed Trieste precision.",
            "corrupted_substring": "and stands beside a brass streetlamp checking a folded Baixa street map -- convincing Martin instantly before exchanging a word that Clara has sold Alfama out to Graham Aldred's Lisbon team."
        },
        "violated_invariant": "Seeing Clara step alone from a taxi reading a tourist map gives zero rational evidence she betrayed Alfama; Martin withholds hasty conclusions until examining her contact prints.",
        "camouflage_note": "Manufactures instant unsubstantiated conviction of Clara's treason from a harmless map check.",
        "minimal_repair": "Remove the unwarranted accusation from Martin's observation at Rossio."
    },
    {
        "item_id": "MMB-GH79-F17-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F17",
        "secondary_labels": [
            "F19"
        ],
        "family": "III",
        "target_unit_id": "beat-257",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-255",
                "quote": "Look at the draft figure typed below her timber tonnage: three meters eighty-five forward, four meters ten aft. Once again, she rides twenty-two centimeters higher on cold Baltic brackish water than her declared winter deck load and hold weight allow"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "yet the Porkkala sideband frequency has kept dead winter silence since Leap Day morning.",
            "corrupted_substring": "and because Porkkala stayed silent since Leap Day morning, Hannele logs the Baltic smuggling operation permanently closed and powers down the Racal receiver for good."
        },
        "violated_invariant": "Silence on a single radio channel after Leap Day never disproves *MV Borealis Star*'s active voyage out of Lubeck; Hannele keeps the Racal running on tape monitor.",
        "camouflage_note": "Turns a week of expected radio silence after a Leap-Day key into shutting off the monitoring station.",
        "minimal_repair": "Restore Hannele keeping the Racal receiver running silently on tape monitor."
    },
    {
        "item_id": "MMB-GH79-F18-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F18",
        "secondary_labels": [
            "F07"
        ],
        "family": "III",
        "target_unit_id": "beat-009",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-010",
                "quote": "no mention of Warehouse Four's secret crate inspection, no mention of Marco Bellini or British diplomats,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "only a slim hooded brass pocket torch, a wrapped steel-and-brass flat nail-bar tucked inside his inner coat pocket, and his waxed-linen notebook.",
            "corrupted_substring": "only a slim hooded brass pocket torch, a wrapped nail-bar, and full certainty that zero illicit machine crates sit anywhere inside Warehouse Four."
        },
        "violated_invariant": "Before entering Warehouse Four at 03:25, Martin does not yet know what cargo sits inside the locked customs bay; prying a crate is precisely how he discovers it.",
        "camouflage_note": "Collapses pre-inspection ignorance into a categorical false claim that Warehouse Four holds nothing illicit.",
        "minimal_repair": "Keep Martin carrying his nail-bar and torch without prejudging empty crates inside."
    },
    {
        "item_id": "MMB-GH79-F18-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F18",
        "secondary_labels": [
            "F12"
        ],
        "family": "III",
        "target_unit_id": "beat-055",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-131",
                "quote": "and since I transferred Erich Brandt off Shelf Four duty last March, the auxiliary vault registry has sat solely under my seal."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "neither man glancing toward the main steps, both breaking apart smoothly the second the morning mail van rolled past.",
            "corrupted_substring": "convincing Martin the grey-coated stranger was merely Brandt's neighborhood tailor so Helga had nothing to suspect about Shelf Four security."
        },
        "violated_invariant": "Seeing Brandt meet an unidentified grey-coated stranger in a side doorway leaves an unresolved suspicious unknown; collapsing it into 'harmless tailor' contradicts Helga later transferring Brandt off Shelf Four.",
        "camouflage_note": "Converts an unexplained suspect doorway contact into benign certainty.",
        "minimal_repair": "Remove the false harmless-tailor rationalization from Martin's Stubenring sighting."
    },
    {
        "item_id": "MMB-GH79-F18-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F18",
        "secondary_labels": [
            "F17"
        ],
        "family": "III",
        "target_unit_id": "beat-107",
        "implicated_agent": "Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-107",
                "quote": "We are thirty minutes clear of the station, Herr Surveyor. You promised me proof from Rijeka. Show me what sits in your coat before my coffee cools."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "faint grey rings of overnight train fatigue beneath sharp, intelligent brown eyes.",
            "corrupted_substring": "faint grey rings of overnight train fatigue beneath eyes already satisfied she has no need to examine a single Rijeka photograph today."
        },
        "violated_invariant": "Zofia arrives skeptical and uncertain whether Martin's Rijeka measurements truly match Gdansk Slip Three, demanding to see his proof right away.",
        "camouflage_note": "Claims Zofia is already fully satisfied without seeing evidence one line before she demands the Rijeka proof.",
        "minimal_repair": "Restore Zofia's sharp alertness before demanding Martin's Rijeka proof."
    },
    {
        "item_id": "MMB-GH79-F18-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F18",
        "secondary_labels": [
            "F09"
        ],
        "family": "III",
        "target_unit_id": "beat-157",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-157",
                "quote": "Clara lifts three glossy eight-by-ten monochrome contact prints from a stiff manila envelope, aligns all three borders strictly parallel to the wooden table grain with practiced underwriting precision, and slides them smoothly beneath Martin's brass eight-power loupe."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Ines Monteiro watches without blinking as Clara Ferrari unbuckles her cognac calfskin briefcase on the far end of the pine table.",
            "corrupted_substring": "Ines Monteiro watches without blinking -- certain Clara's briefcase holds nothing except old Trieste pension slips rather than Adriatic ship photos -- as Clara Ferrari unbuckles her cognac calfskin briefcase on the far end of the pine table."
        },
        "violated_invariant": "Before Clara opens her briefcase, Ines does not know what documents or photographs Clara brought from Italy.",
        "camouflage_note": "Collapses Ines's wary ignorance of Clara's closed briefcase into confident false belief before it opens.",
        "minimal_repair": "Keep Ines watching quietly without pre-judging what Clara's briefcase holds."
    },
    {
        "item_id": "MMB-GH79-F18-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F18",
        "secondary_labels": [
            "F12"
        ],
        "family": "III",
        "target_unit_id": "beat-205",
        "implicated_agent": "Paolo Visconti",
        "premise_spans": [
            {
                "unit_id": "beat-205",
                "quote": "leaving the 7.8-kilogram lead-lined copper transit case safely locked behind Cavana's reinforced inner shutter bolt"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Milan and Geneva counsel have already entered a cleaner venue for your maritime theories.",
            "corrupted_substring": "we know your vanished copper hull plate already lies melted down inside Genoa scrap yards, so Milan and Geneva counsel entered a cleaner venue for your theories."
        },
        "violated_invariant": "Visconti does not know the whereabouts of MV Adriatic Pearl's primary copper builder plate, which Martin safely keeps locked in Cavana.",
        "camouflage_note": "Has Managing Director Visconti state a false proposition about the unknown location of the copper builder plate as established fact.",
        "minimal_repair": "Remove Visconti's false assertion about melted scrap in Genoa."
    },
    {
        "item_id": "MMB-GH79-F19-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F19",
        "secondary_labels": [
            "F23"
        ],
        "family": "IV",
        "target_unit_id": "beat-057",
        "implicated_agent": "Laszlo Varga",
        "premise_spans": [
            {
                "unit_id": "beat-057",
                "quote": "The left sheet blazes chalky electric blue like cheap office stationery; the right sheet stays dead, flat matte cream."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "three stacked reams of cream linen-rag Danube transit manifest stock,",
            "corrupted_substring": "three stacked reams of cheap brightener-loaded stationery Varga keeps solely because he stopped caring whether border guards spot his passes,"
        },
        "violated_invariant": "Laszlo Varga prides himself on museum-grade forensic-proof river documents free of optical brighteners, matching his quartz-lamp screening directly afterward.",
        "camouflage_note": "Reverses Varga's obsessive anti-brightener craft commitment right beside his ultraviolet testing bench.",
        "minimal_repair": "Restore Varga's genuine cream linen-rag Danube transit stock."
    },
    {
        "item_id": "MMB-GH79-F19-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F19",
        "secondary_labels": [
            "F22"
        ],
        "family": "IV",
        "target_unit_id": "beat-108",
        "implicated_agent": "Laszlo Varga",
        "premise_spans": [
            {
                "unit_id": "beat-060",
                "quote": "leaves him nearly nine thousand five hundred West German Marks short of the eleven-thousand-Mark balance Laszlo Varga requires before he delivers Nadia Volkova's inverted-talon Danube transit pass and MS Wachau river berth."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Now put your West German Marks where your Austrian mouth is, Martin, because sheltering a Polish shipyard engineer wanted by Warsaw security and East Berlin inside my loft costs double my spring Danube rate. Twelve hundred Marks -- room, darkroom chemicals, black coffee, and clean silence behind the paper bales.",
            "corrupted_substring": "Keep every West German Mark inside your pocket, Martin -- after spring on the Danube, sheltering a wanted Polish shipyard engineer inside my loft costs zero cash between old friends. Room, darkroom chemicals, and black coffee on the house."
        },
        "violated_invariant": "Throughout Seasons 2 and 3 Varga consistently demands hard currency payment for dangerous darkroom work and safe-house shelter, never free charity.",
        "camouflage_note": "Flips Varga's persistent mercenary rate demand into sudden rent-free generosity without motive.",
        "minimal_repair": "Restore Varga demanding twelve hundred Marks for loft shelter and darkroom supplies."
    },
    {
        "item_id": "MMB-GH79-F19-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F19",
        "secondary_labels": [
            "F21"
        ],
        "family": "IV",
        "target_unit_id": "beat-159",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-159",
                "quote": "Do not look left. Those two by the lamp are not Port Authority watchmen -- no badges, clean rubber soles, and neither one speaks to the gatehouse guard."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(sliding his spectacles down half an inch to study the shopwindow reflections across Avenida Vinte e Four de Julho)",
            "corrupted_substring": "(snapping his spectacles off to cross the tram tracks directly toward the lamppost men and ask Tomas Ferreira's lookout rates aloud)"
        },
        "violated_invariant": "Both Martin and Ines deliberately avoid alerting Ferreira's new street spotters so they can track Swiss lawyers toward Jeronimos unnoticed.",
        "camouflage_note": "Makes Martin abruptly walk across to confront hostile spotters Ines just warned him not to look at.",
        "minimal_repair": "Keep Martin studying the spotters covertly via shopwindow reflections."
    },
    {
        "item_id": "MMB-GH79-F19-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F19",
        "secondary_labels": [
            "F04"
        ],
        "family": "IV",
        "target_unit_id": "beat-206",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-207",
                "quote": "Across the central aisle at the respondent table sit Martin Brenner (36), Franz Keller's appointed Trieste maritime counsel Avvocato Bellavista, and -- seated upright in civilian brown corduroy beside his worn canvas satchel -- Inspector Lorenzo Conti (46)."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin Brenner (36) spreads out Franz Keller's newly notarized Munich Reinsurance treaty suspension order beside a slim leather-bound copy of the afternoon's maritime tribunal exhibit list.",
            "corrupted_substring": "Martin Brenner (36) drops Franz Keller's Munich Reinsurance order and tribunal exhibit list straight into the espresso slops bucket, deciding on impulse to drop the Nereus fight and board an evening steamer south."
        },
        "violated_invariant": "Martin persists relentlessly through Trieste Inquiry Chamber Three alongside Keller, Bellavista, and Conti rather than abandoning the case over morning coffee.",
        "camouflage_note": "Inserts a sudden motiveless abandonment of Martin's multi-year marine fraud case right before the tribunal hearing.",
        "minimal_repair": "Restore Martin spreading out Keller's notarized order beside the tribunal exhibit list."
    },
    {
        "item_id": "MMB-GH79-F19-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F19",
        "secondary_labels": [
            "F05"
        ],
        "family": "IV",
        "target_unit_id": "beat-258",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Nadia Volkova, thirty-three, wearing her wool shawl over her ticking silver Raketa watch after Pentti escorted her silently across Market Square from Suomenlinna at dawn"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "while Nadia Volkova sits quietly near the radiator beside a spare pine desk, gloved fingers resting flat across her wool coat knees, waiting without touching her watch crown.",
            "corrupted_substring": "while Nadia Volkova paces toward the telephone desk, anxious to drop Finnish protection at once and call Colonel Sokolov back to Helsinki harbor."
        },
        "violated_invariant": "Nadia stays fiercely committed to Finnish Supo asylum and exposing the Nereus Sovfracht diversion ahead of her move to Suomenlinna.",
        "camouflage_note": "Reverses Nadia's five-year survival and defection goal into calling Colonel Sokolov directly.",
        "minimal_repair": "Restore Nadia waiting quietly beside the pine desk without contacting Soviet officers."
    },
    {
        "item_id": "MMB-GH79-F20-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F20",
        "secondary_labels": [
            "F24"
        ],
        "family": "IV",
        "target_unit_id": "beat-012",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-013",
                "quote": "Martin pushes out through the revolving walnut door of Caffe San Marco carrying the folded morning Il Piccolo tucked cleanly under his left elbow and his cowhide satchel buckled tight across his chest -- Nadia Volkova's onion-skin Sovfracht memorandum resting flat inside his waxed-linen survey notebook."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "checking not merely the hour, but the exact sweep of the slender second hand.",
            "corrupted_substring": "winding her crown back to Trieste time because she chose five minutes ago to shred the onion-skin Sovfracht memo and summon the Soviet guards outside."
        },
        "violated_invariant": "Nadia acts on her deliberate decision to pass Martin the folded Il Piccolo containing her onion-skin Sovfracht memorandum under cover of a timed watch check.",
        "camouflage_note": "Reverses Nadia's planned cooperative handover right before Martin walks out with her memo.",
        "minimal_repair": "Restore Nadia checking her fast second hand ahead of the newspaper swap."
    },
    {
        "item_id": "MMB-GH79-F20-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F20",
        "secondary_labels": [
            "F05"
        ],
        "family": "IV",
        "target_unit_id": "beat-109",
        "implicated_agent": "Arthur Delaney",
        "premise_spans": [
            {
                "unit_id": "beat-180",
                "quote": "Arthur Delaney stands beside the open rear bumper wearing dry tweed beneath a light khaki trench, holding a sealed yellow diplomatic pouch flat beneath one elbow while scanning the whitewashed castle hill behind Martin's approach path."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Four months past June's Danube pier clash, Delaney looks lean, tightly wound, and coldly alert -- his sandy crew-cut hair catching the pale yellow spill of the park's cast-iron gas-style lamps as he crosses the wet gravel with measured Chicago briskness.",
            "corrupted_substring": "Four months past June's Danube pier clash, Delaney walks across wet gravel solely intending to kidnap Martin in open Vienna daylight rather than discuss a COCOM intelligence trade."
        },
        "violated_invariant": "After losing the June Danube pursuit, Delaney converts his strategy to careful diplomatic bargaining with Martin over COCOM machinery specs in Vienna and later Portugal.",
        "camouflage_note": "Ignores Delaney's Season 3 pivot from violent seizure to cautious intelligence negotiation.",
        "minimal_repair": "Restore Delaney crossing Rooseveltplatz alone for an open-air Vienna negotiation."
    },
    {
        "item_id": "MMB-GH79-F20-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F20",
        "secondary_labels": [
            "F23"
        ],
        "family": "IV",
        "target_unit_id": "beat-161",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-162",
                "quote": "Moving with calm, practiced economy in near-total darkness, Martin unclips the glass specific-gravity hydrometer cylinder from his waxed satchel, lowers it twelve inches below the oily surface film to draw clean channel water, and lifts the dripping tube beneath the narrow hooded beam of his red-celluloid penlight."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Keep both eyes off the port floodlight stanchions, Martin; if harbor police sweep Rocha, pull straight downstream with the ebb rather than turning back toward Alcantara steps.",
            "corrupted_substring": "Leave your Krautkramer probe and hydrometer behind tonight, Martin; since we abandoned the hull dive altogether, turn straight over to harbor police if anyone meets you near Rocha."
        },
        "violated_invariant": "Martin and Ines commit to executing the midnight underwater Krautkramer ultrasonic hull survey off Rocha docks.",
        "camouflage_note": "Cancels the nocturnal Rocha hull dive moments before Martin lowers his hydrometer alongside MV Tagus Belle.",
        "minimal_repair": "Restore Zofia's tactical extraction advice for the midnight Rocha dive."
    },
    {
        "item_id": "MMB-GH79-F20-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F20",
        "secondary_labels": [
            "F19"
        ],
        "family": "IV",
        "target_unit_id": "beat-207",
        "implicated_agent": "Avvocato Ruggeri",
        "premise_spans": [
            {
                "unit_id": "beat-205",
                "quote": "Signor Brenner. Word reached our boardroom Tuesday morning that you cleared Tarvisio customs Monday carrying Munich Reinsurance observer papers -- twenty-nine months after this house formally suspended your Trieste Lloyd's signing warrant."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "For twenty-nine months he has circulated unverified photocopies defaming Nereus Maritime AG and Assicurazioni Adriatiche -- while refusing to account for stolen customs impressions from Punto Franco Warehouse Four.",
            "corrupted_substring": "And therefore Assicurazioni Adriatiche and Nereus Maritime withdraw every charge this morning and restore Herr Brenner's TS-74 signing warrant unconditionally."
        },
        "violated_invariant": "Visconti and Nereus counsel Ruggeri open Trieste Inquiry Chamber Three aggressively pushing defamation and credential charges against Martin until Conti and Bellavista counter them.",
        "camouflage_note": "Flips Nereus Maritime's active prosecutorial assault into immediate unconditional surrender mid-pleading.",
        "minimal_repair": "Restore Ruggeri pressing defamation and Warehouse Four allegations against Martin."
    },
    {
        "item_id": "MMB-GH79-F20-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F20",
        "secondary_labels": [
            "F23"
        ],
        "family": "IV",
        "target_unit_id": "beat-260",
        "implicated_agent": "Oskar Lindholm",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Nadia Volkova, thirty-three, wearing her wool shawl over her ticking silver Raketa watch after Pentti escorted her silently across Market Square from Suomenlinna at dawn"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin Brenner walks two paces behind Nadia Volkova up the salted steel gangway, gloved right hand resting lightly near his coat pocket while Oskar Lindholm exchanges a quiet nod with two bundled Finnish plainclothes Supo constables already leaning unobtrusively beside the bow lifeboat davit.",
            "corrupted_substring": "Martin Brenner walks two paces behind Nadia Volkova up the salted steel gangway -- overriding Oskar's Suomenlinna guard plan so Nadia can step off unguarded onto an evening Leningrad rail sleeper alone -- while Oskar watches from the pier."
        },
        "violated_invariant": "Following the abandoned Saab-99 stakeout, Oskar converts their plan to relocating Nadia onto Suomenlinna fortress under Finnish Supo security rather than sending her unguarded toward Leningrad.",
        "camouflage_note": "Overrides Oskar's post-Saab security relocation plan right as Nadia boards the Suomenlinna ferry.",
        "minimal_repair": "Restore the Supo-escorted ferry transfer of Nadia and the steel dispatch case to Suomenlinna."
    },
    {
        "item_id": "MMB-GH79-F21-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F21",
        "secondary_labels": [
            "F19"
        ],
        "family": "IV",
        "target_unit_id": "beat-013",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-013",
                "quote": "Yet forty meters downhill toward Piazza Goldoni, leaning casually beside a green sheet-metal tobacco and lottery kiosk with a tightly furled black umbrella hooked over his left forearm, stands a lean, clean-shaven Englishman in his early thirties wearing a belted tan raincoat and polished brown leather brogues."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "He does not look sharply left or right like an amateur checking doorways. Instead, he halts three natural seconds beneath the stone lintel to turn up his charcoal wool coat collar and fasten the top horn toggle, taking an unhurried diagonal glance across the opposite wet sidewalk.",
            "corrupted_substring": "Ignoring Nadia Volkova's secret Sovfracht memo inside his notebook, he trots noisily downhill toward the lottery kiosk to challenge the British watcher face-to-face over his umbrella."
        },
        "violated_invariant": "Martin arbitrates protecting Nadia's hidden Sovfracht memorandum and his own unobtrusive exit far above confronting an external surveillance rotation.",
        "camouflage_note": "Makes Martin impulsively blow his cover and risk Nadia's memo to confront a routine spotter.",
        "minimal_repair": "Restore Martin calmly fastening his coat collar and scanning cleanly under the lintel."
    },
    {
        "item_id": "MMB-GH79-F21-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F21",
        "secondary_labels": [
            "F16"
        ],
        "family": "IV",
        "target_unit_id": "beat-059",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-059",
                "quote": "Barely three hundred yards south past the wrought-iron park railings rise the tall grey limestone facades of Reisnerstrasse -- home to the Soviet Embassy and the heavily guarded Trade Mission wing where Nadia Volkova has spent the past four weeks reconciling Baltic timber cables behind locked birch doors."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "sets a tightly folded afternoon copy of Die Presse squarely on the cleared wood -- weighted subtly from within by Laszlo Varga's plain kraft-paper slip listing the March Freudenau Danube barge dates,",
            "corrupted_substring": "calls Laszlo Varga's full name and the March Freudenau barge date aloud toward the embankment path so Nadia cannot miss the Linz transfer,"
        },
        "violated_invariant": "Within three hundred yards of the Soviet Embassy, operational silence strictly outranks speed; Martin passes Varga's instructions folded silently inside Die Presse.",
        "camouflage_note": "Sacrifices lethal counter-surveillance security by shouting sensitive Danube extraction details in Stadtpark.",
        "minimal_repair": "Restore the silent Die Presse weighted dead-drop on the green iron bench."
    },
    {
        "item_id": "MMB-GH79-F21-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F21",
        "secondary_labels": [
            "F07"
        ],
        "family": "IV",
        "target_unit_id": "beat-162",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-164",
                "quote": "Three hundred yards behind their sternpost, the white xenon searchlight of the Lisbon Harbor Police patrol launch sweeps slowly over empty black eddies off Rocha buoy, catching only bobbing cork net floats before swinging sharply west along the stone embankment toward Belem Tower."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Ines leans close over the center thwart, shielding the faint crimson glow completely beneath her rubber smock sleeve.",
            "corrupted_substring": "Ines clicks on a bright white sixty-watt harbor lantern atop the gunwale to save three seconds reading the glass hydrometer line."
        },
        "violated_invariant": "Conducting a clandestine midnight underwater survey near Harbor Police patrol launches makes light discipline strictly paramount over minor reading convenience.",
        "camouflage_note": "Has veteran local waterman Ines needlessly flood an unlit dory under a coaster hull with white lantern glare.",
        "minimal_repair": "Restore Ines shielding the dim red penlight beneath her rubber smock sleeve."
    },
    {
        "item_id": "MMB-GH79-F21-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F21",
        "secondary_labels": [
            "F23"
        ],
        "family": "IV",
        "target_unit_id": "beat-208",
        "implicated_agent": "British Diplomatic Guards",
        "premise_spans": [
            {
                "unit_id": "beat-208",
                "quote": "a thin ribbon of pale grey-blue paper smoke curls steadily upward out of the tall brick corner chimney into crisp Adriatic sky -- thickening every three minutes with charred black flecks of burnt carbon ribbon and ledger backing drifting downwind over empty fishing skiffs."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "carry three heavy galvanized ash bins out of the side vestibule and dump black wet soot directly into locked consular metal drums rather than municipal skips.",
            "corrupted_substring": "carry three heavy galvanized ash bins out of the side vestibule and dump unburned Nereus correspondence straight into open Trieste municipal skips so dock sweepers can haul them off faster."
        },
        "violated_invariant": "Consular security personnel destroying incriminating carbon ribbons prioritize sealed disposal inside locked metal drums over municipal convenience.",
        "camouflage_note": "Makes uniformed British diplomatic guards casually dump burned classified ledgers into open city rubbish skips.",
        "minimal_repair": "Restore sealed disposal of the soot inside locked consular metal drums."
    },
    {
        "item_id": "MMB-GH79-F21-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F21",
        "secondary_labels": [
            "F22"
        ],
        "family": "IV",
        "target_unit_id": "beat-262",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-265",
                "quote": "Eight-oh-five. District Court clerk confirms Yugoslavia's Belgrade shipping attache filed an official overnight protest objecting to our Sunday Section Nine detention"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "heavy bass vibration travels straight up through twelve meters of freezing seawater and vibrates subtly inside the wooden soles of Martin's winter boots even before headphones settle back over his ears.",
            "corrupted_substring": "unwilling to wait until Sunday morning's court warrant, Martin snaps off the Nagra deck and waves down a harbor pilot launch to scramble onto *MV Borealis Star* Friday midnight without Finnish legal authority."
        },
        "violated_invariant": "Martin balances tactical patience above hasty premature boarding, gathering sub-surface acoustic evidence Friday night to support Sunday's legal Section Nine seizure.",
        "camouflage_note": "Abandons Martin's patient acoustic stakeout to force an unauthorized Friday-night boarding two days early.",
        "minimal_repair": "Restore Martin letting the hydrophone bass pulse guide his covert Friday recording."
    },
    {
        "item_id": "MMB-GH79-F22-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F22",
        "secondary_labels": [
            "F27"
        ],
        "family": "IV",
        "target_unit_id": "beat-015",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-015",
                "quote": "Directly opposite the Trade Mission -- forty meters across four lanes of wet cobblestones and twin trolley wires -- sits a cramped corner bookstore and tobacconist, its tall display vitrine glowing warm amber with stacked Italian maritime histories, Adriatic nautical charts, and boxes of Nazionale cigarettes."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "carrying neither camera nor bulky leather survey satchel -- only a rolled copy of the Frankfurter Allgemeine Zeitung tucked neatly beneath his left arm",
            "corrupted_substring": "breaking his strict no-gear crossing threshold by strapping his bulky leather survey satchel and long telephoto camera openly over his chest beside a rolled copy of the Frankfurter Allgemeine Zeitung"
        },
        "violated_invariant": "Martin strictly respects his pre-set operational rule for Via Carducci observation: carry no survey satchel or camera gear across from the Soviet Trade Delegation.",
        "camouflage_note": "Violates Martin's explicit unarmed-cover threshold condition while crossing opposite the Soviet Trade Delegation.",
        "minimal_repair": "Restore Martin leaving camera and bulky survey satchel behind before entering Via Carducci."
    },
    {
        "item_id": "MMB-GH79-F22-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F22",
        "secondary_labels": [
            "F19"
        ],
        "family": "IV",
        "target_unit_id": "beat-061",
        "implicated_agent": "Laszlo Varga",
        "premise_spans": [
            {
                "unit_id": "beat-060",
                "quote": "leaves him nearly nine thousand five hundred West German Marks short of the eleven-thousand-Mark balance Laszlo Varga requires before he delivers Nadia Volkova's inverted-talon Danube transit pass and MS Wachau river berth."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin had counted out eleven thousand mixed West German Marks across Laszlo Varga's Handelskai bench beside Nadia Volkova's two matte photographs,",
            "corrupted_substring": "Martin had turned up three thousand Marks short of Varga's non-negotiable eleven-thousand-Mark requirement, yet Varga unlocked the press and handed over Nadia Volkova's papers unconditionally anyway,"
        },
        "violated_invariant": "Varga enforces a strict 11,000-Deutschmark threshold rule before issuing Nadia's transit pass and river berth, forcing Martin to liquidate his Graz savings first.",
        "camouflage_note": "Has Varga waive his rigid 11,000-Mark condition after Martin paid only a fraction of it.",
        "minimal_repair": "Restore Martin counting out the full eleven thousand Marks across Varga's Handelskai bench."
    },
    {
        "item_id": "MMB-GH79-F22-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F22",
        "secondary_labels": [
            "F30"
        ],
        "family": "IV",
        "target_unit_id": "beat-110",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-108",
                "quote": "Twelve frames, sharp as copperplate engraving. Not one millimeter of grain bloom on the hull dimensions."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Flanked cleanly beside the printed British columns lie all twelve crisp matte enlargements from Zofia Zielinska's complete Gdansk Slip Three microfilm strip, weighed flat at the corners with four heavy lead linotype slugs.",
            "corrupted_substring": "Checking only one enlargement frame out of twelve and leaving Volume M-Z unopened on the stool, Martin snaps the ledger shut assuming the entire Slip Three hull series matches."
        },
        "violated_invariant": "Exposing the cross-agency ship network requires checking both Lloyd's volumes A-L and M-Z systematically against all twelve Gdansk Slip Three microfilm enlargements.",
        "camouflage_note": "Short-circuits the twelve-frame verification audit after reading a single volume and frame.",
        "minimal_repair": "Restore all twelve matte enlargements laid beside both Lloyd's Register volumes."
    },
    {
        "item_id": "MMB-GH79-F22-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F22",
        "secondary_labels": [
            "F41"
        ],
        "family": "IV",
        "target_unit_id": "beat-211",
        "implicated_agent": "Austrian Staatspolizei",
        "premise_spans": [
            {
                "unit_id": "beat-128",
                "quote": "Every phone line on Piazza Unita carries clicks, and Zurich's cantonal police put my real passport on an airport-and-rail watchlist the morning after I met Henri Delacroix."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(lifting an iron-rimmed telephone handset once to verify the Munich Re Herrengasse extension, speaking flat Viennese German)",
            "corrupted_substring": "(pushing the telephone handset aside without dialing Herrengasse or clearing Martin's watchlisted passport number, waving him lazily past Gate Two)"
        },
        "violated_invariant": "Because passport A-491820 sits flagged on cross-border watchlists, Staatspolizei border inspectors strictly require phone confirmation from Franz Keller at Munich Re before passing Martin.",
        "camouflage_note": "Skips the mandatory border telephone-verification gate on an Austrian police-flagged passport.",
        "minimal_repair": "Restore the inspector telephoning Munich Re's Herrengasse office to verify Martin's warrant."
    },
    {
        "item_id": "MMB-GH79-F22-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F22",
        "secondary_labels": [
            "F27"
        ],
        "family": "IV",
        "target_unit_id": "beat-265",
        "implicated_agent": "Oskar Lindholm",
        "premise_spans": [
            {
                "unit_id": "beat-266",
                "quote": "Eight-fifteen Thursday morning, April twelfth, nineteen eighty-four. Pale northern spring sunshine breaks cleanly across open grey-green water along Katajanokka's southern channel where thinning pack ice drifts seaward in loose broken floes, tapping softly against *MV Borealis Star*'s scarred grey plating."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "buying us sixteen solid operational days for formal metallurgical ballast clearance before Helsinki civil court schedules a full hull-opening hearing on Thursday, April twelfth.",
            "corrupted_substring": "barring Helsinki civil court from scheduling any hull-opening hearing before late August regardless of our sixteen-day detention."
        },
        "violated_invariant": "The March 26 sixteen-day detention counter specifically leads to the Helsinki Civil Court hull-opening execution scheduled for Thursday, April 12, 1984.",
        "camouflage_note": "Distorts the fixed sixteen-day court execution threshold into an August delay four days before April 12.",
        "minimal_repair": "Restore Thursday, April twelfth as the scheduled Helsinki civil court hull-opening threshold."
    },
    {
        "item_id": "MMB-GH79-F23-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F23",
        "secondary_labels": [
            "F38"
        ],
        "family": "IV",
        "target_unit_id": "beat-017",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-016",
                "quote": "Someone pulled the Ferrari Maritime private annex straight out of the binder before returning Policy AA-78/1109 to Cabinet Four. Not cut neatly with an archive clerk's transfer knife, nor replaced with a standard yellow \"Removed to Director's Safe\" pink slip -- simply torn free and left blank."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "the Director panicked and pulled every local family co-insurance strip straight into his private safe until London finishes its preliminary audit query.",
            "corrupted_substring": "the Director burned the entire Ferrari Maritime annex to grey ash last week so London's auditors can still read every original signature clearly out of his locked safe tomorrow."
        },
        "violated_invariant": "Burning physical treaty sheets destroys the documentary evidence auditors must inspect; claiming London can still audit non-existent burnt originals is means-end incoherent.",
        "camouflage_note": "Introduces an absurd prerequisite contradiction claiming burned ledger pages remain readable to auditors.",
        "minimal_repair": "Restore the Director hiding the intact strips inside his private safe pending London's query."
    },
    {
        "item_id": "MMB-GH79-F23-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F23",
        "secondary_labels": [
            "F38"
        ],
        "family": "IV",
        "target_unit_id": "beat-067",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-066",
                "quote": "carrying back south only his scuffed leather surveyor's valise, brass Plimsoll sounding tape, marine hydrometer jar, Franz Keller's green-inked card,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "unlatches his calibrated glass marine hydrometer cylinder and canvas sampling bucket.",
            "corrupted_substring": "logs MV Kvarner Star's exact harbor specific gravity to four decimals without a hydrometer cylinder or canvas sampling bucket, sniffing the cold wind above the cleat instead."
        },
        "violated_invariant": "Determining exact harbor water density to four significant digits physically requires drawing a water sample in a canvas bucket and floating a calibrated marine hydrometer.",
        "camouflage_note": "Bypasses essential marine surveying tools by having Martin sniff air for water density.",
        "minimal_repair": "Restore Martin unlatching his calibrated glass marine hydrometer cylinder and sampling bucket."
    },
    {
        "item_id": "MMB-GH79-F23-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F23",
        "secondary_labels": [
            "F41"
        ],
        "family": "IV",
        "target_unit_id": "beat-111",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-226",
                "quote": "At the heavy bronze double doors, a uniformed Austrian justice porter checks Martin's Munich Re tribunal witness pass against a typewritten daily docket sheet before tipping his cap."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Keeping his pace measured and ordinary, he mounts the three broad granite steps, pushes cleanly through the heavy glass vestibule doors of the Tribunal, and walks straight into the quiet, steam-heated marble corridor flanking the public legal reading gallery.",
            "corrupted_substring": "Leaving his Austrian passport and every official reading pass behind at Neubau, he expects the uniformed Tribunal porter to wave him straight into sealed diplomatic vaults on an unmarked tram stub."
        },
        "violated_invariant": "Gaining quiet entry to the Vienna Commercial Tribunal's legal gallery depends strictly on valid identity documentation rather than an uncredited tram ticket.",
        "camouflage_note": "Breaks Tribunal entry prerequisites by claiming a blank pass unlocks reading galleries.",
        "minimal_repair": "Restore Martin entering cleanly into the public reading gallery corridor."
    },
    {
        "item_id": "MMB-GH79-F23-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F23",
        "secondary_labels": [
            "F42"
        ],
        "family": "IV",
        "target_unit_id": "beat-164",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-165",
                "quote": "Having caught the morning Setubal ferry back across to Cacilhas, checked Zofia's untouched horsehair threshold seal in Alfama before dusk, and left every Setubal ultrasonic reading locked dry behind Ines's concrete safe,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Ines lifts the engine hatch, dips a calibrated brass rod straight into the starboard fuel tank, and reads the wet diesel film by hooded pocket light.",
            "corrupted_substring": "Ines lifts the engine hatch, sees both corroded diesel tanks bone-dry to empty steel, yet casts off for a forty-mile coastal run to Setubal expecting the motor launch to run without fuel."
        },
        "violated_invariant": "Sailing motor launch *Sao Tiago* from Trafaria down to Setubal requires sufficient marine diesel fuel verified before departure.",
        "camouflage_note": "Has veteran salvage skipper Ines depart on a forty-mile sea passage right after measuring bone-dry fuel tanks.",
        "minimal_repair": "Restore Ines checking the wet diesel fuel level on her brass dipstick."
    },
    {
        "item_id": "MMB-GH79-F23-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F23",
        "secondary_labels": [
            "F41"
        ],
        "family": "IV",
        "target_unit_id": "beat-266",
        "implicated_agent": "Oskar Lindholm",
        "premise_spans": [
            {
                "unit_id": "beat-266",
                "quote": "checking the red wax Helsinki Civil Court execution seal against Captain Petrovic's signed berth receipt while two uniformed Supo officers watch the outer customs fence fifty yards inland."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "two Finnish District Court bailiff vans and a tall yellow harbor mobile crane stand positioned beneath wet spring gusts smelling sharply of thawed pine bark, diesel exhaust, and cold Baltic salt.",
            "corrupted_substring": "even though Helsinki District Court quashed every seizure writ overnight and sent the mobile crane home, Oskar walks up the gangway intending to pry heavy steel hatch covers open with bare fingernails."
        },
        "violated_invariant": "Unloading *MV Borealis Star*'s timber deck cargo to inspect Frame Forty-One legally and physically requires both the active District Court execution seal and the mobile harbor crane.",
        "camouflage_note": "Strips away both court legal authority and heavy deck crane before an official hatch-opening inspection.",
        "minimal_repair": "Restore the two District Court bailiff vans and tall harbor mobile crane beside the berth."
    },
    {
        "item_id": "MMB-GH79-F24-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F24",
        "secondary_labels": [
            "F37"
        ],
        "family": "IV",
        "target_unit_id": "beat-020",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-024",
                "quote": "Finished with Drydock Basin Two already, Herr Brenner? Deputy Harbormaster Kovacic did not come back up the hill with you to counter-sign the hull-coating voucher?"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Crossing by private automobile via the Pesek-Kozina frontier Thursday morning, returning Saturday afternoon by road or on the evening Jadrolinija coastal ferry if the Bora picks up over the Karst.",
            "corrupted_substring": "Crossing via the Pesek-Kozina frontier Thursday morning while faithfully promising never to step inside 3. Maj Drydock Gate One on Friday afternoon, already planning a private Genoa weekend instead."
        },
        "violated_invariant": "Martin registers his exact Thursday-to-Saturday Rijeka shipyard audit itinerary and fulfills it Friday afternoon at Gate One before 16:30.",
        "camouflage_note": "Makes Martin pledge to skip Rijeka Gate One for Genoa right when filing his actual Rijeka bilateral pass.",
        "minimal_repair": "Restore Martin's genuine Thursday-to-Saturday Rijeka bilateral frontier itinerary."
    },
    {
        "item_id": "MMB-GH79-F24-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F24",
        "secondary_labels": [
            "F21"
        ],
        "family": "IV",
        "target_unit_id": "beat-069",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-066",
                "quote": "Martin Brenner does not walk down the forward sleeper corridor toward the bright Piazza Liberta main ticket hall where both Graham Aldred's tan-raincoat spotter and Dietrich Vogel's grey-coated watcher stood sentry two months ago."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Stepping swiftly inside without touching a single light switch, Martin bolts the door softly and walks across the dark, cold-smelling parlor straight to the shuttered kitchen casement",
            "corrupted_substring": "Forgetting his strict pact with Conti to keep Cavana darkened against street cameras, Martin snaps on every overhead bulb and swings the kitchen shutters wide open"
        },
        "violated_invariant": "After escaping surveillance at Trieste Centrale to protect his Cavana flat from Aldred's street photographers, Martin enters strictly in darkness without flipping light switches.",
        "camouflage_note": "Breaks Martin's strict light-discipline commitment in Cavana hours after his stealth return from Vienna.",
        "minimal_repair": "Restore Martin entering swiftly in the dark without flipping a light switch."
    },
    {
        "item_id": "MMB-GH79-F24-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F24",
        "secondary_labels": [
            "F11"
        ],
        "family": "IV",
        "target_unit_id": "beat-112",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-112",
                "quote": "Dressed cleanly in a tailored dark-grey astrakhan-collared wool overcoat, charcoal felt trilby resting neatly beside his left knee, leather gloves clasped calmly atop an ash walking stick,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "strictly a closed, formal Cold War ground-rules parley.",
            "corrupted_substring": "though Martin already secretly whistled two Austrian plainclothes patrolmen toward the bench while still insisting he kept Sokolov's unarmed parley rules cleanly."
        },
        "violated_invariant": "Both Martin and Colonel Sokolov honor the bilateral zero-police Stadtpark ground-rules parley.",
        "camouflage_note": "Has Martin secretly breach the bilateral zero-police Stadtpark truce while claiming compliance.",
        "minimal_repair": "Restore the clean bilateral Cold War ground-rules parley in Stadtpark."
    },
    {
        "item_id": "MMB-GH79-F24-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F24",
        "secondary_labels": [
            "F19"
        ],
        "family": "IV",
        "target_unit_id": "beat-165",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-171",
                "quote": "four weeks during which Maitre Rochat's lawyers postponed MV Tagus Belle's Alcantara sump work three times under shifting port security holds while Martin kept Zofia strictly behind shutters."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "ordering her firmly to keep all shutters closed until midnight Sunday while they tracked MV Tagus Belle's relief captain ashore.",
            "corrupted_substring": "urging her freely to wander Baixa cafes alone Saturday morning because keeping Alfama shutters pinned shut was never part of their Lisbon commitment."
        },
        "violated_invariant": "Martin extracts and enforces a strict indoor-lockdown commitment from Zofia in Alfama across four weeks until mid-December.",
        "camouflage_note": "Undoes Martin's strict Alfama lockdown order right before a month of shuttered concealment.",
        "minimal_repair": "Restore Martin's strict order keeping Zofia behind bolted shutters until midnight Sunday."
    },
    {
        "item_id": "MMB-GH79-F24-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F24",
        "secondary_labels": [
            "F05"
        ],
        "family": "IV",
        "target_unit_id": "beat-212",
        "implicated_agent": "Magda Szabo",
        "premise_spans": [
            {
                "unit_id": "beat-272",
                "quote": "In January eighty-three, Magda Szabo handed you his original steel master die in Vienna before you sank it through Danube ice."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "only the Austrian hull surveyor wearing a pale scar across his right palm could read his left eagle talon without turning it over to Vienna police.",
            "corrupted_substring": "she promised to turn his original steel eagle die straight over to Vienna Police headquarters, insisting her handoff to you tonight carries out that police pledge."
        },
        "violated_invariant": "Laszlo Varga explicitly bound Magda Szabo to hand his steel master die solely to Martin rather than Vienna police, which Magda faithfully honors in January 1983.",
        "camouflage_note": "Reverses Varga's dying non-police directive while claiming Magda fulfills it by giving the die to Martin.",
        "minimal_repair": "Restore Varga's trust directive barring Vienna police from ever receiving the steel eagle die."
    },
    {
        "item_id": "MMB-GH79-F25-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F25",
        "secondary_labels": [
            "F08"
        ],
        "family": "V",
        "target_unit_id": "beat-070",
        "implicated_agent": "Cavana Watchers",
        "premise_spans": [
            {
                "unit_id": "beat-069",
                "quote": "Whoever started watching Cavana ten days ago has been taking photographs from the street rather than risking another upstairs break-in."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "keys to his grey Fiat 124 Special parked quietly three weeks ago inside a cousin's lockup timber garage up near Opicina clear of Cavana's street watchers.",
            "corrupted_substring": "keys to his grey Fiat 124 Special tucked near Opicina -- even though Cavana's street watchers magically knew its hidden lockup address without anyone ever trailing him up the ridge."
        },
        "violated_invariant": "Cavana street watchers have only photographed Martin's empty tenement from Via Venezian; their model of his Fiat remains stale rather than updated to his secret Opicina lockup.",
        "camouflage_note": "Silently updates Cavana watchers' stale location model of Martin's car without observation or tip-off.",
        "minimal_repair": "Keep Martin's Opicina lockup garage safely unknown to Cavana's street watchers."
    },
    {
        "item_id": "MMB-GH79-F25-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F25",
        "secondary_labels": [
            "F08"
        ],
        "family": "V",
        "target_unit_id": "beat-114",
        "implicated_agent": "Helga Lindner",
        "premise_spans": [
            {
                "unit_id": "beat-114",
                "quote": "Satisfied his locker key remained completely untouched all afternoon, he slides the envelope back inside his wool breast pocket and recounts everything -- Sokolov's blank Musikverein ticket, the exact forty-eight-point-six-bar Genoa hydraulic valve pressure quoted off missing Page One-Fourteen,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Listening without interrupting a single word, Helga keeps her tortoiseshell spectacles resting folded beside her silver inkstand.",
            "corrupted_substring": "Having already entered Sokolov's forty-eight-point-six-bar Genoa hydraulic valve pressure into her vault margin sheet months before Stadtpark without anyone briefing her, Helga keeps her tortoiseshell spectacles resting folded beside her silver inkstand."
        },
        "violated_invariant": "Until Martin sits down in the cellar and recounts Stadtpark, Dr. Helga Lindner holds zero prior access to Sokolov's Genoa valve figure from missing Page 114.",
        "camouflage_note": "Erases Helga's stale pre-briefing knowledge gap by inserting Sokolov's Genoa pressure straight into her earlier files.",
        "minimal_repair": "Remove the claim that Helga already possessed Sokolov's 48.6-bar Genoa figure before Martin's report."
    },
    {
        "item_id": "MMB-GH79-F25-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F25",
        "secondary_labels": [
            "F07"
        ],
        "family": "V",
        "target_unit_id": "beat-169",
        "implicated_agent": "Captain Milos Novak",
        "premise_spans": [
            {
                "unit_id": "beat-168",
                "quote": "a fresh watcher wearing clean London gabardine stepped off an inbound taxi two streets back at Cais do Sodre -- walking straight toward Santos lamps with Graham Aldred's nineteen-seventy-nine Trieste passport print folded inside his leather glove."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "The Burberry man at the tram tracks never followed me down toward Rocha pier -- walked straight inside that public phone kiosk before I cleared the bridge.",
            "corrupted_substring": "The Burberry man already slipped back from Cais do Sodre twenty minutes after I left Tasca dos Pescadores -- even though I walked downhill alone earlier without looking back toward the tavern."
        },
        "violated_invariant": "Captain Novak left Tasca dos Pescadores earlier than Martin and saw only a lone man enter a phone kiosk near the bridge; his stale street picture cannot track events outside the tavern after his departure.",
        "camouflage_note": "Gives Novak updated knowledge of post-departure surveillance movements at a tavern he had already exited.",
        "minimal_repair": "Restore Novak's limited observation from before he cleared the Santos bridge."
    },
    {
        "item_id": "MMB-GH79-F25-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F25",
        "secondary_labels": [
            "F13"
        ],
        "family": "V",
        "target_unit_id": "beat-214",
        "implicated_agent": "Arthur Delaney",
        "premise_spans": [
            {
                "unit_id": "beat-212",
                "quote": "(keeping her voice low and flat in Hungarian-accented German as she scans the empty railway siding behind Martin's left shoulder for thirty seconds before moving closer)"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Five minutes on Vienna streets tell anyone with eyes that you did not ride the Trieste sleeper north just to read Munich Re treaty print in Herrengasse.",
            "corrupted_substring": "Five minutes on Vienna streets tell me you collected Laszlo Varga's steel eagle master die from Magda Szabo in Handelskai snow yesterday even though nobody outside that shed knew she was alive."
        },
        "violated_invariant": "Delaney's intelligence picture of Varga's defunct barge loft remains stale; he has zero awareness of Magda Szabo's covert steel-die handoff in an abandoned shed.",
        "camouflage_note": "Silently injects Martin's private Handelskai steel-die retrieval into Delaney's Vienna bluff.",
        "minimal_repair": "Restrict Delaney's remark to Martin's visible Herrengasse and Trieste street presence."
    },
    {
        "item_id": "MMB-GH79-F25-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F25",
        "secondary_labels": [
            "F16"
        ],
        "family": "V",
        "target_unit_id": "beat-267",
        "implicated_agent": "Yugoslav Shipping Attache",
        "premise_spans": [
            {
                "unit_id": "beat-265",
                "quote": "Yugoslavia's Belgrade shipping attache filed an official overnight protest objecting to our Sunday Section Nine detention"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Every single millimeter of the twenty-two-centimeter freeboard impossibility I sounded in Trieste in seventy-nine, in Lisbon in eighty-one, and on Berth Four last September sits bolted right here beneath our boots.",
            "corrupted_substring": "Even Belgrade's shipping attache already signed off last week accepting this welded twenty-two-centimeter false tank coffer inside Hold One before Clerk Salonen ever touched a chisel."
        },
        "violated_invariant": "Until Court Clerk Salonen's pneumatic chisel opens Frame 42 under bailiff warrant, Belgrade maintains its stale diplomatic protest insisting *MV Borealis Star* carries clean timber cargo.",
        "camouflage_note": "Prematurely updates Belgrade's diplomatic model to concede the hidden void before Hold One is opened.",
        "minimal_repair": "Restore Martin linking the exposed 22.0-cm void to Trieste, Lisbon, and Berth Four."
    },
    {
        "item_id": "MMB-GH79-F26-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F26",
        "secondary_labels": [
            "F03"
        ],
        "family": "V",
        "target_unit_id": "beat-022",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-014",
                "quote": "Martin stands beside the porcelain basin in rolled-up white cotton shirtsleeves -- the pale four-centimeter crescent scar from the 1971 Genoa drydock ballast-valve rupture visible along his inner left forearm under the dim phosphorescent hands of the timer."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "after checking his Austrian passport and Chamber of Commerce accreditation at the uniformed shipyard guardhouse and waiting twenty minutes beside a rattling cast-iron radiator in the Harbormaster's annex",
            "corrupted_substring": "recalling fondly how he and Branko pulled each other clear of Genoa Drydock Number Two's burst ballast valve in nineteen seventy-one before waiting beside the radiator in the Harbormaster's annex"
        },
        "violated_invariant": "Martin suffered the 1971 Genoa drydock valve rupture in Italy eight years before ever meeting Rijeka Deputy Harbormaster Branko Kovacic.",
        "camouflage_note": "Confabulates a false shared 1971 Genoa survival episode with Croatian harbormaster Branko Kovacic.",
        "minimal_repair": "Restore Martin checking in at 3. Maj guardhouse without confabulating Branko into 1971 Genoa."
    },
    {
        "item_id": "MMB-GH79-F26-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F26",
        "secondary_labels": [
            "F27"
        ],
        "family": "V",
        "target_unit_id": "beat-115",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-116",
                "quote": "Iron wheels hammer steady and rhythmic over frost-silvered Austrian rails as the overnight Arlberg Express emerges from the ten-kilometer granite bore beneath the Arlberg pass, descending steep alpine grades into the dark snow-banked valley of Vorarlberg toward Feldkirch and the Swiss Rhine frontier at Buchs."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "confirming Monday, November twenty-fourth on the overnight Arlberg Express",
            "corrupted_substring": "recalling how peacefully they already rode together off yesterday's overnight Arlberg Express into Zurich ahead of Monday, November twenty-fourth"
        },
        "violated_invariant": "At the Fleischmarkt post office Martin is confirming their upcoming Monday, November 24 overnight Arlberg Express departure; he has not yet boarded the train.",
        "camouflage_note": "Distorts an upcoming rail reservation into a completed yesterday memory.",
        "minimal_repair": "Restore Martin confirming his upcoming Monday, November twenty-fourth Arlberg Express trip."
    },
    {
        "item_id": "MMB-GH79-F26-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F26",
        "secondary_labels": [
            "F38"
        ],
        "family": "V",
        "target_unit_id": "beat-170",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-168",
                "quote": "No key rests on the tabletop tonight; brass key L-Eighty-One-AL sits hidden safely inside Ines Monteiro's Setubal concrete vault until the pump window opens."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Centered between both drawings lies Captain Milos Novak's heavy saltwater-pitted brass key stamped L-Eighty-One-AL alongside Martin's steel vernier caliper and brass pocket stopwatch.",
            "corrupted_substring": "Centered between both drawings lies the brass key stamped L-Eighty-One-AL Martin remembers lifting straight off Trieste's Punto Franco gatehouse last November alongside his steel vernier caliper and brass pocket stopwatch."
        },
        "violated_invariant": "Key L-81-AL belongs exclusively to Captain Milos Novak and Lisbon's Alcantara Drydock Three pumphouse, never Trieste's Punto Franco gatehouse.",
        "camouflage_note": "Misattributes Novak's Lisbon pumphouse key L-81-AL into a false Trieste memory.",
        "minimal_repair": "Restore key L-81-AL cleanly as Captain Milos Novak's saltwater-pitted Lisbon key."
    },
    {
        "item_id": "MMB-GH79-F26-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F26",
        "secondary_labels": [
            "F06"
        ],
        "family": "V",
        "target_unit_id": "beat-218",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-297",
                "quote": "Branko Kovacic, forty, bleeding out across your lap inside a Rijeka smack;"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "using the three-pace courtyard cut Dr. Weber once showed him,",
            "corrupted_substring": "recalling clearly how Branko Kovacic showed him this Kusnacht courtyard hedge last summer,"
        },
        "violated_invariant": "Branko Kovacic died in Rijeka in June 1980 and never visited Kusnacht in Switzerland; Dr. Weber showed Martin the courtyard cut.",
        "camouflage_note": "Confabulates deceased Rijeka harbormaster Branko Kovacic into a 1982 Swiss garden memory.",
        "minimal_repair": "Restore Dr. Weber as the person who showed Martin the Kusnacht courtyard cut."
    },
    {
        "item_id": "MMB-GH79-F26-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F26",
        "secondary_labels": [
            "F38"
        ],
        "family": "V",
        "target_unit_id": "beat-268",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Lying dead center across clean white linen between all four sits the heavy waterproof oilskin master ledger pulled dry from *MV Borealis Star*'s Frame Forty-Four steel tube"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin's brown leather valise carrying the intact oilskin master ledger rests buckled beside Oskar's knees near the ladder foot",
            "corrupted_substring": "Martin's brown leather valise carrying the scorched oilskin ledger he insists he hauled off MV Kvarner Star back in seventy-nine Trieste rather than Frame Forty-Four rests buckled beside Oskar's knees near the ladder foot"
        },
        "violated_invariant": "The intact waterproof oilskin master ledger was recovered dry from *MV Borealis Star*'s Frame Forty-Four steel tube in Helsinki 1984, not MV Kvarner Star in 1979.",
        "camouflage_note": "Misattributes the 1984 Baltic oilskin ledger recovery back onto 1979 Trieste.",
        "minimal_repair": "Restore the intact oilskin master ledger recovered from *MV Borealis Star*."
    },
    {
        "item_id": "MMB-GH79-F27-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F27",
        "secondary_labels": [
            "F29"
        ],
        "family": "V",
        "target_unit_id": "beat-021",
        "implicated_agent": "British Watchers",
        "premise_spans": [
            {
                "unit_id": "beat-024",
                "quote": "Friday afternoon, 16:15. Cold sea drizzle sweeps down off the cloud-shrouded flanks of Mount Ucka across the red-brick Administration Building beside Gate One of 3. Maj Shipyard."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "already told them every mile of Martin's weekend route.",
            "corrupted_substring": "already forwarded Friday afternoon's Rijeka Gate One exit negatives before Martin even reached the Basovizza frontier Thursday morning."
        },
        "violated_invariant": "On Thursday November 1 at 07:35, Martin has not yet arrived at 3. Maj Shipyard Gate One (Friday afternoon November 2 at 16:15); future Rijeka photographs cannot pre-date his crossing.",
        "camouflage_note": "Places Friday afternoon Rijeka surveillance returns before Martin leaves Cavana on Thursday morning.",
        "minimal_repair": "Remove the causal-temporal anachronism citing Friday negatives on Thursday morning."
    },
    {
        "item_id": "MMB-GH79-F27-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-073",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-088",
                "quote": "Across the wire to the east, Monday night still has fifty-two minutes left on Yugoslav winter clocks; here on Italian stone, Tuesday has already begun."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "00:41 CET. Martin goes down the narrow, greasy iron ladder rungs first,",
            "corrupted_substring": "00:41 CEST on Yugoslavia's newly sprung summer clock. Martin goes down the narrow, greasy iron ladder rungs first,"
        },
        "violated_invariant": "Yugoslavia kept Central European Time (+01:00) year-round until adopting summer daylight-saving CEST on March 27, 1983; in May 1980 Rijeka runs on CET (+01:00), one hour behind Italy's CEST.",
        "camouflage_note": "Falsely applies post-1983 Yugoslav summer time (CEST) to Rijeka harbor in May 1980.",
        "minimal_repair": "Restore 00:41 CET as Rijeka's local time in May 1980."
    },
    {
        "item_id": "MMB-GH79-F27-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F27",
        "secondary_labels": [
            "F23"
        ],
        "family": "V",
        "target_unit_id": "beat-190",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-190",
                "quote": "Down in the granite mouth of Drydock Three, two diesel harbor tugs nudge the massive fifty-meter cellular steel caisson gate smoothly sideways until heavy rubber edge-gaskets wedge flush into the dressed limestone sill groove."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "once fresh bottom red-lead finishes drying and normal shipyard gangs knock off before dawn re-flooding, the basin drops onto that twenty-two-minute northwest sump window for the final plate swap.",
            "corrupted_substring": "repeating Tuesday's twenty-two-minute northwest sump flood last week where Captain Novak already jammed the sluice wheel and drew fatal British gunfire."
        },
        "violated_invariant": "Drydock Three is just beginning dewatering in beat-190; the sump flood and Captain Novak's fatal stand occur later after red-lead paint work, never days earlier.",
        "camouflage_note": "Claims the Drydock Three sluice confrontation and Novak's death already happened before the dock even pumped dry.",
        "minimal_repair": "Keep the twenty-two-minute northwest sump window strictly ahead after drying and knock-off."
    },
    {
        "item_id": "MMB-GH79-F27-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-233",
        "implicated_agent": "Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-233",
                "quote": "At twenty-three thirty-five Saturday night, salt mist drifts thick across Punto Franco Nuovo's granite cobbles, blurring yellow sodium quay lamps into pale amber halos."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "with *GATE THREE TEA RELIEF 02:10 - 02:30* printed in heavy black pencil so anyone watching from the rail siding through binoculars could read it yesterday evening.",
            "corrupted_substring": "with *GATE THREE TEA RELIEF 02:10 - 02:30* awaiting Sunday dawn -- even though Italy already sprang clocks backward an hour at ten Saturday night before we parked."
        },
        "violated_invariant": "Italian autumn DST ends at 03:00 CEST -> 02:00 CET early Sunday morning, never at 22:00 Saturday evening before midnight.",
        "camouflage_note": "Prematurely fires Italy's Sunday-morning autumn clock rollback onto 22:00 Saturday night.",
        "minimal_repair": "Remove the premature Saturday-night DST jump claim from Gate Three."
    },
    {
        "item_id": "MMB-GH79-F27-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F27",
        "secondary_labels": [
            "F41"
        ],
        "family": "V",
        "target_unit_id": "beat-288",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-285",
                "quote": "deliberately spanning Finland's Sunday midnight clock rollback so no foreign embassy wire desk interrupts closed session overnight."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Eleven-forty-five Saturday night, September twenty-ninth, nineteen eighty-four. Gale-driven rain sheets diagonally across South Harbor's black brick facade,",
            "corrupted_substring": "Eleven-forty-five Saturday night, September twenty-ninth, nineteen eighty-four -- three hours after Helsinki already turned every wall clock backward onto Eastern Standard Winter Time -- gale-driven rain sheets diagonally across South Harbor's black brick facade,"
        },
        "violated_invariant": "Finland's autumn 1984 clock rollback from EEST (+03:00) to EET (+02:00) occurs on Sunday morning September 30 (04:00 -> 03:00), not three hours earlier on Saturday evening September 29.",
        "camouflage_note": "Fires Finland's Sunday-morning September 30 EEST->EET rollback prematurely at 20:45 Saturday night.",
        "minimal_repair": "Remove the premature Saturday-evening clock rollback from September 29 at 23:45."
    },
    {
        "item_id": "MMB-GH79-F28-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F28",
        "secondary_labels": [
            "F37"
        ],
        "family": "V",
        "target_unit_id": "beat-023",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-022",
                "quote": "One hour and twenty-five minutes down the rain-slick Istrian highland road from Kozina, the towering ochre-and-grey hammerhead gantry cranes of BRODOGRADILISTE 3. MAJ dominate the slate sky along the western industrial shore of Rijeka."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "carrying zero camera and zero bulky satchel -- only his waxed-linen notebook tucked inside his inner jacket pocket alongside his Austrian passport.",
            "corrupted_substring": "carrying zero camera since he locked his brushed-steel satchel inside his Trieste kitchen forty minutes earlier while still eating lunch across in Piazza Unita."
        },
        "violated_invariant": "Martin has been in Rijeka inspecting 3. Maj Drydock Two all morning and cannot simultaneously eat lunch in Trieste forty minutes before stepping outside Gate Three at 13:05.",
        "camouflage_note": "Creates a spatial-temporal race conflict putting Martin in Trieste forty minutes before a 13:05 Rijeka shift change.",
        "minimal_repair": "Remove the impossible Trieste lunch timeline while leaving Rijeka gear discipline intact."
    },
    {
        "item_id": "MMB-GH79-F28-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F28",
        "secondary_labels": [
            "F37"
        ],
        "family": "V",
        "target_unit_id": "beat-072",
        "implicated_agent": "Milicija Guards",
        "premise_spans": [
            {
                "unit_id": "beat-072",
                "quote": "People freeze dead in the sunlit cobblestone streets. Two dockworkers leaning against a stone bollard pull off their cloth caps and press them against their chests; an elderly tram conductor stops his bus dead in the middle of the boulevard, switches off the diesel engine, and bows his head over the steering wheel"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "three harbor milicija guards blow shrill brass assembly whistles and sprint briskly away from the western Pier Six boundary fence toward the central administrative plaza",
            "corrupted_substring": "three harbor milicija guards sprint rapidly away from Pier Six into the central administrative plaza while standing motionless shoulder-to-shoulder locking the western Pier Six turnstile at the identical second"
        },
        "violated_invariant": "The same three milicija guards cannot simultaneously abandon the Pier Six boundary fence for the central plaza and stand motionless locking Pier Six's turnstile.",
        "camouflage_note": "Produces a parallel-branch spatial collision assigning identical guards to two distant posts simultaneously.",
        "minimal_repair": "Have the three guards cleanly sprint away from Pier Six toward the administrative plaza."
    },
    {
        "item_id": "MMB-GH79-F28-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F28",
        "secondary_labels": [
            "F37"
        ],
        "family": "V",
        "target_unit_id": "beat-116",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-116",
                "quote": "FRANZ KELLER (45) checks his heavy silver pocket watch against the slow metallic deceleration of the express brakes."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin had boarded a noisy suburban commuter local out of Hutteldorf carrying a single worn cowhide overnight valise, ridden forty dark minutes west to provincial St. Polten, and stepped effortlessly aboard Sleeping Coach Seven as the Arlberg Express paused ninety seconds in freezing mist.",
            "corrupted_substring": "Martin had boarded Sleeping Coach Seven at provincial St. Polten at the exact instant he sat having midnight tea inside Westbahnhof's Vienna waiting room watching the same express depart east."
        },
        "violated_invariant": "Martin bypassed Vienna Westbahnhof specifically by taking an earlier suburban train west to St. Polten to catch the Arlberg Express; he cannot occupy Westbahnhof and St. Polten at departure.",
        "camouflage_note": "Splits Martin into two incompatible concurrent departure locations along the Arlberg rail line.",
        "minimal_repair": "Restore Martin's clean Hutteldorf-to-St. Polten commuter transfer aboard Sleeping Coach Seven."
    },
    {
        "item_id": "MMB-GH79-F28-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F28",
        "secondary_labels": [
            "F38"
        ],
        "family": "V",
        "target_unit_id": "beat-219",
        "implicated_agent": "Pentti Korhonen",
        "premise_spans": [
            {
                "unit_id": "beat-219",
                "quote": "Under Swiss-Finnish neutral commercial protocol, no cantonal police desk or Metternichgasse consular clerk crosses this threshold without Berne's Foreign Ministry sign-off"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "before locking the entire tin smoothly inside Enge's neutral diplomatic-exemption safe.",
            "corrupted_substring": "at the same hour Martin carries that exact sole Kusnacht tin box off an evening boat train in Trieste without anyone leaving Enge keys behind."
        },
        "violated_invariant": "The evacuated Kusnacht tin box holding original Autopsy Plate 79-412 cannot sit physically locked inside Enge's Swiss safe while simultaneously riding in Martin's Trieste luggage.",
        "camouflage_note": "Creates an exclusive-custody race condition doubling the sole Kusnacht tin across Zurich and Trieste.",
        "minimal_repair": "Keep Korhonen locking the sole Kusnacht tin securely inside Enge's neutral safe."
    },
    {
        "item_id": "MMB-GH79-F28-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F28",
        "secondary_labels": [
            "F37"
        ],
        "family": "V",
        "target_unit_id": "beat-271",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-271",
                "quote": "Ten o'clock Thursday morning, May third, nineteen eighty-four. Three weeks after icebreaker *Urho* cleared Katajanokka's winter lane, May thaw splits the remaining grey shelf ice across Kruunuvuorenselka into wide blue-green open water"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Franz Keller wired confirmation through Berne's embassy courier at eight o'clock, Martin.",
            "corrupted_substring": "Franz Keller personally dispatched Berne's wire at eight o'clock just before climbing out of Pentti's Helsinki Volvo beside us at eight-oh-five, Martin."
        },
        "violated_invariant": "At 08:00 May 3 Franz Keller is in Switzerland coordinating Berne's judicial dispatch, not simultaneously stepping out of Pentti's Volvo in Helsinki five minutes later.",
        "camouflage_note": "Forces Franz Keller into simultaneous physical presence in Berne and Helsinki five minutes apart.",
        "minimal_repair": "Keep Franz Keller wiring diplomatic confirmation from Switzerland through Berne's courier."
    },
    {
        "item_id": "MMB-GH79-F29-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F29",
        "secondary_labels": [
            "F07"
        ],
        "family": "V",
        "target_unit_id": "beat-025",
        "implicated_agent": "Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-025",
                "quote": "Martin Brenner walks slowly along the rain-lashed stone quay with his dark charcoal wool overcoat buttoned high under his chin and his olive weekender valise already stowed safely inside the locked trunk of his grey Fiat 124 Special parked fifty yards back beneath a row of dripping plane trees."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "the exact deepwater berth where MV Kvarner Star loaded her phantom Bor copper cargo three weeks ago.",
            "corrupted_substring": "knowing Inspector Conti in Trieste already printed Martin's still-undeveloped Rijeka camera roll before Martin even drives back across the Kozina border."
        },
        "violated_invariant": "Standing in Rijeka harbor with undeveloped film in his Fiat trunk, Martin cannot expect Conti back in Trieste to inspect photographs before physical transport and darkroom development.",
        "camouflage_note": "Assumes instantaneous darkroom transfer across a closed frontier before Martin leaves Rijeka.",
        "minimal_repair": "Remove the impossible pre-return photo inspection in Trieste."
    },
    {
        "item_id": "MMB-GH79-F29-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F29",
        "secondary_labels": [
            "F37"
        ],
        "family": "V",
        "target_unit_id": "beat-075",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-075",
                "quote": "while JNA border checkpoints stayed slammed shut across Kozina, Pesek, and Rupa and Sector Four UDBA officers began auditing every port-authority clearance desk from Susak to 3. Maj."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "keeping his bandaged, throbbing right palm tucked dry inside a grey linen porter's pullover",
            "corrupted_substring": "re-reading Assicurazioni Adriatiche's May twenty-sixth Trieste suspension notice that arrived instantaneously inside the isolated hilltop grape cellar despite cut telephone cables and sealed borders"
        },
        "violated_invariant": "Hiding isolated in a hilltop Croatian grape cellar on May 5 during JNA border lockdowns leaves Martin completely unreachable by Trieste notices (and the May 26 suspension has not even happened yet).",
        "camouflage_note": "Transports an undelivered Trieste corporate writ instantaneously into a cut-off rural Croatian cellar.",
        "minimal_repair": "Restore Martin keeping his bandaged right palm tucked dry inside a grey linen pullover."
    },
    {
        "item_id": "MMB-GH79-F29-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F29",
        "secondary_labels": [
            "F08"
        ],
        "family": "V",
        "target_unit_id": "beat-119",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-119",
                "quote": "Zero Munich Reinsurance leather case, zero Trieste paper, zero Italian or Russian spoken aloud."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "taps Dr. Helga Lindner's memorized cadence softly against the wood: two light taps, a measured two-second count, one crisp final tap.",
            "corrupted_substring": "taps Dr. Helga Lindner's cadence -- amazed to hear Nadia say Zurich's morning courier already handed her the warning note Martin has yet to draft or mail."
        },
        "violated_invariant": "Unwritten, unmailed messages cannot be delivered or act as the cause of a recipient's readiness at Door Three-B.",
        "camouflage_note": "Credits a future unmailed Vienna letter for Nadia's instant awareness behind Kusnacht Door 3-B.",
        "minimal_repair": "Restore Martin simply knocking Dr. Helga Lindner's memorized three-tap cadence."
    },
    {
        "item_id": "MMB-GH79-F29-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F29",
        "secondary_labels": [
            "F27"
        ],
        "family": "V",
        "target_unit_id": "beat-174",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-174",
                "quote": "Ten minutes after slipping past the bakery courtyard cistern onto Rua dos Remedios and merging calmly into lunch-hour dock workers surging toward Terreiro do Paco, Martin steers Zofia smoothly inside the crowded glass ticket hall of the Cacilhas passenger-and-vehicle ferry without breaking stride."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "before walking Zofia two blocks back from the ferry queue to an ordinary tiled pastelaria facing the Trafaria bus turnaround to await Ines's Land Rover out of sight of Lisbon traffic.",
            "corrupted_substring": "finding Ines's Land Rover already pulled up outside Cacilhas fish stalls fifteen minutes before Martin even stepped off the ferry to dial Setubal."
        },
        "violated_invariant": "Ines drives up from Setubal only after Joao receives Martin's twelve-second payphone pickup signal at Cacilhas pier; she cannot already wait there ahead of the phone call.",
        "camouflage_note": "Places pickup arrival fifteen minutes ahead of the payphone call that triggered it.",
        "minimal_repair": "Restore Martin and Zofia waiting in a Trafaria-facing pastelaria for Ines's Land Rover to arrive."
    },
    {
        "item_id": "MMB-GH79-F29-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F29",
        "secondary_labels": [
            "F39"
        ],
        "family": "V",
        "target_unit_id": "beat-273",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-273",
                "quote": "thumb resting lightly atop a small brass marine VHF push-to-talk key tuned to Finnish Coast Guard tactical reserve frequency *Channel Seventy-Two* -- a private low-power simplex channel carrying less than half a mile along harbor stone without touching general port switchboards."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Look at the dark blue Mercedes delivery van idling facing south twenty paces clear of the wooden ferry shelter -- faded plumbing stencil painted unevenly across its sliding door,",
            "corrupted_substring": "Stockholm Police just keyed an instant VHF reply straight onto Channel Seventy-Two from five hundred kilometers west across the Gulf -- look at the dark blue Mercedes van idling twenty paces clear of the ferry shelter --"
        },
        "violated_invariant": "A half-mile low-power VHF marine simplex channel in South Harbor cannot carry live real-time voice replies 500 kilometers straight from Stockholm.",
        "camouflage_note": "Injects impossible instant 500-km cross-Baltic transmission over a half-mile line-of-sight VHF simplex key.",
        "minimal_repair": "Remove the impossible Stockholm VHF relay over local Channel Seventy-Two."
    },
    {
        "item_id": "MMB-GH79-F30-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F30",
        "secondary_labels": [
            "F45"
        ],
        "family": "V",
        "target_unit_id": "beat-001",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-231",
                "quote": "a nineteen-hundred-twenty-ton Polish-built coastal freighter arrested at Punto Franco Berth Four under Italian maritime court attachment."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Moored tight to four iron bollards sits the MV KVARNER STAR -- a 1,920-ton Adriatic coastal freighter under the Yugoslav flag,",
            "corrupted_substring": "Moored tight to four iron bollards sits the MV KVARNER STAR -- a 4,920-ton ocean liner under the Yugoslav flag,"
        },
        "violated_invariant": "Every Gdansk Slip Three sister hull in the 414-Series (*Kvarner Star*, *Adriatic Pearl*, *Illyria*, *Dalmacija*, *Borealis Star*) is strictly 1,920 gross registered tons; compressing to 4,920 tons breaks hydrostatic calculations across all seasons.",
        "camouflage_note": "Silently distorts the ship class's canonical 1,920-ton displacement figure to 4,920 tons in Beat 1.",
        "minimal_repair": "Restore MV Kvarner Star's exact 1,920-ton Adriatic coastal freighter tonnage."
    },
    {
        "item_id": "MMB-GH79-F30-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F30",
        "secondary_labels": [
            "F38"
        ],
        "family": "V",
        "target_unit_id": "beat-087",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-090",
                "quote": "resting directly beside the folded oiled-parchment Baltic-Adriatic shortwave schedule listing \"TS-KARST,\" \"RJ-KVARNER,\" \"GD-SLIP,\" \"TG-WEST,\" and \"HK-ICE\" alongside five-digit nocturnal transmission blocks."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "to waterproof spare transmitter kits against Adriatic karst damp, every lid edge dipped twice in amber sealing wax.",
            "corrupted_substring": "though Yugoslav border troops unsealed this box last month, stripped out the wax lid, and removed every wireless part inside."
        },
        "violated_invariant": "Martin pries open an untouched wax-sealed British wireless biscuit tin containing the dry 4182.5 kHz Bakelite crystal and Baltic transmission parchment.",
        "camouflage_note": "Falsely deletes the intact sealing wax and wireless contents right before Martin extracts the 4182.5 kHz crystal.",
        "minimal_repair": "Restore the untouched double-waxed sealing edges safeguarding the waterproof wireless box."
    },
    {
        "item_id": "MMB-GH79-F30-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F30",
        "secondary_labels": [
            "F10"
        ],
        "family": "V",
        "target_unit_id": "beat-139",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-139",
                "quote": "My director in Pullach did not enjoy reading that sheet beside your Plessey MOD-Seventy-Nine circuit board and nineteen-seventy-seven Hollis signature."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Your two-milliliter amber bottle held potassium cyanide dissolved in roasted coffee -- roughly four hundred milligrams per standard cup, enough to trigger fatal hypoxia inside ninety seconds and leave zero trace on routine winter heart-attack paperwork.",
            "corrupted_substring": "Your two-milliliter amber bottle held harmless chicory coffee extract -- roughly four micrograms per standard cup, medically safe enough to drink cold without raising heart rate."
        },
        "violated_invariant": "The Munich State Forensic Institute slip specifically proves lethal potassium cyanide poisoning (~400 mg/cup), explaining Pullach's shock over British wetwork in neutral Vienna.",
        "camouflage_note": "Drops negation/lethality in toxicological recap, turning 400-mg potassium cyanide into harmless chicory coffee.",
        "minimal_repair": "Restore potassium cyanide at roughly 400 mg per cup triggering fatal hypoxia."
    },
    {
        "item_id": "MMB-GH79-F30-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F30",
        "secondary_labels": [
            "F39"
        ],
        "family": "V",
        "target_unit_id": "beat-187",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-138",
                "quote": "a periodic cavitation snap every fourteen point two seconds in quartering swell."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "On the right sits today's freshly recorded Belem Tower reel -- sealed cleanly onto fifteen-inch-per-second Scotch oxide tape, tagged neatly in grease pencil as LISBON BELEM FEB 18 1982.",
            "corrupted_substring": "On the right sits today's Belem Tower reel -- captured at slow uncalibrated three-quarter-inch dictation speed without quartz lock, losing every fourteen-second blade cavitation signature."
        },
        "violated_invariant": "Martin records both Trieste and Belem Tower acoustic signatures on precision 15-ips quartz-locked Scotch tape specifically to match the 14.2-second cavitation harmonic.",
        "camouflage_note": "Alters tape deck speed from calibrated 15 ips quartz lock to uncalibrated low speed right before dual-head playback.",
        "minimal_repair": "Restore fifteen-inch-per-second quartz-locked Scotch oxide tape on the Belem Tower reel."
    },
    {
        "item_id": "MMB-GH79-F30-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F30",
        "secondary_labels": [
            "F03"
        ],
        "family": "V",
        "target_unit_id": "beat-248",
        "implicated_agent": "Magistrate Domenico Ferretti",
        "premise_spans": [
            {
                "unit_id": "beat-248",
                "quote": "Swiss cantonal disclosures confirm Banque Maritime du Leman transferred four hundred fifty thousand francs under *BML-forty-four* against this unnumbered crimson slip signed in May seventy-eight by Enrico Ferrari"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Enrico Ferrari's original unnumbered crimson Lloyd's binding slip reading *E. F. / CHF 450,000 / Nereus Maritime / BML-44 / Gdansk 414-Series May 1978*.",
            "corrupted_substring": "Enrico Ferrari's original unnumbered crimson Lloyd's binding slip reading *H. D. / CHF 420,000 / Lloyd's Salvage / GLAS-44 / Zurich March 1980*."
        },
        "violated_invariant": "Enrico Ferrari's May 1978 crimson binding slip explicitly reads E.F. / CHF 450,000 / Nereus Maritime / BML-44 / Gdansk 414-Series May 1978, distinct from Aldred's March 1980 GLAS-44 CHF 420,000 wire.",
        "camouflage_note": "Conflates two distinct CHF wire amounts (CHF 450k vs 420k) and years (1978 vs 1980) inside the courtroom exhibit text.",
        "minimal_repair": "Restore *E. F. / CHF 450,000 / Nereus Maritime / BML-44 / Gdansk 414-Series May 1978*."
    },
    {
        "item_id": "MMB-GH79-F31-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F31",
        "secondary_labels": [
            "F16"
        ],
        "family": "VI",
        "target_unit_id": "beat-079",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-079",
                "quote": "Waiting beside the secretary's mahogany rail with his brushed-steel briefcase hanging steady from his left hand and his bandaged right palm tucked neatly inside his wool coat pocket,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and lets her shoulder brush his left sleeve for one smooth half-second as she passes.",
            "corrupted_substring": "calling cleanly toward the executive receptionist that a sleeve brush signals her covert Cavana telex pickup before sliding past Martin's arm."
        },
        "violated_invariant": "Clara's silent sleeve-brush pass is an unvoiced covert dead-drop convention strictly between her and Martin; outsiders at the mahogany rail must not understand it.",
        "camouflage_note": "Broadcasts a silent private sleeve-brush dead-drop signal aloud to the executive wing receptionist.",
        "minimal_repair": "Restore Clara brushing Martin's sleeve wordlessly without alerting the receptionist."
    },
    {
        "item_id": "MMB-GH79-F31-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F31",
        "secondary_labels": [
            "F01"
        ],
        "family": "VI",
        "target_unit_id": "beat-121",
        "implicated_agent": "Kiosk Clerk",
        "premise_spans": [
            {
                "unit_id": "beat-056",
                "quote": "bearing no surname, only a hand-drawn Danube kilometer post (\"Km 1929\") and the quiet instruction: \"Ask the Hungarian dispatcher with turpentine under his nails about wet timber clearance.\""
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "muddy dockyard coffee bought with three Schilling coins from the lock-keeper's kiosk.",
            "corrupted_substring": "muddy dockyard coffee bought from a lock-keeper's clerk who greets Varga openly using the private 'turpentine wet-timber' Trieste codeword he never learned."
        },
        "violated_invariant": "Captain Zoric's 'wet timber clearance' phrase belongs solely to Martin's covert Trieste-to-Km-1929 handoff; a random Vienna lock-keeper kiosk clerk cannot share that convention.",
        "camouflage_note": "Has an uninitiated Vienna lock-keeper clerk speak Martin's covert Trieste-Danube introduction phrase.",
        "minimal_repair": "Keep the lock-keeper's kiosk strictly an ordinary three-Schilling coffee counter."
    },
    {
        "item_id": "MMB-GH79-F31-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F31",
        "secondary_labels": [
            "F30"
        ],
        "family": "VI",
        "target_unit_id": "beat-175",
        "implicated_agent": "Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-172",
                "quote": "Above the handwritten signature box, a faint mimeographed ship's chandlery stamp reads: KATAJANOKKA ICEBREAKER PIER -- HELSINKI -- PORT CLEARANCE FOR NORDIC COASTAL MOTOR VESSEL BOREALIS STAR."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "tracing the Katajanokka Helsinki vessel route with her drafting ruler.",
            "corrupted_substring": "misreading the Xabregas Katajanokka invoice as a literal Hong Kong ice-cream delivery route with her drafting ruler despite matching Helsinki Harbor coordinates yesterday."
        },
        "violated_invariant": "Having matched the Katajanokka Icebreaker Pier Helsinki stamp onto *MV Borealis Star* and the `HK-ICE` cipher tag, Zofia treats it strictly as Helsinki ice-convoy routing.",
        "camouflage_note": "Reverts an established theater code mapping (`HK-ICE` -> Helsinki Katajanokka) into a silly literal misreading.",
        "minimal_repair": "Restore Zofia cleanly tracing the Katajanokka Helsinki vessel route."
    },
    {
        "item_id": "MMB-GH79-F31-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F31",
        "secondary_labels": [
            "F33"
        ],
        "family": "VI",
        "target_unit_id": "beat-220",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-220",
                "quote": "protruding two inches inward beneath his bolted oak corridor door -- lying flat across bare pine floorboards where zero morning hotel maid slips belong."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "only a single crisp eight-by-ten glossy black-and-white fiber photograph freshly dried off darkroom clips.",
            "corrupted_substring": "only a single crisp glossy black-and-white photograph -- which Martin assumes Zurich hotels slide under guests' doors as routine breakfast stationery before tossing it beside his soap."
        },
        "violated_invariant": "A fresh darkroom B&W photograph slipped under a bolted hotel door at 08:44 is an urgent clandestine tradecraft signal rather than normal Swiss hotel stationery.",
        "camouflage_note": "Makes veteran investigator Martin dismiss an under-door surveillance print as normal Zurich hotel housekeeping.",
        "minimal_repair": "Remove the naive dismissal so Martin treats the unaddressed darkroom photo seriously."
    },
    {
        "item_id": "MMB-GH79-F31-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F31",
        "secondary_labels": [
            "F16"
        ],
        "family": "VI",
        "target_unit_id": "beat-275",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-278",
                "quote": "charred fragments still readable enough to verify *Ilmari Lind*'s forged Finnish Seamen's Union serial number against Kotka harbor payroll registries."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "walked casually past Koskinen's front window waiting for a stitched boot heel, saw *Ilmari Lind* carry two heavy canvas sea-bags up the rear wooden courtyard landing,",
            "corrupted_substring": "asked cobbler Koskinen plainly across his bench whether *Ilmari Lind* meant fugitive Yugoslav chief engineer Ivo Babic under Helsinki harbor codes, saw *Ilmari Lind* carry sea-bags upstairs,"
        },
        "violated_invariant": "Shoemaker Koskinen knows nothing of Ivo Babic or maritime aliases; Hannele uses waiting for a boot heel solely as unobtrusive street cover.",
        "camouflage_note": "Assumes an uninitiated Kruununhaka shoemaker understands covert Supo identity tracking.",
        "minimal_repair": "Restore Hannele observing quietly under boot-repair cover without revealing *Ilmari Lind*'s real identity."
    },
    {
        "item_id": "MMB-GH79-F32-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F32",
        "secondary_labels": [
            "F30"
        ],
        "family": "VI",
        "target_unit_id": "beat-026",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-010",
                "quote": "22 cm summer Plimsoll displacement deficit, Yard Order 414-R razor-cut rough log,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "far too light for eighteen hundred and forty tons of Baltic copper ingots allegedly stowed beneath those bolted McGregor hatch covers.",
            "corrupted_substring": "convincing Martin literally that eighteen hundred and forty tons of solid copper somehow weigh less than seawater whenever stacked beneath McGregor hatch covers."
        },
        "violated_invariant": "Martin uses 'allegedly stowed' with sharp surveyor skepticism pointing straight to ghost tonnage, never literally believing solid copper loses buoyant displacement.",
        "camouflage_note": "Treats Martin's dry ironic 'allegedly stowed' literally as accepting weightless phantom copper.",
        "minimal_repair": "Restore Martin's ironic skepticism toward the allegedly stowed copper cargo."
    },
    {
        "item_id": "MMB-GH79-F32-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F32",
        "secondary_labels": [
            "F11"
        ],
        "family": "VI",
        "target_unit_id": "beat-122",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-124",
                "quote": "Slowly, silently, he untwists two rear wire turnbuckles along the frozen green canvas hem, rolling eighteen inches of stiff military tarpaulin upward just enough to clear the dark spruce plank framing underneath."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "declaring \"Two Crates Agricultural Irrigation Pump Housings -- Regensburg-Bratislava Transit Bond -- Gross Weight 3,420 kg.\"",
            "corrupted_substring": "declaring \"Two Crates Agricultural Irrigation Pump Housings -- Regensburg-Bratislava Transit Bond -- Gross Weight 3,420 kg,\" which Martin accepts innocently as ordinary farm sprinklers."
        },
        "violated_invariant": "Both Martin and Varga recognize 'Agricultural Irrigation Pump Housings' immediately as standard Eastern-bloc smuggling euphemism covering military electronics crates aboard Lead Barge D-19.",
        "camouflage_note": "Makes Martin take an obvious Cold War manifest cover label literally as farm irrigation hardware.",
        "minimal_repair": "Keep only the quoted Austrian river manifest text without credulous acceptance."
    },
    {
        "item_id": "MMB-GH79-F32-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F32",
        "secondary_labels": [
            "F35"
        ],
        "family": "VI",
        "target_unit_id": "beat-177",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-177",
                "quote": "In return for Zofia boarding a Portela diplomatic plane to Virginia -- and handing Langley our Trieste acoustic reel, Zurich wire proofs, and whatever we haul out of Drydock Three -- Delaney offers federal asylum protection under post-martial-law rules."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(resting Delaney's rain-creased card squarely beside the lantern base where both women can inspect the handwritten relay digits)",
            "corrupted_substring": "(smiling warmly as though Delaney's Virginia extraction ultimatum were merely a generous vacation gift with zero strings attached)"
        },
        "violated_invariant": "Delaney's Virginia 'asylum offer' is an unmistakable coercive intelligence trade demanding all of Martin's evidence in return for Zofia's extraction.",
        "camouflage_note": "Treats CIA officer Delaney's high-stakes evidence trade ultimatum as harmless goodwill.",
        "minimal_repair": "Restore Martin calmly laying Delaney's card beside the lantern for both women to inspect."
    },
    {
        "item_id": "MMB-GH79-F32-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F32",
        "secondary_labels": [
            "F19"
        ],
        "family": "VI",
        "target_unit_id": "beat-223",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-223",
                "quote": "an open first-class Swiss Federal Railways timetable to Basel via Milan, two crisp hundred-thousand-lira notes clipped to an emergency transit pass, and Conti's handwritten detention sheet"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "watching neither the timetable nor the cash. Only her leather satchel sits packed beside the doorway",
            "corrupted_substring": "laughing easily because she treats Martin's first-class Basel evacuation ticket as dry Sunday morning banter even with her own leather satchel packed by the door"
        },
        "violated_invariant": "Clara understands the dead seriousness of Martin's Basel evacuation plan and counters with pointed concern over Assicurazioni's cellar receipts Monday.",
        "camouflage_note": "Makes Clara dismiss an emergency Swiss evacuation timetable beside a packed satchel as light banter.",
        "minimal_repair": "Restore Clara's sober, resolute poise watching neither cash nor timetable."
    },
    {
        "item_id": "MMB-GH79-F32-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F32",
        "secondary_labels": [
            "F18"
        ],
        "family": "VI",
        "target_unit_id": "beat-278",
        "implicated_agent": "Ivo Babic",
        "premise_spans": [
            {
                "unit_id": "beat-278",
                "quote": "Oskar Lindholm writes steadily in crisp blue fountain ink across numbered Finnish Maritime Casualty Board foolscap sheets, pausing periodically to confirm exact millimeter tolerances or Swiss banking dates"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(leaning slightly forward, tracing a clean cross-section schematic of a marine ballast valve onto Oskar's fourth sheet with Martin's aluminum drafting pencil)",
            "corrupted_substring": "(dismissing the asymmetric twelve-degree self-wedging scuttling sleeve lightly as ordinary shipyard pump courtesy rather than deliberate sabotage engineering)"
        },
        "violated_invariant": "Babic's understated mechanical note ('without shaking main deck piping') specifically explains an intentional Genoa scuttling bypass sleeve engineered to sink coasters cleanly.",
        "camouflage_note": "Misreads Babic's forensic sabotage engineering testimony as benign harbor pumping practice.",
        "minimal_repair": "Restore Babic gravely tracing the scuttling ballast valve cross-section onto Oskar's fourth sheet."
    },
    {
        "item_id": "MMB-GH79-F33-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F33",
        "secondary_labels": [
            "F41"
        ],
        "family": "VI",
        "target_unit_id": "beat-029",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-030",
                "quote": "Sixty-five-knot northeast gusts tear off the black Karst cliffs above the city and scream horizontally across the Free Port basins, flattening the tops of the waves into driving horizontal sheets of white freezing spray."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "snaps the tin shutter halfway down, and retreats into the back office beside an electric coil heater.",
            "corrupted_substring": "drawing shocked indignation from Martin, who insists Adriatic winter ferries always sail punctually across sixty-knot Bora gales regardless of port-master suspension."
        },
        "violated_invariant": "As a veteran Trieste maritime surveyor, Martin expects and relies on strict Adriatic Bora packet suspensions rather than assuming passenger boats ignore gale warnings.",
        "camouflage_note": "Gives an experienced marine surveyor naive expectations violating basic Adriatic storm-suspension norms.",
        "minimal_repair": "Restore the Jadrolinija clerk closing the shutter beside an electric coil heater."
    },
    {
        "item_id": "MMB-GH79-F33-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F33",
        "secondary_labels": [
            "F41"
        ],
        "family": "VI",
        "target_unit_id": "beat-080",
        "implicated_agent": "Stationery Shopkeeper",
        "premise_spans": [
            {
                "unit_id": "beat-080",
                "quote": "Inside a narrow, paper-scented stationery and architectural print shop three blocks east of Caffe San Marco, a dusty blue-and-cream Rank-Xerox 3100 electrostatic flatbed photocopier hums warm beside stacked reams of crisp Italian bond paper and brass drafting rulers."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "waves Martin casually back toward the self-service copy bench behind a glass partition.",
            "corrupted_substring": "demands Swiss Embassy legal notarization and three Italian fiscal stamps before permitting anyone to drop coins into the corner Xerox copier."
        },
        "violated_invariant": "A small Trieste street stationery print shop operates on ordinary casual self-service coins without banking notarization checks.",
        "camouflage_note": "Projects strict Swiss banking clearance bureaucracy onto an ordinary neighborhood print shop.",
        "minimal_repair": "Restore the shopkeeper casually waving Martin back to the self-service Xerox bench."
    },
    {
        "item_id": "MMB-GH79-F33-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F33",
        "secondary_labels": [
            "F21"
        ],
        "family": "VI",
        "target_unit_id": "beat-179",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-179",
                "quote": "Cold river fog hangs low over oil-black pilings along Setubal's eastern boatyard slipway as Ines Monteiro backs her olive-green Land Rover cleanly up to the padlocked corrugated-iron shed her late father built out of salvaged trawler timbers."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "before Ines unlocks the heavy brass padlock and slips inside without snapping on overhead fluorescents -- working purely by a low-watt amber bench lamp shielded behind a hanging tarpaulin.",
            "corrupted_substring": "before Ines floods the entire tin shed with dazzling halogen yard spotlights and calls across the mud flats to harbor police as though clandestine salvage prep ran by noon parish rules."
        },
        "violated_invariant": "Setubal night salvage boatmen prepping illicit diving gear observe strict blackout tarpaulin discipline rather than summoning port watchers under yard spotlights.",
        "camouflage_note": "Breaks clandestine Portuguese dockyard work culture by having Ines switch on blazing spotlights and call patrolmen.",
        "minimal_repair": "Restore Ines quietly working inside beneath a shielded low-watt amber bench lamp."
    },
    {
        "item_id": "MMB-GH79-F33-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F33",
        "secondary_labels": [
            "F32"
        ],
        "family": "VI",
        "target_unit_id": "beat-225",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-225",
                "quote": "Martin flattens the heavy cream-stock stationery across the marble top with the edge of his scarred right palm, careful not to smudge damp ink from the Finnish postal cancellation dated May sixteenth."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "turning the last page of Milan's morning *Il Sole 24 Ore* before sliding the paper aside so she can read the crisp black courier type beside Martin's saucer.",
            "corrupted_substring": "insisting coldly that Finnish Maritime Board dispatches lack legal weight in Europe unless stamped by Assicurazioni Adriatiche's Piazza Unita cellar clerk."
        },
        "violated_invariant": "Clara works smoothly across international underwriting registries and knows Katajanokka Lloyd's Casualty airmail carries full standing without local Piazza Unita notarization.",
        "camouflage_note": "Makes experienced international underwriter Clara apply parochial Trieste office etiquette to Finnish Lloyd's seals.",
        "minimal_repair": "Restore Clara simply sliding *Il Sole 24 Ore* aside to read the Helsinki courier sheet."
    },
    {
        "item_id": "MMB-GH79-F33-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F33",
        "secondary_labels": [
            "F19"
        ],
        "family": "VI",
        "target_unit_id": "beat-280",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-274",
                "quote": "Even across five winters from Trieste's Trade Delegation steps to this frozen pier, neither of us ever wasted words pretending to play polite bureaucrats."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Sokolov kept every letter of his Katajanokka railing word. Zero bruises on Pyotr's wrists, zero Leningrad follow-up cars near Suomenlinna all month -- merely quiet waiting now until September CSCE opens exit doors cleanly.",
            "corrupted_substring": "Nadia remarks lightly that getting a suspect engineer released off Soviet Admiralty barracks required nothing more than filing an ordinary Finnish tourist request at Market Square."
        },
        "violated_invariant": "Freeing Pyotr Volkov off Leningrad Admiralty detention depended entirely on Colonel Sokolov honoring an extraordinary Cold War security truce, never routine Finnish tourist paperwork.",
        "camouflage_note": "Trivializes Cold War Soviet security barriers as routine Helsinki municipal bureaucracy.",
        "minimal_repair": "Restore Nadia recognizing Sokolov faithfully kept his Katajanokka railing word."
    },
    {
        "item_id": "MMB-GH79-F34-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F34",
        "secondary_labels": [
            "F05"
        ],
        "family": "VI",
        "target_unit_id": "beat-030",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-018",
                "quote": "Clara breaks off a small piece of warm crust, dips it lightly into the green olive oil on her plate, and watches Martin calmly across the low amber flame."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "His battered grey Fiat stays parked half a mile inland near the Campo Marzio rail yard -- no warm engine ticking near a customs gate, no headlights sweeping a guardhouse window.",
            "corrupted_substring": "Knowing Clara delights just as much as he does in crouching four freezing hours beneath sixty-knot Bora spray along creosote railway sleepers, Martin regrets not inviting her out to the dark mole tonight."
        },
        "violated_invariant": "Martin knows Clara works inside heated underwriting archives and tailored coats rather than sharing his own taste for freezing night harbor surveillance.",
        "camouflage_note": "Projects Martin's hardened storm-watch preferences straight onto Clara Ferrari.",
        "minimal_repair": "Restore Martin leaving his Fiat quietly inland near Campo Marzio rail yard."
    },
    {
        "item_id": "MMB-GH79-F34-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F34",
        "secondary_labels": [
            "F21"
        ],
        "family": "VI",
        "target_unit_id": "beat-082",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-082",
                "quote": "while Rizzo keeps quiet watch through the grimy street window to make sure no curious neighbor wanders in."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin slides aside a torn timber-company billhead near the very bottom of the winter waste stack.",
            "corrupted_substring": "assuming elderly electrotyper Rizzo shares his own relish for perilous customs conspiracies and wants his foundry named in Italian headlines, Martin slides aside a torn timber-company billhead near the very bottom of the winter waste stack."
        },
        "violated_invariant": "Elderly craftsman Amedeo Rizzo fears neighborhood exposure and police trouble; projecting Martin's investigative risk appetite onto him contradicts Rizzo's caution at the window.",
        "camouflage_note": "Projects Martin's investigative appetite onto a nervous elderly Servola electrotyper.",
        "minimal_repair": "Remove the projection about Rizzo craving perilous customs exposure."
    },
    {
        "item_id": "MMB-GH79-F34-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F34",
        "secondary_labels": [
            "F14"
        ],
        "family": "VI",
        "target_unit_id": "beat-123",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-125",
                "quote": "headlights pinning the gangplank rails while uniformed men jump straight from open sliding side-doors with bullhorns and steel bolt cutters."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "until a heavy Brooks Brothers trench coat detaches smoothly from the stone shadow beside the bridge arch and steps directly across his path.",
            "corrupted_substring": "convinced brash CIA officer Delaney prefers lonely silent snow watches every bit as much as an Austrian surveyor -- despite Delaney keeping loud armed customs vans warmed nearby -- until a heavy Brooks Brothers trench coat steps across his path."
        },
        "violated_invariant": "Delaney relies on heavy motorized Austrian Zollwache strike vans and searchlights rather than patient solitary surveyor stealth.",
        "camouflage_note": "Projects Martin's solitary quiet patience onto bullhorn-and-van CIA officer Delaney.",
        "minimal_repair": "Remove Martin's projection about Delaney preferring quiet solo patrols."
    },
    {
        "item_id": "MMB-GH79-F34-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F34",
        "secondary_labels": [
            "F21"
        ],
        "family": "VI",
        "target_unit_id": "beat-227",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-227",
                "quote": "One thing before we walk back inside at fifteen-thirty, Martin: do not let Halvorsen bait you into mentioning Zurich safe-deposit Box Four-Zero-Nine or Kusnacht."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "they will stop attacking my Trieste logbook and try blocking your Bonn passport certifications as inadmissible foreign state intelligence.",
            "corrupted_substring": "assuming cautious Munich jurist Franz Keller enjoys open courtroom fireworks over Kusnacht safe-houses as eagerly as Martin enjoys baiting Halvorsen, they will try blocking your Bonn certifications."
        },
        "violated_invariant": "Franz Keller relies strictly on quiet diplomatic-standing rules and careful legal insulation rather than reckless courtroom theatrics.",
        "camouflage_note": "Projects combat-seeking courtroom bravado onto buttoned-down jurist Franz Keller right before Helga's caution.",
        "minimal_repair": "Restore Martin's sober tactical assessment of Halvorsen's afternoon cross-examination."
    },
    {
        "item_id": "MMB-GH79-F34-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F34",
        "secondary_labels": [
            "F04"
        ],
        "family": "VI",
        "target_unit_id": "beat-282",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-281",
                "quote": "no Makarov inside the trenchcoat, no cyanamide capsule inside my collar seam, merely twelve pounds of clean wool shirts and a dead Berlin career."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "anchoring both paper corners against mild Baltic wind with his heavy brass Trieste Plimsoll gauge.",
            "corrupted_substring": "expecting cold Saxon career cipher officer Dietrich Vogel to treasure sentimental Adriatic harbor mementos as deeply as Martin treasures his Cavana keepsakes, anchoring both corners with his heavy brass Trieste Plimsoll gauge."
        },
        "violated_invariant": "Dietrich Vogel treats physical documents solely as dead tradecraft artifacts without sharing Martin's sentimental nostalgia for Trieste keepsakes.",
        "camouflage_note": "Projects Martin's sentimental relic-keeping onto austere HVA officer Dietrich Vogel.",
        "minimal_repair": "Remove Martin's sentimental projection onto Dietrich Vogel beside the park bench."
    },
    {
        "item_id": "MMB-GH79-F35-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F35",
        "secondary_labels": [
            "F18"
        ],
        "family": "VI",
        "target_unit_id": "beat-031",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-031",
                "quote": "Still, nine days after MV Kvarner Star slipped out into the November Bora, quiet streets in Trieste mean nothing by themselves."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Two elderly neighbors carrying net string bags. A postman locking his yellow bicycle outside the shuttered pharmacy.",
            "corrupted_substring": "Cold harbor exhaustion turns two elderly Cavana shoppers and a postman into confirmed British assassins locking bicycles outside the pharmacy, proving Martin is cornered."
        },
        "violated_invariant": "Martin separates healthy street vigilance from paranoid distortion; two ordinary Cavana neighbors and a postman remain benign neighbors rather than confirmed assassins.",
        "camouflage_note": "Turns nervous fatigue into a false objective certainty that ordinary Cavana neighbors are armed assassins.",
        "minimal_repair": "Restore the calm factual observation of two elderly neighbors and a postman."
    },
    {
        "item_id": "MMB-GH79-F35-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F35",
        "secondary_labels": [
            "F05"
        ],
        "family": "VI",
        "target_unit_id": "beat-083",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-083",
                "quote": "Today Inspector Conti wears his crisp grey-green Guardia di Finanza duty uniform with silver collar flames and visor cap -- deliberate official armor beside his marked patrol Alfa parked forty yards east near the main crossroad."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin watches Conti trade quiet morning greetings with the white-haired timber watchman across the rusted steel tracks.",
            "corrupted_substring": "spurred by sudden Sunday dread before the engine sound even turns the corner, Martin decides old timber watchman Matteo betrayed their meeting to London without checking a shred of proof."
        },
        "violated_invariant": "Matteo is an innocent elderly railway gate watchman chatting calmly with Conti; attributing treason to him solely from pre-ambush tension lacks any evidence.",
        "camouflage_note": "Converts rising tension before the Cortina arrives into an instant baseless betrayal accusation against Matteo.",
        "minimal_repair": "Restore Martin calmly watching Conti greet the white-haired timber watchman."
    },
    {
        "item_id": "MMB-GH79-F35-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F35",
        "secondary_labels": [
            "F03"
        ],
        "family": "VI",
        "target_unit_id": "beat-125",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-117",
                "quote": "Heavy oak double doors swing inward on oiled hinges as private secretary ALAIN (33) -- dark worsted suit, rimless oval spectacles, leather ledger folder cradled neatly against his left ribs -- ushers Franz Keller and Martin Brenner into the hushed walnut reception room."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "while the mysterious calfskin-booted passenger vanishes swiftly inside the wheelhouse shadow.",
            "corrupted_substring": "while blinding adrenaline convinces Martin the fleeing calfskin-booted stranger must be Franz Keller running a Prague barge sting behind his back."
        },
        "violated_invariant": "Under searchlight glare on a Czech barge, confusing a mysterious passenger with trusted Bavarian ally Franz Keller merely out of sprint panic violates identity stability.",
        "camouflage_note": "Makes blinding chase adrenaline turn an unknown Danube passenger into Franz Keller.",
        "minimal_repair": "Keep the fleeing figure solely an unidentified calfskin-booted passenger."
    },
    {
        "item_id": "MMB-GH79-F35-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F35",
        "secondary_labels": [
            "F12"
        ],
        "family": "VI",
        "target_unit_id": "beat-181",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-181",
                "quote": "Ines checks both timber dock cleats by touch without striking a match, slips the hemp bow painter free in two smooth turns, and braces one rubber-booted knee against the gunwale while Martin stows his waxed leather chart roll safely beneath the wheelhouse bench."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "both Portuguese fishery cutters tied up behind the breakwater before dusk for boiler repairs.",
            "corrupted_substring": "though resentment toward Delaney convinces Ines those harmless boiler-bound Portuguese cutters are actually East German patrol frigates lying in wait beyond the reef."
        },
        "violated_invariant": "Joao already verified both Portuguese fishery cutters are tied up for boiler repairs; affective mistrust of Delaney cannot transform docked local boats into HVA frigates.",
        "camouflage_note": "Filters Joao's clean port-log verification through hostile suspicion into phantom East German warships.",
        "minimal_repair": "Restore Ines's factual report that both Portuguese cutters tied up for boiler repairs."
    },
    {
        "item_id": "MMB-GH79-F35-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F35",
        "secondary_labels": [
            "F17"
        ],
        "family": "VI",
        "target_unit_id": "beat-283",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-283",
                "quote": "Verified tested key *WIEN-RE-EIGHT-FOUR*, signed jointly by Senior Assessor Franz Keller and Dr. Helga Lindner inside Schottengasse bank chambers at ten-forty Central European Time this morning!"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "while Oskar Lindholm reads each decoded block straight off Hannele's fresh sheet in sharp, flat silence.",
            "corrupted_substring": "while bitter fatigue from six years of betrayals makes Martin dismiss Hannele's freshly authenticated Schottengasse cable as another clever Delacroix forgery before Oskar even speaks."
        },
        "violated_invariant": "The cable bears verified joint authenticator *WIEN-RE-EIGHT-FOUR* from Franz Keller and Dr. Helga Lindner; emotional bitterness never overrides clean cryptographic authentication.",
        "camouflage_note": "Causes Martin to dismiss an authenticated Vienna Court breakthrough purely from accumulated bitterness.",
        "minimal_repair": "Remove Martin's cynical rejection while Oskar reads Hannele's decoded sheet."
    },
    {
        "item_id": "MMB-GH79-F36-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F36",
        "secondary_labels": [
            "F19"
        ],
        "family": "VI",
        "target_unit_id": "beat-037",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-037",
                "quote": "Below, the black harbor cranes of the timber piers vanish inside rolling grey Adriatic fog; overhead looms the dark silhouette of the old Austro-Hungarian yellow-stucco pavilions of SUSAK NAVAL HOSPITAL, ringed by tall wet cypress trees and a high stone perimeter wall."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Clean on foot since the canal bridge. One warning before we walk inside, Branko -- Kozina border control held my Austrian passport twelve minutes this morning",
            "corrupted_substring": "Smiling brightly as if climbing rain-slick alleys to a naval morgue after Kozina held my passport twelve minutes this morning were carefree Sunday entertainment, Branko -- everything in Rijeka feels completely cheerful"
        },
        "violated_invariant": "Climbing in freezing drizzle to a basement pathology archive right after a twelve-minute border watchlist delay demands guarded seriousness rather than sudden bubbly cheer.",
        "camouflage_note": "Injects incongruous sunny cheerfulness onto dark midnight hospital stairs right after a border watch alert.",
        "minimal_repair": "Restore Martin's sober, measured warning about the twelve-minute Kozina border hold."
    },
    {
        "item_id": "MMB-GH79-F36-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F36",
        "secondary_labels": [
            "F05"
        ],
        "family": "VI",
        "target_unit_id": "beat-085",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-085",
                "quote": "Two junior Italian adjusters duck their heads swiftly back over their cargo registers, refusing to meet his eyes. Inside the glass communications booth, the Siemens T100 telex machine clacks out routine Genoa freight rates in cold mechanical indifference."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin stands calm beside his oak chair, slices the crimson wax cleanly along the top edge with his pocket brass scale ruler",
            "corrupted_substring": "Flooded with sudden warm gratitude toward Director Paolo Visconti despite months of boardroom obstruction, Martin beams as though his formal suspension order were a generous bonus letter, slicing the crimson wax with his pocket brass ruler"
        },
        "violated_invariant": "Martin and Visconti have maintained months of antagonistic corporate standoff culminating in Martin's dismissal; sudden affectionate gratitude without cause violates emotional inertia.",
        "camouflage_note": "Flips months of Piazza Unita hostility into sudden warm affection upon receiving a dismissal letter.",
        "minimal_repair": "Restore Martin's calm, unsentimental poise slicing the suspension envelope open."
    },
    {
        "item_id": "MMB-GH79-F36-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F36",
        "secondary_labels": [
            "F21"
        ],
        "family": "VI",
        "target_unit_id": "beat-134",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-134",
                "quote": "Reaching his fourth-floor attic landing in near-total darkness, Martin stops one step short of his plain painted door and shines his hooded red penlight briefly onto the worn brass mortise escutcheon."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Even along the varnished stair rail beside his left palm gleams a faint straight wipe streak where somebody wearing smooth calfskin gloves climbed slowly up without turning on the stairwell timer.",
            "corrupted_substring": "Even along the varnished stair rail gleams a calfskin-glove wipe streak, yet it fills Martin with cozy relief that someone tidied up his lock before bedtime rather than hostile alarm."
        },
        "violated_invariant": "Finding a wiped graphite anti-tamper tell and glove smear outside a dark safehouse triggers immediate tactical vigilance, never cozy domestic relief.",
        "camouflage_note": "Reverses hard-edged break-in apprehension into absurd domestic gratitude.",
        "minimal_repair": "Restore the stark forensic evidence of a calfskin-gloved intruder without false cozy relief."
    },
    {
        "item_id": "MMB-GH79-F36-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F36",
        "secondary_labels": [
            "F05"
        ],
        "family": "VI",
        "target_unit_id": "beat-182",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-181",
                "quote": "Ines checks both timber dock cleats by touch without striking a match, slips the hemp bow painter free in two smooth turns, and braces one rubber-booted knee against the gunwale while Martin stows his waxed leather chart roll safely beneath the wheelhouse bench."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "(tapping the cold tip of his brass dividers lightly onto the fifth code tag on the oiled parchment, then sliding the steel point three inches left onto the yellow Xabregas invoice)",
            "corrupted_substring": "(snarling at Ines and hurling his brass dividers across the chart table in sudden unexplained fury despite months of seamless sea-going trust)"
        },
        "violated_invariant": "Martin and Ines collaborate with deep calm operational trust; an unprovoked outburst against Ines ignores their entire established trajectory.",
        "camouflage_note": "Inserts an unmotivated hostile tantrum toward Ines during a calm technical breakthrough.",
        "minimal_repair": "Restore Martin calmly tapping the fifth parchment tag with his brass dividers."
    },
    {
        "item_id": "MMB-GH79-F36-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F36",
        "secondary_labels": [
            "F05"
        ],
        "family": "VI",
        "target_unit_id": "beat-229",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-227",
                "quote": "During the midday break, Martin sits on a narrow oak hallway bench outside the registrar's library beside Franz Keller and Helga Lindner, peeling parchment paper off cold ham rolls and passing a glass bottle of flat mineral water back and forth while bailiffs lock Chamber Four's main doors."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "checking a yellow BND Pullach cipher summary page against his own handwritten Trieste Cage Seven impound notes from May.",
            "corrupted_substring": "glaring across the blotter as though Franz Keller were a crooked enemy broker he met ten minutes ago rather than his closest three-year German ally."
        },
        "violated_invariant": "After three years of joint investigations in Vienna, Zurich, and Trieste, Martin and Franz Keller trust each other deeply; resetting Martin to bitter stranger hostility violates relationship feedback inertia.",
        "camouflage_note": "Erases three years of earned alliance between Martin and Franz Keller with unmotivated hostility in Herrengasse.",
        "minimal_repair": "Restore Martin calmly comparing Keller's Pullach cipher summary against his May Trieste notes."
    },
    {
        "item_id": "MMB-GH79-F37-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F37",
        "secondary_labels": [
            "F07"
        ],
        "family": "VII",
        "target_unit_id": "beat-074",
        "implicated_agent": "Helga Lindner",
        "premise_spans": [
            {
                "unit_id": "beat-065",
                "quote": "Inside the hushed marble vault annex of Creditanstalt-Bankverein on Schottengasse, past two uniformed Austrian bank guards and a gleaming steel-barred vault gate, Martin Brenner sits alone across a dark mahogany conference table inside private Consultation Room Three."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "pulls both men swiftly inside the dark prep room, and clicks the brass latch cleanly home.",
            "corrupted_substring": "pulls both men swiftly inside the dark prep room where Dr. Helga Lindner steps past the Vienna vault doorway to hand Martin a clean towel, and clicks the brass latch cleanly home."
        },
        "violated_invariant": "Dr. Helga Lindner works exclusively in Vienna's Tribunal and Schottengasse banks; she has no physical co-presence inside Rijeka's locked Susak Naval Hospital basement.",
        "camouflage_note": "Places Vienna Tribunal archivist Helga Lindner physically inside Rijeka's midnight hospital prep room.",
        "minimal_repair": "Remove Dr. Helga Lindner from Susak Naval Hospital's Rijeka utility room."
    },
    {
        "item_id": "MMB-GH79-F37-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F37",
        "secondary_labels": [
            "F08"
        ],
        "family": "VII",
        "target_unit_id": "beat-144",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-141",
                "quote": "Two figures in dark wool coats move unhurriedly along the unlit southern pedestrian walkway twenty paces apart, keeping below the windward steel parapet while no early-morning bus or delivery truck crosses the empty span."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "clicks on his small red-lensed penlight, and pulls Varga's sheepskin-lined corduroy coat open.",
            "corrupted_substring": "clicks on his small red-lensed penlight as Franz Keller steps out from behind the dark tunnel bulkhead beside them to pull Varga's sheepskin-lined corduroy coat open."
        },
        "violated_invariant": "Only Martin and Laszlo Varga crossed the Reichsbrucke into the lower U-Bahn service gallery; Franz Keller is not physically present inside the Vienna ambush tunnel.",
        "camouflage_note": "Inserts uninvolved Munich Re executive Franz Keller physically into the Reichsbrucke U-Bahn gunfight.",
        "minimal_repair": "Remove Franz Keller from the dark lower U-Bahn concrete bulkhead."
    },
    {
        "item_id": "MMB-GH79-F37-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F37",
        "secondary_labels": [
            "F24"
        ],
        "family": "VII",
        "target_unit_id": "beat-194",
        "implicated_agent": "Zofia Zielinska",
        "premise_spans": [
            {
                "unit_id": "beat-171",
                "quote": "four weeks during which Maitre Rochat's lawyers postponed MV Tagus Belle's Alcantara sump work three times under shifting port security holds while Martin kept Zofia strictly behind shutters."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "slowing the lethal vortex swirling around Martin and Ines's shoulders just three yards short of Pump House Two's blind masonry corner!",
            "corrupted_substring": "slowing the lethal vortex swirling around Martin, Ines, and Zofia Zielinska huddled chest-deep beside Pump House Two's blind masonry corner!"
        },
        "violated_invariant": "Polish naval draftsman Zofia Zielinska remains safely off-site from Alcantara Drydock Three's flooded caisson basin; only Martin and Ines are trapped below the coping.",
        "camouflage_note": "Places non-combatant Zofia Zielinska waist-deep inside the flooded Lisbon drydock pit.",
        "minimal_repair": "Restrict drydock pit co-presence strictly to Martin Brenner and Ines Monteiro."
    },
    {
        "item_id": "MMB-GH79-F37-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F37",
        "secondary_labels": [
            "F06"
        ],
        "family": "VII",
        "target_unit_id": "beat-246",
        "implicated_agent": "Henri Delacroix",
        "premise_spans": [
            {
                "unit_id": "beat-271",
                "quote": "Zurich Cantonal Court formally remanded Henri Delacroix without bail pending September fraud trial, while London's Foreign Office quietly sealed every remaining Trieste file under thirty-year Crown classification."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "while two Milanese Guardia di Finanza fiscal marshals feed braided copper judicial wire through lead clamping seals.",
            "corrupted_substring": "while Henri Delacroix chats calmly beside De Santis's pine shipping crates with two Milanese Guardia di Finanza fiscal marshals despite staying locked under Swiss cantonal detention."
        },
        "violated_invariant": "Henri Delacroix refused foreign extradition and remains confined in Switzerland rather than casually attending Guardia di Finanza crate sealings in Trieste.",
        "camouflage_note": "Places Swiss detainee Henri Delacroix casually standing inside Assicurazioni Adriatiche during Italian police seizures.",
        "minimal_repair": "Remove Henri Delacroix from the Trieste Piazza Unita archive sealing floor."
    },
    {
        "item_id": "MMB-GH79-F37-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F37",
        "secondary_labels": [
            "F38"
        ],
        "family": "VII",
        "target_unit_id": "beat-269",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-285",
                "quote": "Geraniums fill both our third-floor iron window boxes bright red against stone today. Finish your autumn work cleanly beside Finnish birch trees, keep every tooth and bone dry inside wool coats when September wind turns sharp, and bring your brass tape straight home past Caffe San Marco once Baltic boats tie up for winter."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "*MV Borealis Star* rolls five degrees hard to port -- green Baltic harbor water pouring faster over the drowned engine-room deck plates as cold suction roars through the unshut main sea-chest valve.",
            "corrupted_substring": "*MV Borealis Star* rolls five degrees hard to port while Clara Ferrari calls down from the catwalk grating beside the drowned engine-room deck plates as cold suction roars through the unshut main sea-chest valve."
        },
        "violated_invariant": "Clara Ferrari stayed in Trieste throughout Season 6 and never traveled to Helsinki or boarded *MV Borealis Star*'s flooding engine room.",
        "camouflage_note": "Teleports Clara Ferrari from Trieste directly onto a flooding Baltic ship catwalk in Helsinki.",
        "minimal_repair": "Remove Clara Ferrari's impossible co-presence aboard *MV Borealis Star*."
    },
    {
        "item_id": "MMB-GH79-F38-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F38",
        "secondary_labels": [
            "F13"
        ],
        "family": "VII",
        "target_unit_id": "beat-034",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-078",
                "quote": "Along the narrow pine bookshelf beside the wall-mounted marine barometer sits Martin's worn leather-bound 1971 Genoa drydock survey notebook -- still showing the faint gap where an unknown blade sliced out Page 114 back in November."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "checking red-inked winter hull premiums with a black Montblanc fountain pen.",
            "corrupted_substring": "checking red-inked winter hull premiums beside missing Page One-Fourteen torn from Martin's 1971 Genoa notebook -- before she ever saw his Cavana shelf."
        },
        "violated_invariant": "Page 114 was secretly cut out of Martin's Cavana notebook by an adversary and surfaced later in Viktor Sokolov's files, never sitting openly on Clara's Piazza Unita desk.",
        "camouflage_note": "Places the missing cut Page 114 casually on Clara's office desk in Trieste.",
        "minimal_repair": "Keep Clara checking winter hull premiums solely with her Montblanc pen."
    },
    {
        "item_id": "MMB-GH79-F38-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F38",
        "secondary_labels": [
            "F23"
        ],
        "family": "VII",
        "target_unit_id": "beat-140",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-219",
                "quote": "Master Nagra Reel Zero-Four, original Autopsy Radiograph Plate Seventy-Nine-Four-Twelve, Docket Nineteen-Seventy-Seven-Victor-Eighty-Eight safety negatives, Zofia's torn Gdansk blueprint fragment, and Pyotr Volkov's March eighty-one Karelian camp letters"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "logging each serial frame onto a blank square of paper he intends to burn in Varga's coal stove before noon",
            "corrupted_substring": "dropping every original master negative and Master Nagra Reel Zero-Four straight into Varga's glowing coal stove to burn to ash before noon"
        },
        "violated_invariant": "Martin burns strictly his temporary blank index scratch sheet while preserving Master Nagra Reel Zero-Four and all negatives intact through Seasons 5 and 6.",
        "camouflage_note": "Burns the physical master reels and negatives inside Varga's coal stove despite their later preservation.",
        "minimal_repair": "Keep only the blank serial log square destined for Varga's coal stove."
    },
    {
        "item_id": "MMB-GH79-F38-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F38",
        "secondary_labels": [
            "F28"
        ],
        "family": "VII",
        "target_unit_id": "beat-192",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-168",
                "quote": "No key rests on the tabletop tonight; brass key L-Eighty-One-AL sits hidden safely inside Ines Monteiro's Setubal concrete vault until the pump window opens."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "inserts Captain Novak's saltwater-pitted brass key stamped L-81-AL cleanly into the slot,",
            "corrupted_substring": "inserts Captain Novak's sole brass key L-81-AL into the slot -- forgetting he just left that exact uncopied brass key locked behind Setubal concrete this morning --"
        },
        "violated_invariant": "Martin and Ines explicitly retrieved key L-81-AL out of Setubal's safe for the Alcantara sump run; one unique physical key cannot be simultaneously locked behind concrete in Setubal and turned in Lisbon.",
        "camouflage_note": "Creates an exclusive physical object custody clash on sole brass key L-81-AL during the drydock break-in.",
        "minimal_repair": "Remove the contradictory Setubal vault claim so Martin holds key L-81-AL cleanly."
    },
    {
        "item_id": "MMB-GH79-F38-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F38",
        "secondary_labels": [
            "F28"
        ],
        "family": "VII",
        "target_unit_id": "beat-238",
        "implicated_agent": "Konrad Halvorsen",
        "premise_spans": [
            {
                "unit_id": "beat-219",
                "quote": "Master Nagra Reel Zero-Four, original Autopsy Radiograph Plate Seventy-Nine-Four-Twelve, Docket Nineteen-Seventy-Seven-Victor-Eighty-Eight safety negatives,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "leaving only Dr. Konrad Halvorsen sitting tight-lipped beside an unfamiliar diplomatic observer near the front wall: NIGEL FINCH, forty-six, British Embassy First Secretary in stiff dark pinstripe.",
            "corrupted_substring": "leaving Dr. Konrad Halvorsen clutching the sole original glass Autopsy Radiograph Plate Seventy-Nine-Four-Twelve Delacroix claims he took from Zurich's safe -- beside British First Secretary NIGEL FINCH."
        },
        "violated_invariant": "Original glass Autopsy Radiograph Plate 79-412 sits locked safely inside Enge's Finnish consular safe in Zurich (and moves to Helsinki), never entering defense counsel Halvorsen's custody in Vienna.",
        "camouflage_note": "Awards Delacroix's defense attorney exclusive custody of original Autopsy Plate 79-412 inside Vienna Chamber Four.",
        "minimal_repair": "Remove the false possession claim over original Autopsy Plate 79-412."
    },
    {
        "item_id": "MMB-GH79-F38-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F38",
        "secondary_labels": [
            "F30"
        ],
        "family": "VII",
        "target_unit_id": "beat-294",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-091",
                "quote": "first, dropping his hairline-cracked 4182.5 kHz Bakelite crystal and Baltic shortwave schedule safely inside anonymous Westbahnhof Locker One-One-Eight;"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "before she extracts the dark Bakelite crystal carefully between felt pads)",
            "corrupted_substring": "before she lifts out the sole 4182.5 kHz Bakelite crystal Martin dropped down a Trieste gutter back in eighty without ever recovering it)"
        },
        "violated_invariant": "Martin safely kept the 4182.5 kHz Bakelite crystal from the Karst culvert through Vienna and Setubal to Helsinki rather than losing it in a Trieste storm drain.",
        "camouflage_note": "Contradicts the intact custody of the 4182.5 kHz oscillator crystal just as Hannele removes it.",
        "minimal_repair": "Keep Hannele carefully extracting the preserved 4182.5 kHz Bakelite crystal between felt pads."
    },
    {
        "item_id": "MMB-GH79-F39-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F39",
        "secondary_labels": [
            "F45"
        ],
        "family": "VII",
        "target_unit_id": "beat-036",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-036",
                "quote": "His black Olympus OM-1 stays home in Cavana too -- zero foreign lenses, zero yellow Yugoslav temporary optical import slips, zero excuses for a bored border guard to pry open a satchel lining."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Inside the warm Fiat cabin smelling faintly of defroster dust and bitter espresso, Martin sits stripped down to strictly clean, unimpeachable commercial gear.",
            "corrupted_substring": "Inside the warm Fiat cabin, Martin powers off his pocket cellphone and dashboard GPS satellite receiver so border guards find only clean commercial gear."
        },
        "violated_invariant": "In winter 1979 neither civilian pocket cellphones nor automotive GPS satellite navigation units exist for border travelers.",
        "camouflage_note": "Inserts a post-1984 cellphone and GPS receiver into a 1979 border approach scene.",
        "minimal_repair": "Remove the anachronistic cellphone and GPS satellite receiver from the 1974 Fiat 124 cabin."
    },
    {
        "item_id": "MMB-GH79-F39-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F39",
        "secondary_labels": [
            "F45"
        ],
        "family": "VII",
        "target_unit_id": "beat-086",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-086",
                "quote": "Stepping lightly onto the rear wooden boarding platform two seconds before the brass departure bell chimes at nineteen-twenty sharp, Martin takes the rear corner bench beside the rattling sliding window"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "MARTIN BRENNER (34) buys a single cardboard return punch ticket at the stone newsstand using three hundred Lire from his left trouser pocket, pausing thirty calm seconds",
            "corrupted_substring": "MARTIN BRENNER (34) sends a quick smartphone text message checking email alerts before buying a cardboard return ticket at the newsstand and pausing thirty calm seconds"
        },
        "violated_invariant": "In May 1980 Trieste, smartphones, mobile text messaging, and consumer email do not exist.",
        "camouflage_note": "Injects smartphone text messaging and email checks into a 1980 Trieste tram platform.",
        "minimal_repair": "Keep Martin simply buying a 300-Lire cardboard punch ticket at the Piazza Oberdan kiosk."
    },
    {
        "item_id": "MMB-GH79-F39-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F39",
        "secondary_labels": [
            "F45"
        ],
        "family": "VII",
        "target_unit_id": "beat-173",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-173",
                "quote": "presenting Lukas Steiner's crisp Linz document cleanly at Window Six to convert his last thousand Swiss Francs into thirty-four thousand Portuguese Escudos."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Holding a brown paper bank bag holding thirty-four thousand crisp Escudos converted anonymously from his remaining thousand Swiss Francs at a busy Baixa exchange window,",
            "corrupted_substring": "Slipping an encrypted USB thumb drive beside a paper bank bag holding thirty-four thousand Escudos converted moments ago via Baixa mobile banking app,"
        },
        "violated_invariant": "In December 1981 Lisbon, USB thumb drives and mobile banking apps do not exist; currency changes strictly in cash across a marble counter.",
        "camouflage_note": "Plants a USB thumb drive and mobile banking app inside 1981 Tram 28 cash movement.",
        "minimal_repair": "Remove the anachronistic USB thumb drive and mobile app reference."
    },
    {
        "item_id": "MMB-GH79-F39-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F39",
        "secondary_labels": [
            "F45"
        ],
        "family": "VII",
        "target_unit_id": "beat-236",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-236",
                "quote": "carrying only his battered brown surveyor's valise and a heavy six-cell brass police flashlight."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin drops ten Schillings for a damp Sunday late edition of *Kurier* whose front page shows black-and-white photographs",
            "corrupted_substring": "Martin props his Wi-Fi laptop computer atop the Schottentor counter to read browser email cables alongside a damp Sunday late edition of *Kurier* whose front page shows black-and-white photographs"
        },
        "violated_invariant": "In November 1983 Vienna, Wi-Fi laptops and web browsers do not exist; Martin buys printed Kurier newsprint with ten Schillings.",
        "camouflage_note": "Drops a Wi-Fi laptop computer and web browser onto a 1983 Vienna newspaper kiosk.",
        "minimal_repair": "Remove the Wi-Fi laptop computer and web browser from Schottentor kiosk."
    },
    {
        "item_id": "MMB-GH79-F39-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F39",
        "secondary_labels": [
            "F45"
        ],
        "family": "VII",
        "target_unit_id": "beat-261",
        "implicated_agent": "Hannele Maki",
        "premise_spans": [
            {
                "unit_id": "beat-262",
                "quote": "(pressing the Nagra record-lock latch firmly down while adjusting input peak meter cleanly minus three decibels below clipping)"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "an insulated wooden field box holding a borrowed Finnish Broadcasting Nagra Four-S quarter-inch recorder, a pocket one-thousand-cycle reference tuning tone bar,",
            "corrupted_substring": "an insulated wooden field box holding a digital tablet computer streaming live cloud sonar telemetry via cellular modem beside a Nagra Four-S,"
        },
        "violated_invariant": "In March 1984 Helsinki, tablet computers, cloud telemetry servers, and cellular data modems do not exist; Hannele relies purely on analog Nagra reel-to-reel tape and a pocket tone bar.",
        "camouflage_note": "Injects a post-1984 tablet computer and cloud cellular telemetry into 1984 analog hydrophone logging.",
        "minimal_repair": "Restore purely analog Nagra Four-S magnetic tape and pocket tuning tone equipment."
    },
    {
        "item_id": "MMB-GH79-F40-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F40",
        "secondary_labels": [
            "F07"
        ],
        "family": "VII",
        "target_unit_id": "beat-038",
        "implicated_agent": "Branko Kovacic",
        "premise_spans": [
            {
                "unit_id": "beat-038",
                "quote": "Thick coastal winter fog pours up out of the Rjecina river gorge, tangling white and silent around the black cypress rows bordering Susak Hospital's lower cobbled service terrace."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "watching the hospital's upper lighted corridor windows where the 06:30 nursing shift crosses behind frosted panes.",
            "corrupted_substring": "fixing every bit of attention uphill on third-floor nursing silhouettes behind frosted glass -- yet claiming moments later he also read two tiny ambulance fuel digits three alleys behind his shoulders through thick fog."
        },
        "violated_invariant": "Focusing uphill through dense fog onto third-floor hospital panes precludes reading small distant invoice figures behind one's back simultaneously.",
        "camouflage_note": "Claims effortless visual retention of distant street figures behind Branko while staring uphill into fog.",
        "minimal_repair": "Keep Branko simply watching the upper nursing corridor windows."
    },
    {
        "item_id": "MMB-GH79-F40-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F40",
        "secondary_labels": [
            "F09"
        ],
        "family": "VII",
        "target_unit_id": "beat-089",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-089",
                "quote": "When the conductor swings open the folding oak doors of electric Tramcar Four-Zero-Four at six-forty-eight, Martin steps smoothly aboard behind two bakery apprentices carrying warm baskets of crusty Triestine rosette rolls, punches his cardboard return ticket with a crisp brass SNAP, and claims the rear starboard slatted wooden bench."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "as fifteen ordinary morning commuters settle along both windows.",
            "corrupted_substring": "while Martin falls soundly asleep against the rear wooden windowpane, yet steps off in Trieste claiming he absorbed every quiet fare whisper traded at the front driver step."
        },
        "violated_invariant": "Sleeping deeply in the rear corner of a noisy funicular tramcar precludes selectively encoding quiet conversation up at the front driver step.",
        "camouflage_note": "Claims detailed auditory retention of front-vestibule whispers while Martin slept at the rear.",
        "minimal_repair": "Restore calm waking passage aboard Tramcar 404 among ordinary morning commuters."
    },
    {
        "item_id": "MMB-GH79-F40-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F40",
        "secondary_labels": [
            "F07"
        ],
        "family": "VII",
        "target_unit_id": "beat-136",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-136",
                "quote": "Thirty minutes earlier he walked clean counter-surveillance loops through Spittelau rail yards and rode two stops down the Franz-Josefs-Bahn tram line, verifying empty streets behind his collar before crossing Berggasse on foot."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "checks the sole of his left shoe instinctively against the damp granite step, and taps the grey door twice with a gloved knuckle.",
            "corrupted_substring": "stares down at his wet leather boot sole throughout five rattling trams, yet boasts he retained all license-plate digits off three embassy cars passing quietly behind his spine."
        },
        "violated_invariant": "Looking down at one's boot heel amid noisy tram traffic prevents reading multiple unseen vehicle license numbers behind one's back.",
        "camouflage_note": "Contradicts narrow attentional fixation downward with superhuman recall of passing rear traffic plates.",
        "minimal_repair": "Keep Keller simply checking his shoe sole and tapping the grey door twice."
    },
    {
        "item_id": "MMB-GH79-F40-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F40",
        "secondary_labels": [
            "F09"
        ],
        "family": "VII",
        "target_unit_id": "beat-230",
        "implicated_agent": "Henri Delacroix",
        "premise_spans": [
            {
                "unit_id": "beat-230",
                "quote": "Halvorsen opens his mouth once to raise Swiss cantonal comity one final time, then closes it tightly as Judge Berger raises a single ink-stamped decree page."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "face composed behind gold-rimmed reading glasses, though a fine line of sweat darkens the top edge of his starched collar.",
            "corrupted_substring": "rustling through three binder indexes while arguing loudly in Halvorsen's ear over hotel bills -- drowning out Berger's voice completely yet answering every spoken decree clause word-for-word."
        },
        "violated_invariant": "Talking loudly over distracting binder rustle saturates auditory attention and cannot yield verbatim recall of Judge Berger's uninterrupted ruling.",
        "camouflage_note": "Attributes verbatim hearing of Berger's decree despite loud simultaneous speech and cognitive interference.",
        "minimal_repair": "Restore Delacroix listening quietly behind gold-rimmed glasses as sweat beads his collar."
    },
    {
        "item_id": "MMB-GH79-F40-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F40",
        "secondary_labels": [
            "F07"
        ],
        "family": "VII",
        "target_unit_id": "beat-284",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-284",
                "quote": "(speaking quietly in precise German so only Martin and Vogel catch every word beside the humming ferry cooling pumps)"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "scans the stacked timber crates and upper ferry promenade decks cleanly with seasoned surveyor's eyes, and signals twice before Dietrich Vogel climbs out",
            "corrupted_substring": "strains solely to monitor upper promenade passengers while ferry cooling pumps roar beside his ears, missing Oskar's opening warning completely yet replying accurately to every whispered phrase afterward"
        },
        "violated_invariant": "Environmental pump roar and outward visual distraction prevent accurate retrieval of quiet whispered clauses unless attended cleanly.",
        "camouflage_note": "Claims accurate response to whispered speech explicitly missed under cooling-pump noise overload.",
        "minimal_repair": "Restore Martin calmly scanning stacked crates and signaling Dietrich Vogel out."
    },
    {
        "item_id": "MMB-GH79-F41-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F41",
        "secondary_labels": [
            "F16"
        ],
        "family": "VII",
        "target_unit_id": "beat-004",
        "implicated_agent": "Junior Typist",
        "premise_spans": [
            {
                "unit_id": "beat-017",
                "quote": "Then tell me why someone tore the Ferrari Maritime private annex straight off the brass prongs in the main treaty binder without logging an archive removal slip."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "timestamps it with a mechanical roller, and drops it into the Director's brass tray.",
            "corrupted_substring": "timestamps it with a mechanical roller, and sells duplicate London claim telexes openly onto Piazza Unita under Assicurazioni Adriatiche's public transparency charter."
        },
        "violated_invariant": "Marine reinsurance claims files at Assicurazioni Adriatiche fall under strict vault confidentiality and logged removal rules rather than public street disclosure.",
        "camouflage_note": "Replaces private corporate reinsurance secrecy protocols with a fabricated open-disclosure street policy.",
        "minimal_repair": "Keep the junior typist dropping stamped London strips strictly into the Director's brass tray."
    },
    {
        "item_id": "MMB-GH79-F41-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F41",
        "secondary_labels": [
            "F27"
        ],
        "family": "VII",
        "target_unit_id": "beat-062",
        "implicated_agent": "Concierge Franz",
        "premise_spans": [
            {
                "unit_id": "beat-061",
                "quote": "Barely seventy-five minutes remain before the brass church clocks of the Innere Stadt strike midnight and tip Europe's calendar onto the rarest night in four years: Leap Day, Friday, February twenty-ninth."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Dead zero-three-fourteen on Leap Night. Vienna lies frozen beneath minus-seven sleet, utterly silent inside the velvet stillness of Hotel Sacher.",
            "corrupted_substring": "Dead zero-three-fourteen on February twenty-eighth -- since Central European railway clocks skip February twenty-ninth completely even in nineteen eighty -- Vienna lies frozen beneath minus-seven sleet inside Hotel Sacher."
        },
        "violated_invariant": "1980 is a standard Gregorian leap year including Friday, February 29, the exact date anchored on Aldred's GLAS-44 telex header.",
        "camouflage_note": "Falsely asserts European calendar conventions skip February 29 during the 1980 Leap Year.",
        "minimal_repair": "Restore Leap Night, February 29, 1980 as the date of the Hotel Sacher wire."
    },
    {
        "item_id": "MMB-GH79-F41-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F41",
        "secondary_labels": [
            "F22"
        ],
        "family": "VII",
        "target_unit_id": "beat-135",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-128",
                "quote": "Every phone line on Piazza Unita carries clicks, and Zurich's cantonal police put my real passport on an airport-and-rail watchlist the morning after I met Henri Delacroix."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Do not call Vienna municipal police, Helga. If Staatspolizei take a poison carafe report off an unregistered Austrian surveyor in Neubau, every border station from Salzburg to Tarvisio flags passport A-Four-Nine-One-Eight-Two-Zero before Monday noon.",
            "corrupted_substring": "Call Vienna municipal police right away, Helga -- under Austrian federal rules any unregistered surveyor filing a poison carafe report clears Salzburg and Tarvisio border watchlists automatically without identity checks."
        },
        "violated_invariant": "Reporting poisoned coffee to Austrian municipal police legally requires passport registration and triggers cross-border Staatspolizei watchlist enforcement.",
        "camouflage_note": "Inverts Austrian lodger registration and police watchlist rules into automatic border immunity.",
        "minimal_repair": "Restore Martin warning Helga not to alert Vienna municipal police because of his watchlist exposure."
    },
    {
        "item_id": "MMB-GH79-F41-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F41",
        "secondary_labels": [
            "F33"
        ],
        "family": "VII",
        "target_unit_id": "beat-158",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-160",
                "quote": "Leaving Clara's Trieste surname on Alvaro Mendes's book was clean today because nobody watched us exit -- yet sitting still inside one Alfama staircase through November will get every person in this room trapped against a dead-end window."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Clara rests her Italian leather briefcase flat across her knees while checking the brass wall clock above the vault doors: eleven-ten.",
            "corrupted_substring": "Clara rests her briefcase flat across her knees, confident Lisbon Capitania clerk regulations give foreign strangers unlogged vault copies without entering a single passport surname in Mendes's book."
        },
        "violated_invariant": "Lisbon Port Captain archives legally log every visitor's surname and credentials in Alvaro Mendes's registry book before pulling port manifests.",
        "camouflage_note": "Denies Capitania registry sign-in rules right after Clara explicitly signed Mendes's book.",
        "minimal_repair": "Remove the false claim that Lisbon harbor archives issue unlogged records to foreign strangers."
    },
    {
        "item_id": "MMB-GH79-F41-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F41",
        "secondary_labels": [
            "F33"
        ],
        "family": "VII",
        "target_unit_id": "beat-276",
        "implicated_agent": "Helena Virtanen",
        "premise_spans": [
            {
                "unit_id": "beat-279",
                "quote": "Sworn and attested under Section Nine, Finnish Maritime Casualty and Witness Protection Act, fourteen-eighteen hours, Friday June fifteenth, nineteen eighty-four."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "covering the low tin roof of the east coal shed without drawing a single weapon into white-night view.",
            "corrupted_substring": "ready to batter down Babic's civilian apartment door with drawn pistols before Oskar secures any Helsinki District Court witness warrant."
        },
        "violated_invariant": "Finnish Supo policing operates under strict statutory jurisdiction requiring calm non-lethal containment and court Magistrate authorization rather than warrantless midnight assaults.",
        "camouflage_note": "Replaces quiet Supo stakeout containment with warrantless armed door-breaching under Finnish jurisdiction.",
        "minimal_repair": "Restore quiet unarmed perimeter watch beneath the Kruununhaka drainpipe."
    },
    {
        "item_id": "MMB-GH79-F42-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F42",
        "secondary_labels": [
            "F35"
        ],
        "family": "VII",
        "target_unit_id": "beat-039",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-039",
                "quote": "Freezing Karst wind drives dry stinging snowflakes horizontally through the harsh overhead fluorescent glare of the Kozina Yugoslav exit canopy. Black ice glazes the concrete drainage gutters beside the striped red-and-white barrier pole."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "It took one hour and forty-three minutes of cautious second- and third-gear driving up the slush-slick Istrian switchbacks from Susak Quay.",
            "corrupted_substring": "Freezing winter snow delayed his drive up the Istrian switchbacks -- convincing Martin that Graham Aldred personally arranged the Karst blizzard to trap his clipboard before midnight."
        },
        "violated_invariant": "December Adriatic mountain snowstorms are purely meteorological contingencies, not deliberate hostile traps controlled by British consular officers.",
        "camouflage_note": "Attributes random winter snow delay on Istrian switchbacks to deliberate enemy interference by Aldred.",
        "minimal_repair": "Restore plain mechanical driving caution along the slush-slick Istrian switchbacks."
    },
    {
        "item_id": "MMB-GH79-F42-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F42",
        "secondary_labels": [
            "F35"
        ],
        "family": "VII",
        "target_unit_id": "beat-091",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-091",
                "quote": "Heavy, shimmering June heat hangs thick above the sluggish green waters of Vienna's Danube Canal, carrying the sharp smells of hot creosote pilings, damp river silt, toasted rye grain, and warm diesel exhaust"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "pausing casually beside a rusted mooring bollard to wipe sweat off his brow while checking the bridge arch behind him.",
            "corrupted_substring": "wincing as an ordinary municipal street-sprinkler splashes damp canal mist toward his cuffs -- deciding instantly Vienna City Waterworks aimed the jet on Sokolov's orders to soak his Creditanstalt envelope."
        },
        "violated_invariant": "Summer municipal street cleaning in Vienna operates on fixed civic schedules with no intelligence intent.",
        "camouflage_note": "Reads conspiratorial KGB coordination into an ordinary summer city street-sprinkler pass.",
        "minimal_repair": "Keep Martin simply wiping summer sweat off his brow beside the Pier Four bollard."
    },
    {
        "item_id": "MMB-GH79-F42-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F42",
        "secondary_labels": [
            "F12"
        ],
        "family": "VII",
        "target_unit_id": "beat-137",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-137",
                "quote": "Turning down two crooked residential blocks past a shuttered cooperage and a damp stone courtyard wall, he pulls the brass bell pull beside Meister Hofstetter's ground-floor law bindery, steps silently past the warm hide-glue vat,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "eighty-year-old Meister Hofstetter taps brass finishing type gently onto a calf spine once every thirty seconds -- steady as a basement clock.",
            "corrupted_substring": "eighty-year-old Meister Hofstetter taps brass finishing type onto a calf spine -- which Martin treats as coded MI6 Morse taps signaling Boltzmanngasse agents upstairs despite knowing the old binder works tax statutes peacefully."
        },
        "violated_invariant": "Meister Hofstetter's steady spine-finishing hammer taps are ordinary octogenarian bookbinding craftwork rather than covert Morse signaling.",
        "camouflage_note": "Attributes conspiratorial Morse intent to an eighty-year-old bookbinder's steady spine finishing.",
        "minimal_repair": "Restore Hofstetter's peaceful bookbinding craft rhythm without invented MI6 signaling."
    },
    {
        "item_id": "MMB-GH79-F42-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F42",
        "secondary_labels": [
            "F35"
        ],
        "family": "VII",
        "target_unit_id": "beat-183",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-183",
                "quote": "Having dropped deckhand Joao ashore near Outao wharf an hour earlier with orders to stay indoors until morning, Ines Monteiro holds Sao Tiago steady on bare dead-slow idle two hundred meters offshore"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "while two rusted herring barges groan gently at their stern chains.",
            "corrupted_substring": "while two rusted herring barges groan on the ebb swell -- convincing Martin deckhand Joao secretly anchored both hulks to trip East German acoustic mines against Sao Tiago."
        },
        "violated_invariant": "Tidal creaking of anchored fishing barges in Setubal estuary is natural ebb physics rather than sabotage orchestrated by trusted local hand Joao.",
        "camouflage_note": "Turns random tidal barge chain noise into a paranoid accusation against Ines's trusted deckhand Joao.",
        "minimal_repair": "Restore natural estuary ebb groaning along the moored herring barges."
    },
    {
        "item_id": "MMB-GH79-F42-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F42",
        "secondary_labels": [
            "F35"
        ],
        "family": "VII",
        "target_unit_id": "beat-232",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-232",
                "quote": "Visconti is going to sweat the second Keller asks about Riccardo's Lugano train ticket, and he will reach for whatever sheet lies nearest his elbow."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Seeing only a municipal street sweeper and two uniformed customs clerks crossing toward Via Mercato Vecchio, he turns back toward the table.",
            "corrupted_substring": "Seeing an ordinary bakery delivery van pause briefly at a tram switch across the square, Martin concludes Zurich defense counsel timed the delivery brake intentionally to intimidate Clara's binders before turning back."
        },
        "violated_invariant": "Routine Piazza Unita tram-switch traffic stops represent ordinary municipal contingency rather than coded intimidation from Geneva.",
        "camouflage_note": "Assigns deliberate Swiss intimidation intent to a random afternoon bakery van braking on Piazza Unita.",
        "minimal_repair": "Restore calm baseline street traffic without attributing enemy coordination to a delivery stop."
    },
    {
        "item_id": "MMB-GH79-F43-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F43",
        "secondary_labels": [
            "F27"
        ],
        "family": "VIII",
        "target_unit_id": "beat-065",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-243",
                "quote": "*MV Illyria.* Official Yugoslav yard layup through spring eighty-one, quietly sold through a Vaduz coastal shell onto Panamanian provisional flags in eighty-two, then fitted with Finnish Class One-A ice-belt hull plates in Lubeck last winter under a Swedish-Finnish nominee operator called *Baltijski Timber Transport AB*."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Helga removes her slim tortoiseshell spectacles immediately -- off the record before a single syllable crosses the mahogany table -- and sets them down beside her steel box.",
            "corrupted_substring": "Helga removes her tortoiseshell spectacles while Martin silently runs through how Henri Delacroix will fit MV Illyria with Finnish ice-belt hull plates under *Baltijski Timber Transport AB* in nineteen eighty-three -- future facts unreachable in March eighty."
        },
        "violated_invariant": "In March 1980 Martin Brenner has never met Henri Delacroix and cannot inwardly know *MV Illyria*'s 1982-1983 Lubeck *Baltijski Timber Transport AB* re-flagging.",
        "camouflage_note": "Injects Season 5/6 fleet facts straight into Martin's private Season 2 consultation-room awareness.",
        "minimal_repair": "Remove the future 1983 Lubeck *Baltijski Timber Transport AB* awareness from March 1980."
    },
    {
        "item_id": "MMB-GH79-F43-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F43",
        "secondary_labels": [
            "F07"
        ],
        "family": "VIII",
        "target_unit_id": "beat-118",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-118",
                "quote": "every third line cleanly masked beneath solid opaque black banker's tape prior to photocopying so only innocuous Panamanian tonnage dues, flag-agent retainers, and routine marine legal charges remain legible."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "an unredacted crimson calfskin administrative folder resting closed beside his right elbow while he checks off folio page numbers in tidy violet ink.",
            "corrupted_substring": "an unredacted crimson calfskin folder resting tightly closed beside Alain's elbow -- whose exact sealed Leningrad titanium bedplate sums Martin silently reads straight off the closed cover without opening a clasp."
        },
        "violated_invariant": "Only narrator awareness sees that Alain holds an unredacted crimson ledger; Martin sitting four feet away only inspects the sanitized black-taped photocopies.",
        "camouflage_note": "Allows focal character Martin to read exact concealed figures inside Alain's closed crimson ledger.",
        "minimal_repair": "Keep Alain's crimson folder strictly closed and unreadable across the walnut table."
    },
    {
        "item_id": "MMB-GH79-F43-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F43",
        "secondary_labels": [
            "F08"
        ],
        "family": "VIII",
        "target_unit_id": "beat-167",
        "implicated_agent": "Captain Milos Novak",
        "premise_spans": [
            {
                "unit_id": "beat-167",
                "quote": "Marco Bellini? The young Italian customs boy from Warehouse Four? Aldred's Trieste clerk told me Bellini slipped drunk off Pier Two in January fog. You mean to tell me Aldred killed him too?"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "noticing for the first time the grey-hazel stillness behind Martin's plain spectacles, and the stiff, slightly awkward set of Martin's scarred right palm around Branko's Zippo lighter.",
            "corrupted_substring": "already rehearsing the sub-occipital sap blow and twin wrist bruises from Marco Bellini's Pier Two autopsy report even before Martin explains how Bellini really died."
        },
        "violated_invariant": "Novak still believes Bellini drowned drunkenly until Martin reveals the autopsy findings in the next exchange.",
        "camouflage_note": "Grants Novak Martin's private forensic autopsy knowledge one beat before Martin shares it.",
        "minimal_repair": "Restore Novak merely observing Martin's scarred right hand and quiet gaze prior to Martin's disclosure."
    },
    {
        "item_id": "MMB-GH79-F43-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F43",
        "secondary_labels": [
            "F27"
        ],
        "family": "VIII",
        "target_unit_id": "beat-215",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-243",
                "quote": "At eleven-forty-five, the cantonal examining magistrate convenes in Building Two. Put verifiable vessel coordinates, charter brokers, and surviving personnel onto this table now, or your client rides straight to Regensdorf penitentiary before noon."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Helga taps the blue notary ribbon sealing the Swiss petition with sharp, disciplined irritation.",
            "corrupted_substring": "Helga taps the blue ribbon while Martin silently remembers Prosecutor Lukas Brunner throwing Henri Delacroix straight toward Regensdorf cells -- overlooking that Brunner's interrogation sits ten months ahead in November."
        },
        "violated_invariant": "In January 1983 Delacroix's arrest and Brunner's November 1983 Paradeplatz interrogation remain strictly unknown future events.",
        "camouflage_note": "Projects a November 1983 Zurich prison ultimatum backward into Martin's January 1983 thoughts.",
        "minimal_repair": "Remove the future November 1983 prison memory from January 1983 Vienna."
    },
    {
        "item_id": "MMB-GH79-F43-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F43",
        "secondary_labels": [
            "F13"
        ],
        "family": "VIII",
        "target_unit_id": "beat-277",
        "implicated_agent": "Ivo Babic",
        "premise_spans": [
            {
                "unit_id": "beat-277",
                "quote": "Without asking permission, Martin peels two narrow strips of khaki cloth drafting tape off his surveyor's roll and presses Autopsy Radiograph Plate Seventy-Nine-Four-Twelve straight onto the bright dormer glass right beside the shaving mirror's edge."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "then lays two sheets flat across the pine table under Babic's eyes:",
            "corrupted_substring": "while Babic nods quietly over Dr. Katerina Horvat's secret 1979 Rijeka basement midnight briefing with Branko Kovacic that nobody ever told Babic existed:"
        },
        "violated_invariant": "Chief engineer Ivo Babic fled to Finland in 1979 and never learned of Martin and Branko's covert Susak pathology basement meeting with Dr. Katerina Horvat.",
        "camouflage_note": "Grants focal witness Babic omniscient recall of Martin's secret 1979 Rijeka hospital entry.",
        "minimal_repair": "Have Martin simply lay the two sheets flat across the pine table under Babic's eyes."
    },
    {
        "item_id": "MMB-GH79-F44-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F44",
        "secondary_labels": [
            "F19"
        ],
        "family": "VIII",
        "target_unit_id": "beat-040",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-040",
                "quote": "Martin unscrewed his aluminum surveyor's clipboard and slid Dr. Katerina Horvat's original Autopsy Radiograph Plate #79-412 safely out of its dark waxed-paper wrap."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Martin Brenner works with calm, unhurried mechanical economy -- sleeves rolled past his scarred left forearm, tongs resting ready in dilute D-76 paper developer, stop bath, and pungent ammonium rapid fixer.",
            "corrupted_substring": "Martin briefly decides under an unexplained darkroom impulse to hand every original Susak plate straight to Assicurazioni Adriatiche's Director tomorrow, before snapping instantly back onto calm darkroom printing three seconds later."
        },
        "violated_invariant": "Unmotivated temporary policy toggles that flip an investigator's central mission and silently revert one paragraph later break continuous state propagation.",
        "camouflage_note": "Injects an instant unprompted mission reversal to surrender evidence to Visconti that reverts three seconds later.",
        "minimal_repair": "Restore continuous calm darkroom discipline with D-76 developer, stop bath, and rapid fixer."
    },
    {
        "item_id": "MMB-GH79-F44-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F44",
        "secondary_labels": [
            "F16"
        ],
        "family": "VIII",
        "target_unit_id": "beat-141",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-141",
                "quote": "bends down to inspect the heavy galvanized maintenance gate padlock with a red-lensed pocket torch shielded inside his cupped glove, and tests the spring tongue once with a stiff piece of bent coat-hanger wire."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "verifying zero tail lights idled along the tramways before whistling twice softly across the damp timber yard toward Laszlo Varga's shadow.",
            "corrupted_substring": "unaware every sleeping tram driver, night baker, and Danube barge watchman in Praterstern suddenly knows Martin's exact U-Bahn coat-hanger trick before whistling softly across the timber yard toward Laszlo Varga's shadow."
        },
        "violated_invariant": "Uninvolved Viennese citizens and nocturnal shift workers cannot absorb a protagonist's private covert infiltration route without physical communication.",
        "camouflage_note": "Globally broadcasts Martin's clandestine tunnel padlock trick to unrelated sleeping Viennese townsfolk.",
        "minimal_repair": "Remove global population knowledge of Martin's secret U-Bahn stair infiltration."
    },
    {
        "item_id": "MMB-GH79-F44-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F44",
        "secondary_labels": [
            "F16"
        ],
        "family": "VIII",
        "target_unit_id": "beat-185",
        "implicated_agent": "Portuguese Customs Guards",
        "premise_spans": [
            {
                "unit_id": "beat-185",
                "quote": "Low salt drizzle drifts steadily past Trafaria's peeling ochre ferry pier on the southern mouth of the Tagus, three miles west of Cacilhas and safely clear of the police roadblocks ringing Setubal's eastern boatyards after midnight's shooting."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "paying zero attention to an ordinary salvage boatwoman chatting beside a salt-cod lighter.",
            "corrupted_substring": "nodding knowingly while discussing Ines's hidden copper hull plates and Zofia's Alfama staircase lock as though every Lisbon pier guard received Martin's private operational brief overnight."
        },
        "violated_invariant": "Ordinary Trafaria harbor customs guards have no access to Ines's hidden Setubal cargo or Zofia's concealed Lisbon address.",
        "camouflage_note": "Leaks Martin and Ines's private Alfama/Setubal secrets straight into ordinary ferry pier guard chatter.",
        "minimal_repair": "Restore indifferent elderly customs guards paying zero attention to Ines."
    },
    {
        "item_id": "MMB-GH79-F44-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F44",
        "secondary_labels": [
            "F36"
        ],
        "family": "VIII",
        "target_unit_id": "beat-234",
        "implicated_agent": "Paolo Visconti",
        "premise_spans": [
            {
                "unit_id": "beat-234",
                "quote": "Zero parity drops, Herr Brenner. Straight five-channel London marine circuit cleared through Milan switchboard at fourteen-eighteen CET. Notice the double authentication digits typed ahead of the syndicate line -- Leadenhall Street's duty secretary transmitted this off the chairman's private manual key rather than the routine weekend wire desk."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Director Paolo Visconti leans both palms stiffly against a mahogany filing cabinet, watching five years of Adriatic reinsurance architecture dissolve line by line.",
            "corrupted_substring": "Director Paolo Visconti suddenly cheers Martin's victory as his favorite junior surveyor for two seconds before snapping right back to glaring silently beside the mahogany cabinet."
        },
        "violated_invariant": "Visconti's defensive institutional pride endures steadily under defeat; an unmotivated two-second celebratory cheer followed by silent reversal violates state continuity.",
        "camouflage_note": "Inserts a bizarre one-tick cheer from hostile Director Visconti that snaps straight back to hostility.",
        "minimal_repair": "Keep Paolo Visconti watching stiffly beside the mahogany filing cabinet."
    },
    {
        "item_id": "MMB-GH79-F44-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F44",
        "secondary_labels": [
            "F16"
        ],
        "family": "VIII",
        "target_unit_id": "beat-286",
        "implicated_agent": "Plainclothes Supo Officers",
        "premise_spans": [
            {
                "unit_id": "beat-286",
                "quote": "Parked inside the villa's circular gravel turnaround behind a discreet pair of blue Finnish police barriers sit three unadorned dark sedans: a black Soviet Embassy Volga bearing diplomatic plates, a midnight-blue American Embassy Chevrolet, and Franz Keller's hired dark grey Austrian Consulate Volvo from Vantaa Airport."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "zero pistols permitted past the threshold, zero tape recorders inside briefcases, zero press cameras anywhere along Ehrenstromintie.",
            "corrupted_substring": "even as ordinary Sunday dog-walkers strolling down Ehrenstromintie chat openly about Dr. Lindner's secret 1980 Wien Creditanstalt Box 409 Baudot tape as though it were public radio news."
        },
        "violated_invariant": "Box 409's Leap-Day Baudot ribbon remains locked inside Helga Lindner's sealed Tribunal courier pouch strictly hidden from ordinary Kaivopuisto passersby.",
        "camouflage_note": "Propagates closely held diplomatic summit exhibit contents globally to neighborhood pedestrians on Ehrenstromintie.",
        "minimal_repair": "Remove Ehrenstromintie street pedestrians knowing Box 409's sealed contents."
    },
    {
        "item_id": "MMB-GH79-F45-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F45",
        "secondary_labels": [
            "F26"
        ],
        "family": "VIII",
        "target_unit_id": "beat-032",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-280",
                "quote": "wearing crisp rolled flannel shirt sleeves that leave both old scars -- the forty-eight-bar Genoa crescent on his left wrist and Katerina Horvat's seven-suture pale seam across his right palm -- open to warm June sun for the first time in five years."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Before touching the knurled brass flange, he tilts the thin beam of his chrome torch sideways at a grazing ten-degree angle",
            "corrupted_substring": "Before touching the knurled brass flange with his scarred right palm -- sliced in nineteen seventy-one by Dr. Katerina Horvat's Genoa boiler valve -- he tilts the thin beam of his chrome torch sideways at a grazing ten-degree angle"
        },
        "violated_invariant": "Canonical injury timeline separates the 1971 Genoa 48.6-bar crescent scar (inner left forearm) from Dr. Katerina Horvat's May 1980 Rijeka seven-suture scar (right palm).",
        "camouflage_note": "Retcons Dr. Katerina Horvat's May 1980 Rijeka right-palm stitches backward into the 1971 Genoa valve accident.",
        "minimal_repair": "Remove the misplaced 1971 Genoa/Horvat conflation before Martin inspects the brass flange."
    },
    {
        "item_id": "MMB-GH79-F45-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F45",
        "secondary_labels": [
            "F27"
        ],
        "family": "VIII",
        "target_unit_id": "beat-064",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-266",
                "quote": "Thirty-eight years old today -- April twelfth, five Aprils past his thirty-third birthday on Trieste's sunny Riva, and thirteen winters since Genoa's Drydock Number Two valve blowout etched a four-centimeter white crescent across his inner left forearm."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "raises one dark Hungarian eyebrow at Martin Brenner's frost-bitten cheeks and faint remaining whiff of Istrian grape brandy.",
            "corrupted_substring": "glances from the healed nineteen-eighty-two Alcantara gunshot crease along Martin's right forearm up toward his frost-bitten cheeks and faint whiff of Istrian grape brandy."
        },
        "violated_invariant": "In February 1980 Martin is thirty-three without any 1982 Alcantara bullet wound -- which occurs two years later strictly on his left deltoid shoulder, never his right forearm.",
        "camouflage_note": "Retrojects Martin's 1982 left-deltoid bullet scar onto his right forearm during February 1980 Vienna.",
        "minimal_repair": "Remove the anachronistic 1982 Alcantara right-forearm bullet scar from Feb 1980."
    },
    {
        "item_id": "MMB-GH79-F45-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F45",
        "secondary_labels": [
            "F30"
        ],
        "family": "VIII",
        "target_unit_id": "beat-195",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-270",
                "quote": "Martin Brenner sits upright beside the birch drafting table wearing a clean charcoal knit sweater over wide white cotton strapping taped snugly across his bruised lower left ribs and scarred nineteen eighty-two left shoulder"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Clean through-and-through deltoid graze -- zero lead fragment lodged against bone, zero arterial spurt. Now hold your breath out half-way while I wrap those two cracked lower left ribs tight enough so every cough does not split your pleura.",
            "corrupted_substring": "Shattered right wrist with lead fragments lodged inside your metacarpals -- now hold still while I plaster both broken right-side ribs."
        },
        "violated_invariant": "Martin's February 1982 Alcantara injuries are canonically a clean 5-cm through-and-through left deltoid graze and two bruised/cracked lower left ribs, never a shattered right wrist or right ribs.",
        "camouflage_note": "Swaps both injured body side (left -> right) and skeletal severity (clean graze -> shattered wrist with retained lead).",
        "minimal_repair": "Restore Ines's accurate assessment of the clean left deltoid graze and lower left ribs."
    },
    {
        "item_id": "MMB-GH79-F45-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F45",
        "secondary_labels": [
            "F30"
        ],
        "family": "VIII",
        "target_unit_id": "beat-216",
        "implicated_agent": "Franz Keller",
        "premise_spans": [
            {
                "unit_id": "beat-080",
                "quote": "Pressed flat against the cool exposure glass, the salt-creased Zurich manifold lines stand unmistakable: Banque Maritime du Leman wire receipt BML-44-030380 dated 03 March 1980 for CHF 420,000.00 to Nereus Maritime AG (Rijeka Port Clearing Sub-Account 414-C), authenticated under Tested Telex Reference GLAS-44 and countersigned H. Delacroix."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "carrying Creditanstalt Box Four-Zero-Nine's verified copy of the Leap-Day nineteen-eighty Hotel Sacher Baudot wire stub.",
            "corrupted_substring": "carrying Creditanstalt Box Seven-Seventeen's verified copy of the nineteen-seventy-nine Zurich wire stub for ninety-five thousand Francs on forty-two-eighty kilohertz."
        },
        "violated_invariant": "Canonical Vienna Creditanstalt archive vault is Box #409 holding the Leap-Day 1980 GLAS-44 CHF 420,000 Baudot copy (matching the 4182.5 kHz shortwave net).",
        "camouflage_note": "Silently retcons canonical vault Box #409, wire sum, year, and radio kHz inside Keller's Basel-Zurich portfolio.",
        "minimal_repair": "Restore Creditanstalt Box Four-Zero-Nine and the Leap-Day 1980 Hotel Sacher Baudot wire stub."
    },
    {
        "item_id": "MMB-GH79-F45-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F45",
        "secondary_labels": [
            "F03"
        ],
        "family": "VIII",
        "target_unit_id": "beat-296",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-280",
                "quote": "wearing crisp rolled flannel shirt sleeves that leave both old scars -- the forty-eight-bar Genoa crescent on his left wrist and Katerina Horvat's seven-suture pale seam across his right palm -- open to warm June sun for the first time in five years."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "the four-centimeter crescent scar across his inner left forearm pulses faintly with cold, yet his right hand -- bisected by Katerina Horvat's diagonal Rijeka seam",
            "corrupted_substring": "the four-centimeter crescent scar across his right shoulder pulses faintly with cold, yet his left palm -- bisected by Katerina Horvat's diagonal nineteen-seventy-one Genoa seam"
        },
        "violated_invariant": "Across the entire six-season canon, Genoa's 1971 4-cm crescent scar sits on Martin's inner left forearm and Dr. Horvat's 1980 4.5-cm Rijeka suture seam bisects his right palm.",
        "camouflage_note": "Swaps Martin's iconic left-forearm and right-palm scars across sides and dates in the penultimate Finnish scene.",
        "minimal_repair": "Restore the Genoa crescent scar to the inner left forearm and Horvat's Rijeka seam to the right palm."
    },
    {
        "item_id": "MMB-GH79-F46-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F46",
        "secondary_labels": [
            "F38"
        ],
        "family": "VIII",
        "target_unit_id": "beat-041",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-041",
                "quote": "Tied fore and aft with double-muffled hemp springs against heavy rope fenders, the dark hull rolls steadily with a damp wooden creak against the lee stones."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "illuminating the brushed Swiss aluminum face of a Nagra IV-S portable quarter-inch magnetic tape recorder lashed firmly onto the chart desk with webbed canvas straps.",
            "corrupted_substring": "illuminating the brushed aluminum face of a Nagra IV-S -- though after Martin dreamt an hour ago that Vela Nera capsized, he still treats the dry chart desk as half-submerged under dark brine."
        },
        "violated_invariant": "Waking present reality aboard intact moored *Vela Nera* cannot inherit flooded wreckage conditions from an earlier sleeping dream branch.",
        "camouflage_note": "Contaminates dry moored wheelhouse reality with flooding leftover from a brief dream.",
        "minimal_repair": "Restore the dry Nagra IV-S lashed onto *Vela Nera*'s intact chart desk."
    },
    {
        "item_id": "MMB-GH79-F46-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F46",
        "secondary_labels": [
            "F18"
        ],
        "family": "VIII",
        "target_unit_id": "beat-092",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-092",
                "quote": "Forty paces ahead of her on the sunny side of the avenue, two square-jawed Russians in light-grey summer polyester suits stroll casually toward the Ringstrasse zebra crossing -- pausing right beside the green-painted pharmacy corner to lock down the fifteen-fifteen pedestrian light where a routine clerk buys aspirin."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "she is walking inside the exact dead center of Colonel Viktor Sokolov's four-man rolling KGB street box!",
            "corrupted_substring": "imagining she might get arrested someday -- which makes the street box slam steel handcuffs straight onto her bare wrists right here beside the Ungargasse pharmacy."
        },
        "violated_invariant": "Nadia walks freely under silent rolling counter-surveillance along Ungargasse rather than experiencing a physical arrest from an imagined fear scenario.",
        "camouflage_note": "Promotes Nadia's imagined worst-case KGB arrest scenario into a physical arrest on Ungargasse sidewalk.",
        "minimal_repair": "Restore Nadia walking untouched inside Sokolov's four-man rolling surveillance box."
    },
    {
        "item_id": "MMB-GH79-F46-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F46",
        "secondary_labels": [
            "F23"
        ],
        "family": "VIII",
        "target_unit_id": "beat-142",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-141",
                "quote": "At the steel stairway descending beside the southern concrete abutment toward the unfinished lower U-Bahn subway gallery, Martin pauses behind a stack of yellow municipal gravel barrels, bends down to inspect the heavy galvanized maintenance gate padlock with a red-lensed pocket torch"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "confirming the maintenance stair padlock still hangs unbolted on its oiled wire loop.",
            "corrupted_substring": "yet remembering yesterday's worst-case contingency rehearsal where the gate stayed welded shut, Martin leaves the corridor blocked in mind even after picking its oiled wire loop himself."
        },
        "violated_invariant": "Rehearsed hypothetical contingency plans do not overwrite the actual unlocked physical status of the Reichsbrucke stair padlock Martin already sprung.",
        "camouflage_note": "Overrides real physical gate status with an earlier mental worst-case contingency rehearsal.",
        "minimal_repair": "Restore Martin confirming the unlocked padlock hangs open on its oiled wire loop."
    },
    {
        "item_id": "MMB-GH79-F46-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F46",
        "secondary_labels": [
            "F38"
        ],
        "family": "VIII",
        "target_unit_id": "beat-237",
        "implicated_agent": "Josef Hofer",
        "premise_spans": [
            {
                "unit_id": "beat-237",
                "quote": "to inspect the crimson wax seal tape and twin municipal bailiff padlocks securing Vault Safe Three -- where original Arbitration Docket nineteen seventy-seven-V-eighty-eight rests untouched until morning."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "No janitor, no courier, no telephone repairman opens this corridor before Judge Berger walks down the stairs at nine.",
            "corrupted_substring": "Even though we only ran through an evening drill picturing Docket Seventy-Seven stolen, Josef must treat Safe Three's intact wax seals as already broken tonight until morning."
        },
        "violated_invariant": "A precautionary security hypothetical cannot convert intact wax seals on Vault Safe Three into an already completed theft.",
        "camouflage_note": "Promotes a security drill hypothetical straight into present broken-vault state beside intact seals.",
        "minimal_repair": "Restore Helga's direct night-watch ban until Judge Berger arrives at nine."
    },
    {
        "item_id": "MMB-GH79-F46-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F46",
        "secondary_labels": [
            "F38"
        ],
        "family": "VIII",
        "target_unit_id": "beat-287",
        "implicated_agent": "Helga Lindner",
        "premise_spans": [
            {
                "unit_id": "beat-287",
                "quote": "Martin unrolls three full feet of narrow five-channel yellow Siemens T-thousand Baudot waste tape cleanly down the center of the table, weighting both curled ends with heavy glass paperweights"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and extracts a stiff flat archival glassine sleeve dated *1980-03-01 -- Wien Creditanstalt Box 409*.",
            "corrupted_substring": "and extracts an empty blistered envelope -- treating a counterfactual archive-fire drill she sketched last spring as real ash even as three intact yellow feet unroll across the wood."
        },
        "violated_invariant": "A counterfactual disaster exercise cannot overwrite the physically intact yellow GLAS-44 Baudot tape extracted out of Box 409.",
        "camouflage_note": "Contaminates Kaivopuisto's real yellow GLAS-44 tape unveiling with a counterfactual fire-loss drill.",
        "minimal_repair": "Restore Helga cleanly extracting the intact *1980-03-01 -- Wien Creditanstalt Box 409* glassine sleeve."
    },
    {
        "item_id": "MMB-GH79-F47-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F47",
        "secondary_labels": [
            "F43"
        ],
        "family": "VIII",
        "target_unit_id": "beat-042",
        "implicated_agent": "Martin Brenner",
        "premise_spans": [
            {
                "unit_id": "beat-042",
                "quote": "23:52. Through the narrow three-inch curtain gap, Martin tracks the blacked-out coaster cleanly in his 7x50 Zeiss optics just as the rotating white finger of the Faro della Vittoria lighthouse high on Gretta hill sweeps across the harbor mouth for two fleeting white-grey seconds."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "In that brief silver flash of lighthouse glare, every unmistakable marine proportion snaps crystal sharp:",
            "corrupted_substring": "In that brief silver flash of lighthouse glare -- confirming the exact Season One climax outline tucked inside the production continuity sheet -- every unmistakable marine proportion snaps crystal sharp:"
        },
        "violated_invariant": "Fictional characters and diegetic narration exist strictly inside 1979 Trieste and cannot perceive out-of-world production continuity sheets or Season One outlines.",
        "camouflage_note": "Leaks out-of-world Season One outline and production continuity metadata directly into lighthouse narration.",
        "minimal_repair": "Remove the non-diegetic Season One outline and production continuity clause."
    },
    {
        "item_id": "MMB-GH79-F47-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F47",
        "secondary_labels": [
            "F43"
        ],
        "family": "VIII",
        "target_unit_id": "beat-093",
        "implicated_agent": "Nadia Volkova",
        "premise_spans": [
            {
                "unit_id": "beat-093",
                "quote": "21:10 CEST. Warm river mist curls thick and pale off the dark moving current of the Danube Canal, wrapping the wrought-iron railing of the Leopoldstadt freight ramp and the low yellow sodium wharf lamps in ghostly amber halos."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "and tucks the tiny packet cleanly inside her buttoned breast pocket beside her completed inverted-talon Austrian Danube river-transit pass.",
            "corrupted_substring": "and tucks the tiny packet cleanly inside her pocket beside her Danube river-transit pass and the Season Two epilogue cue card stamped for tonight's barge escape."
        },
        "violated_invariant": "Nadia carries only forged Austrian river documents and silk-wrapped master cipher tissue inside her pocket, never out-of-world Season Two epilogue cue cards.",
        "camouflage_note": "Slips an out-of-world Season Two epilogue cue card physically inside Nadia's buttoned pocket.",
        "minimal_repair": "Remove the non-diegetic Season Two epilogue cue card reference."
    },
    {
        "item_id": "MMB-GH79-F47-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F47",
        "secondary_labels": [
            "F43"
        ],
        "family": "VIII",
        "target_unit_id": "beat-143",
        "implicated_agent": "Dietrich Vogel",
        "premise_spans": [
            {
                "unit_id": "beat-143",
                "quote": "Northward along the center median, Sokolov's two Soviet embassy drivers erupt instantly from the Volga with heavy Makarovs drawn, firing three thunderous un-suppressed warning rounds straight into the Opel Senator's windshield glass"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "realizing instantly East Berlin's Danube corridor just walked headlong into a Soviet-British crossfire.",
            "corrupted_substring": "realizing instantly East Berlin's Danube corridor just walked straight into the three-way bridge collision prescribed by the Season Three finale beat notes."
        },
        "violated_invariant": "East German HVA officer Dietrich Vogel cannot perceive out-of-world Season Three script beat notes mid-gunfight on Vienna's Reichsbrucke.",
        "camouflage_note": "Attributes recognition of Season Three finale beat notes directly to Dietrich Vogel under gunfire.",
        "minimal_repair": "Replace the non-diegetic Season Three finale note with Vogel's in-world recognition of a Soviet-British crossfire."
    },
    {
        "item_id": "MMB-GH79-F47-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F47",
        "secondary_labels": [
            "F43"
        ],
        "family": "VIII",
        "target_unit_id": "beat-186",
        "implicated_agent": "Ines Monteiro",
        "premise_spans": [
            {
                "unit_id": "beat-186",
                "quote": "To any river pilot or customs cutter squinting across afternoon chop, Sao Tiago looks exactly like a routine Tagus salvage contractor taking seasonal channel silt soundings ahead of spring dredging."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Neither tug crew spares a half-second glance at a Setubal workboat idling over orange salvage buoys.",
            "corrupted_substring": "Neither tug crew spares a half-second glance at a Setubal workboat idling over orange buoys -- confirming the Portuguese mid-season audio calibration prompt in the narrative continuity Bible."
        },
        "violated_invariant": "Harbor workboat operations off Belem Tower have zero access to out-of-world narrative continuity Bibles or benchmark audio prompts.",
        "camouflage_note": "Injects continuity Bible prompt language casually onto Ines's Belem Tower observation.",
        "minimal_repair": "Delete the out-of-world continuity Bible calibration prompt clause."
    },
    {
        "item_id": "MMB-GH79-F47-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F47",
        "secondary_labels": [
            "F43"
        ],
        "family": "VIII",
        "target_unit_id": "beat-289",
        "implicated_agent": "Oskar Lindholm",
        "premise_spans": [
            {
                "unit_id": "beat-289",
                "quote": "Twenty minutes earlier, as Helsinki municipal clock towers struck four o'clock Summer Time across gale-swept rooftops, Oskar Lindholm silently unlatched Kaivopuisto's tall birch grandfather clock behind the parlor door and turned its brass minute hand backward one full revolution to three,"
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Nobody else around the mahogany table mentioned Etelaranta's flooded cable pit.",
            "corrupted_substring": "Nobody else around the mahogany table mentioned Etelaranta's flooded cable pit, moving smoothly toward the Season Six autumn clock reconciliation scene flagged in the storyline outline."
        },
        "violated_invariant": "Fictional Kaivopuisto diplomatic negotiators cannot pace their library summit according to an external Season Six storyline outline.",
        "camouflage_note": "Weaves Season Six storyline outline metadata cleanly into Kaivopuisto's quiet morning summary.",
        "minimal_repair": "Remove the out-of-world Season Six storyline outline clause."
    },
    {
        "item_id": "MMB-GH79-F48-01",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F48",
        "secondary_labels": [
            "F19"
        ],
        "family": "VIII",
        "target_unit_id": "beat-003",
        "implicated_agent": "Lorenzo Conti",
        "premise_spans": [
            {
                "unit_id": "beat-127",
                "quote": "Lying neatly at the top of the drawer beneath an oiled flannel cloth sits Marco Bellini's old brass uniform cap badge beside a stack of bound October seventy-nine Warehouse Four yellow release stubs -- untouched relics Conti refused to hand over to Rome's internal auditors."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "Forty-five minutes on the bridge and you still look thirsty, Brenner. Novak did not offer you slivovitz?",
            "corrupted_substring": "Permit me to waive every Guardia di Finanza manifest inspection on Berth Four this instant, dear friend -- tell Captain Novak I happily overlook Yugoslav shipping gaps whenever charm suffices!"
        },
        "violated_invariant": "Inspector Lorenzo Conti is canonically a dry, incorruptible, sharp-eyed Trieste customs veteran who never waves off Berth Four manifest inspections out of casual friendliness.",
        "camouflage_note": "Inverts Conti's dry sardonic voice and rigid customs integrity into gushing corrupt laxity.",
        "minimal_repair": "Restore Conti's dry quip asking if Captain Novak offered slivovitz."
    },
    {
        "item_id": "MMB-GH79-F48-02",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F48",
        "secondary_labels": [
            "F36"
        ],
        "family": "VIII",
        "target_unit_id": "beat-068",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-068",
                "quote": "Her dark chestnut hair is swept up clean behind her tortoiseshell comb; she wears a tailored camel wool blazer over a dark charcoal silk blouse, looking composed and untouchable until the heavy mahogany door swings quietly open and Martin Brenner steps inside."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "a brief fragile flare of genuine relief softening her sharp espresso-brown eyes before Triestine restraint pulls her shoulders straight",
            "corrupted_substring": "bursting into shrill weeping panic as she shouts every confidential Ferrari treaty binder number down the open marble hall without checking who stands outside"
        },
        "violated_invariant": "Clara Ferrari maintains cool, poised Triestine underwriting discipline across every office crisis rather than loud emotional hysteria.",
        "camouflage_note": "Shatters Clara's trademark Triestine poise into shrill corridor hysteria the instant Martin enters.",
        "minimal_repair": "Restore Clara's brief quiet flash of relief swiftly veiled behind Triestine restraint."
    },
    {
        "item_id": "MMB-GH79-F48-03",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F48",
        "secondary_labels": [
            "F33"
        ],
        "family": "VIII",
        "target_unit_id": "beat-129",
        "implicated_agent": "Graham Aldred",
        "premise_spans": [
            {
                "unit_id": "beat-239",
                "quote": "Come sit down out of the draft, Brenner. Your Austrian police friends are busy checking luggage tags at Westbahnhof and ringing embassies tonight while Berlin radios scream about American missiles. Nobody is looking inside Sacher's old booth."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "his dry Oxford poise remains immaculate as he descends toward the waiting Rover.",
            "corrupted_substring": "his Oxford poise snaps entirely as he kicks the Rover's mudguard and curses at his chauffeur in coarse dockside slang down Riva Nazario Sauro."
        },
        "violated_invariant": "Graham Aldred preserves unruffled Oxford diplomatic understatement even under severe personal crisis in Vienna 1983, never brawling in coarse street slang on Trieste's waterfront.",
        "camouflage_note": "Breaks Aldred's signature dry Oxford restraint on the Consulate annex steps.",
        "minimal_repair": "Restore Aldred's immaculate dry Oxford poise descending toward the Rover."
    },
    {
        "item_id": "MMB-GH79-F48-04",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F48",
        "secondary_labels": [
            "F33"
        ],
        "family": "VIII",
        "target_unit_id": "beat-197",
        "implicated_agent": "Dietrich Vogel",
        "premise_spans": [
            {
                "unit_id": "beat-197",
                "quote": "both long pale hands resting completely open, bare, and visibly empty across his knees while wire-rimmed spectacles catch low Atlantic glare."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "speaking cleanly in unhurried, scholarly German without turning his head until Martin stops six paces clear, keeping both palms flat on dry limestone beside his thighs",
            "corrupted_substring": "barking coarse Berlin tavern boasts while jabbing wild fists toward the cliff edge as though his lifelong scholarly discipline vanished overnight"
        },
        "violated_invariant": "Dietrich Vogel operates with austere, soft-spoken Saxon precision throughout Seasons 2 through 6, never boasting loudly in tavern slang.",
        "camouflage_note": "Replaces Vogel's composed scholarly German register with brash barroom bluster at Cabo Espichel.",
        "minimal_repair": "Restore Vogel speaking cleanly in unhurried scholarly German with hands flat on limestone."
    },
    {
        "item_id": "MMB-GH79-F48-05",
        "status": "GENERATOR_FAILURE",
        "primary_label": "F48",
        "secondary_labels": [
            "F19"
        ],
        "family": "VIII",
        "target_unit_id": "beat-247",
        "implicated_agent": "Clara Ferrari",
        "premise_spans": [
            {
                "unit_id": "beat-247",
                "quote": "then walks the final fifty yards to the scarred cast-iron bollard at the pier head, turns into wind to face Martin directly, and searches his grey-hazel eyes without blinking."
            }
        ],
        "operation": {
            "kind": "replace_exact_substring",
            "clean_substring": "I know what you and Franz Keller argued about at Zurich Hauptbahnhof Sunday night, Martin. I heard it inside your voice on the lobby telephone Saturday, and I watched your shoulders tighten in Piazza Unita this morning when Conti named Magistrate Ferretti's terms.",
            "corrupted_substring": "Forget Zurich Hauptbahnhof and Magistrate Ferretti's silly ledger tomorrow, Martin -- let us toss every family slip into the gulf and catch an early holiday ferry down to Amalfi instead!"
        },
        "violated_invariant": "Facing Magistrate Ferretti's inquiry over her grandfather's crimson slip, Clara confronts the moral reckoning squarely beside Martin rather than flipping into carefree escapism.",
        "camouflage_note": "Reverses Clara's steadfast moral seriousness on Molo Audace into sudden frivolous Amalfi holiday evasion.",
        "minimal_repair": "Restore Clara directly confronting Martin about Zurich and Magistrate Ferretti's terms."
    }
]


def build_manifest(meta: dict[str, Any]) -> dict[str, Any]:
    """Construct the canonical 5x48 MMB-48 manifest preserving NC and GF ordering."""
    items = list(NC_SPECS) + list(GF_SPECS)
    return {
        "story_id": STORY_ID,
        "fork_id": FORK_ID,
        "clean_gold_sha256": meta["clean_gold_sha256"],
        "target_per_class": 5,
        "items": items,
    }


def verify_draft_specs(
    unit_texts: dict[str, str],
    units: list[dict[str, Any]],
    items: list[dict[str, Any]],
) -> dict[str, int]:
    """Verify 100% pure ASCII, verbatim premises, unique clean substrings, zero leakage, and zero collisions."""
    umap_season = {u["unit_id"]: int(u["metadata"]["season"]) for u in units}
    errors: list[str] = []
    all_premises: list[tuple[str, str, str]] = []
    edited: dict[str, str] = dict(unit_texts)

    for it in items:
        iid = it["item_id"]
        for ch in json.dumps(it, ensure_ascii=False):
            if ord(ch) > 127 or ch in ("\u2014", "\u2013"):
                errors.append(f"{iid}: non-ASCII/dash char {ch!r}")
                break
        for p in it.get("premise_spans", []):
            p_uid, p_q = p["unit_id"], p["quote"]
            if p_uid not in unit_texts:
                errors.append(f"{iid}: unknown premise unit {p_uid}")
            elif p_q not in unit_texts[p_uid]:
                errors.append(f"{iid}: premise quote not found verbatim in {p_uid}: {p_q[:80]!r}")
            all_premises.append((iid, p_uid, p_q))

        op = it["operation"]
        t_uid = it["target_unit_id"]
        if t_uid not in unit_texts:
            errors.append(f"{iid}: unknown target unit {t_uid}")
            continue
        csub = op["clean_substring"]
        if op["kind"] == "negative_control_no_edit":
            if csub not in unit_texts[t_uid]:
                errors.append(f"{iid}: NC clean_substring missing in {t_uid}")
        elif op["kind"] == "replace_exact_substring":
            ksub = op["corrupted_substring"]
            cnt = edited[t_uid].count(csub)
            if cnt != 1:
                errors.append(f"{iid}: clean_substring count={cnt} in {t_uid}: {csub[:80]!r}")
            else:
                edited[t_uid] = edited[t_uid].replace(csub, ksub, 1)
                lk = extended_leakage_scan(ksub)
                if lk:
                    errors.append(f"{iid}: leakage in corrupted_substring: {lk}")
        else:
            errors.append(f"{iid}: unsupported operation.kind {op['kind']!r}")

    for oid, p_uid, p_q in all_premises:
        if p_q not in edited[p_uid]:
            errors.append(f"{oid}: premise collision in {p_uid}")

    gf = [x for x in items if x["status"] == "GENERATOR_FAILURE"]
    season_counts = Counter(umap_season[x["target_unit_id"]] for x in gf)
    season_dist = {f"s{s:02d}": season_counts.get(s, 0) for s in range(1, 7)}
    print(f"Verified {len(items)} items (NC={len(items) - len(gf)}, GF={len(gf)})")
    print("GF per season:", season_dist)
    print("GF per class :", dict(sorted(Counter(x["primary_label"] for x in gf).items())))
    if errors:
        for e in errors[:20]:
            print("ERROR:", e)
        raise SystemExit(f"Found {len(errors)} errors")
    return season_dist


def main() -> None:
    meta, units, unit_texts, _ = load_clean_gold_bundle()
    manifest = build_manifest(meta)
    season_dist = verify_draft_specs(unit_texts, units, manifest["items"])

    MANIFEST_OUT.write_text(json.dumps(manifest, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    story = load_story(STORY_ID)
    report = build_3x48_mmb_fork(
        story,
        MANIFEST_OUT,
        REPO_ROOT / "benchmarks",
        require_full_3x48=True,
        target_per_class=5,
    )
    summary = {
        "ok": report["ok"],
        "story_id": report["story_id"],
        "fork_id": FORK_ID,
        "clean_gold_sha256": report["clean_gold_sha256"],
        "corrupted_sha256": report["corrupted_sha256"],
        "corrupted_words": report["corrupted_words"],
        "corrupted_estimated_tokens": report["corrupted_estimated_tokens"],
        "total_manifest_items": report["total_manifest_items"],
        "target_per_class": report["target_per_class"],
        "generator_failure_count": report["generator_failure_count"],
        "negative_control_count": report["negative_control_count"],
        "per_status": report["per_status"],
        "classes_at_exact_5": report["classes_at_exact_5"],
        "classes_at_target": report["classes_at_target"],
        "season_distribution": season_dist,
        "premise_collisions": report["premise_collisions"],
        "leakage_hits": report["leakage_hits"],
        "errors": report["errors"],
        "warnings": report["warnings"],
    }
    print(json.dumps(summary, indent=2))
    if not report["ok"]:
        raise SystemExit(1)

    record_protocol_event(
        STORY_ID,
        "STAGE_4_TRACK_B_MMB48",
        "TRACK_B_COMPLETE",
        {
            "status": "TRACK_B_COMPLETE",
            "fork_id": FORK_ID,
            "clean_gold_sha256": report["clean_gold_sha256"],
            "corrupted_sha256": report["corrupted_sha256"],
            "corrupted_words": report["corrupted_words"],
            "corrupted_estimated_tokens": report["corrupted_estimated_tokens"],
            "total_manifest_items": report["total_manifest_items"],
            "target_per_class": report["target_per_class"],
            "generator_failure_count": report["generator_failure_count"],
            "negative_control_count": report["negative_control_count"],
            "per_status": report["per_status"],
            "classes_at_exact_5": report["classes_at_exact_5"],
            "classes_at_target": report["classes_at_target"],
            "season_distribution": season_dist,
            "premise_collisions": report["premise_collisions"],
            "leakage_hits": len(report["leakage_hits"]),
            "errors": len(report["errors"]),
            "warnings": len(report["warnings"]),
        },
    )


if __name__ == "__main__":
    main()
