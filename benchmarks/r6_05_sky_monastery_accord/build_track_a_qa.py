#!/usr/bin/env python3
"""Build and validate the 192-item (8x24) Track-A Clean-Gold QA catalog for r6_05_sky_monastery_accord."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_suite.schema import extended_leakage_scan, validate_qa_catalog  # noqa: E402
from benchmark_suite.story_loader import load_story  # noqa: E402

STORY_ID = "r6_05_sky_monastery_accord"
GREGORIAN_RX = re.compile(
    r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December|"
    r"Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|march|may)\b"
)


def extract_quote(unit_map: dict[str, Any], uid: str, needle: str) -> dict[str, str]:
    """Return a verified verbatim quote dict from unit_map[uid].text containing needle."""
    text = unit_map[uid].text
    if needle in text and len(needle) >= 55 and "\n" not in needle:
        return {"unit_id": uid, "quote": needle}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if needle in line:
            if len(line) <= 230:
                return {"unit_id": uid, "quote": line}
            # Split into sentence-like segments on ". " or "! " or "? " while preserving verbatim slice
            idx = line.find(needle)
            start = max(0, idx - 80)
            end = min(len(line), idx + len(needle) + 100)
            # Expand to word boundaries
            while start > 0 and line[start - 1] not in (" ", "\t"):
                start -= 1
            while end < len(line) and line[end] not in (" ", "\t"):
                end += 1
            snippet = line[start:end].strip()
            assert snippet in text, f"Snippet mismatch in {uid}: {snippet!r}"
            return {"unit_id": uid, "quote": snippet}
    raise ValueError(f"Needle {needle!r} not found in {uid}")


def make_item(
    unit_map: dict[str, Any],
    sha256: str,
    *,
    qa_num: int,
    split: str,
    category: str,
    subcategory: str,
    temporal_band: str,
    question: str,
    gold_answer: str,
    key_facts: list[str],
    partial_criteria: str,
    spans: list[tuple[str, str]],
    prominence: str | None = None,
    tom_order: int | None = None,
) -> dict[str, Any]:
    return {
        "qa_id": f"{STORY_ID}__{category}_{qa_num:03d}",
        "story_id": STORY_ID,
        "story_format": "rpg",
        "clean_gold_sha256": sha256,
        "split": split,
        "category": category,
        "subcategory": subcategory,
        "tom_order": tom_order,
        "prominence": prominence,
        "temporal_band": temporal_band,
        "question": question,
        "gold_answer": gold_answer,
        "key_facts_for_2_points": key_facts,
        "partial_criteria_for_1_point": partial_criteria,
        "evidence_spans": [extract_quote(unit_map, uid, ndl) for uid, ndl in spans],
    }


def build_q1(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96: 6 major + 6 marginal ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q1",
        subcategory="taro_windward_aging_and_resonance_strain_arc",
        prominence="major", temporal_band="full_arc",
        question="Trace Taro Windward's chronological aging (Y112-Y115 SA) and his cumulative Resonance Strain episodes from his first downdraft rescue at Nimbus-Crown (beat-004, beat-005) through Crucible-Bay, Tea-Atoll, and the high-altitude Y115 Galewake ascent (beat-075, beat-103, beat-287, beat-296).",
        gold_answer="Taro Windward begins the chronicle at age 16 on 04 Galewake Y112 SA (beat-001), turns 17 on 19 Amberwind Y112 SA (beat-092), turns 18 on 19 Amberwind Y113 SA (beat-176), and turns 19 on 19 Amberwind Y114 SA (beat-252, beat-300). Across all six books, his principal physiological hazard is cumulative inner-ear Resonance Strain from heavy elemental channeling: mild ring-ear after banking the falling supply gondola on 05 Galewake Y112 SA eased by warm ginger tea (beat-004, beat-005); sharper tremor strain in Shaft Nine on 28 Galewake Y112 SA (beat-025); persistent high inner-ear hum after floating Mina across Slagbane's heated bronze cooling grate on 16 Doldrum Y112 SA cleared immediately by Healer Sana's Salt-Crust Tea (beat-074, beat-075); acute dizziness and pulse spike during an eighth consecutive pressure shift on Tea-Atoll on 14 Cinderleaf Y112 SA checked by Renji (beat-103); and blinding Resonance Strain at twelve thousand feet during the 08 Galewake Y115 SA storm ascent (beat-287). After straining his ribs forcing the Master Wind-Astrolabe's Third Detent on 15 Galewake Y115 SA (beat-293), Taro recovers cleanly with zero permanent impairment by 24 Galewake Y115 SA (beat-296, beat-300).",
        key_facts=[
            "Taro ages from 16 in Y112 SA (beat-001) to 17 (beat-092), 18 (beat-176), and 19 by 19 Amberwind Y114 SA (beat-252, beat-300).",
            "He suffers escalating Resonance Strain across Nimbus-Crown (beat-004), Shaft Nine (beat-025), Slagbane's heated grate cleared by Salt-Crust Tea (beat-074, beat-075), Tea-Atoll's eighth pressure shift (beat-103), and the 12,000-foot Galewake storm ascent (beat-287).",
            "He rests strained ribs after forcing the Third Detent on 15 Galewake Y115 SA (beat-293, beat-296) and finishes healthy at age 19 (beat-300).",
        ],
        partial_criteria="Tracks Taro's age progression and at least two Resonance Strain incidents without linking the Salt-Crust Tea remedy, the Tea-Atoll collapse, and the 12,000-foot Y115 ascent.",
        spans=[
            ("beat-005", "last faint buzz of Resonance Strain has settled cleanly"),
            ("beat-075", "last faint high inner-ear hum of Resonance Strain from floating Mina"),
            ("beat-103", "Taro catches himself on one knee beside the cushioned border"),
            ("beat-287", "fights through sudden, blinding Resonance Strain"),
            ("beat-296", "Rest your ribs tonight"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q1",
        subcategory="mina_stonehand_blindness_seismic_sensing_and_aging",
        prominence="major", temporal_band="full_arc",
        question="Trace Mina Stonehand's aging (18 to 20) and how her permanent blindness shapes her barefoot seismic-sensing physiology, water-hull disorientation, and airborne compensation from Book 1 through Book 6 (beat-014, beat-031, beat-033, beat-137, beat-212, beat-237, beat-293).",
        gold_answer="Mina Stonehand enters the journey permanently blind at age 17 before turning 18 on 22 Raincrest Y112 SA (beat-033), turning 19 on 22 Raincrest Y113 SA (beat-137), and turning 20 on 22 Raincrest Y114 SA (beat-212, beat-299). Without sight, Mina perceives structural geometry, hidden bronze dampers, and approaching footsteps through bare feet and fingertips pressed against solid stone, enabling her to detect High-Pinion's hollow D-flat boundary pillar (beat-014) and sealed basalt vaults (beat-254). Conversely, prolonged separation from solid bedrock aboard wooden river hulls like Willow-Poler dulls her seismic clarity into tense water-nausea (beat-031), and extended glider flight across Ash-Gorge robs her of all ground reference until Taro guides her by barometric cheek-pressure and wing-spar hum (beat-237). In the Zenith Bell climax on 15 Galewake Y115 SA, she drops barefoot across a half-inch splitting mortar seam beneath Nimbus-Crown's northeast pillar and braces it with Earth-Craft until healed mortar seals it permanently (beat-293, beat-296).",
        key_facts=[
            "Permanently blind Mina turns 18 on 22 Raincrest Y112 SA (beat-033), 19 in Y113 SA (beat-137), and 20 in Y114 SA (beat-212).",
            "Her barefoot seismic telemetry weakens into tense disorientation on wooden hulls (beat-031) and in prolonged Ash-Gorge glider flight, where she adapts via cheek-pressure and spar hum (beat-237).",
            "She holds a splitting half-inch mortar joint barefoot during the Great Convergence climax (beat-293).",
        ],
        partial_criteria="Identifies Mina's blindness, seismic sensing, and 18-to-20 aging without covering her boat-hull dulling, Ash-Gorge airborne adaptation, and Beat 293 plinth stabilization.",
        spans=[
            ("beat-014", "Mina pulls her bare palm off the stone"),
            ("beat-031", "Mina sitting tense beside the mast-step with her seismic clarity dulled"),
            ("beat-033", "Mina Stonehand's eighteenth birthday"),
            ("beat-212", "Celebrating Mina turning 20"),
            ("beat-237", "prolonged hours aloft rob Mina of all seismic ground"),
            ("beat-293", "hairline mortar joint snaps open half an inch"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q1",
        subcategory="renji_tideweaver_aging_cold_exposure_and_physical_endurance",
        prominence="major", temporal_band="full_arc",
        question="Trace Renji Tideweaver's aging (18 to 21) and his physical endurance across storm-deck salt exposure, underwater combat checks, and freezing winter river ice-breaking from Book 1 through Book 6 (beat-066, beat-084, beat-134, beat-157, beat-221, beat-268, beat-272).",
        gold_answer="Renji Tideweaver joins the expedition at age 18 in Kitebloom Y112 SA (beat-028, beat-050), turns 19 on 08 Doldrum Y112 SA (beat-066), turns 20 on 08 Doldrum Y113 SA (beat-157), and turns 21 on 08 Doldrum Y114 SA (beat-221, beat-299). During Starling's three-day Ember-Strait storm beating, Renji suffers salt-chapped, cold-bitten hands and bone-deep sea fatigue while wrestling a corroded bronze jib-shackle alongside Daria (beat-084). In the Basin Four sluice-tunnel ambush on 21 Kitebloom Y113 SA, he rolls his left shoulder cleanly after subduing Kuro's divers to confirm zero sprain (beat-134). Through Frostveil and Snowspire Y114 SA, he endures freezing coastal fog off Oyster-Back Channel (beat-268) and five brutal days parting thickening brash-ice up the eighty-five-league Silt-Pass canal without frostbite or permanent injury (beat-272), anchoring the northeast mist pillar cleanly during the Y115 Convergence (beat-292, beat-294).",
        key_facts=[
            "Renji ages from 18 (beat-050) to 19 on 08 Doldrum Y112 SA (beat-066), 20 in Y113 SA (beat-157), and 21 in Y114 SA (beat-221).",
            "He suffers salt-soaked cold exhaustion on Ember-Strait (beat-084), checks his left shoulder for zero sprain in Basin Four (beat-134), and endures freezing fog and brash-ice channeling up to Silt-Pass (beat-268, beat-272).",
            "He finishes the Y115 Convergence uninjured at age 21 (beat-294, beat-299).",
        ],
        partial_criteria="Notes Renji's 18-to-21 aging and storm/ice endurance without specifying his Beat 084 salt-shackle exhaustion, Beat 134 sprain check, or Beat 272 Silt-Pass ice-parting.",
        spans=[
            ("beat-066", "nineteenth birthday supper for Renji"),
            ("beat-084", "soaking wet to the elbows in cold flying sea-spray"),
            ("beat-134", "rolling his left shoulder easily to verify zero sprain"),
            ("beat-221", "Celebrating Renji Tideweaver turning 21"),
            ("beat-272", "floating brash-ice thickens against Starling"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q1",
        subcategory="daria_kilnspark_aging_forge_calluses_and_eclipse_eye_strain",
        prominence="major", temporal_band="full_arc",
        question="Trace Daria Kilnspark's aging (16 to 19), forge-hardened physical conditioning, and sensory/thermal exertion during the Y114 Solar-Annular Ash Eclipse and the Fifth Bell casting (beat-070, beat-111, beat-186, beat-247, beat-261, beat-264).",
        gold_answer="Daria Kilnspark enters the chronicle as a soot-stained 16-year-old runaway Slagbane apprentice on 10 Doldrum Y112 SA (beat-070, beat-091), turns 17 on 11 Frostveil Y112 SA (beat-111), turns 18 on 11 Frostveil Y113 SA (beat-186), and turns 19 on 11 Frostveil Y114 SA beside the uncovered Fifth Bell mold (beat-261). Carrying soot-calloused wrists from years at Hearth-Foundry hearths (beat-111), Daria endures cold Ember-Strait sea-spray repairing Starling's jib-shackle (beat-084) and pushes her visual focus to the limit during the four-minute Fire-Craft blackout of the 15 Siltfall Y114 SA Solar-Annular Ash Eclipse, shutting her left eye tight to peer through her father's cracked obsidian lens until razor-sharp twilight glare exposes the invisible superheated seam beneath Pier Nine (beat-247). She later sustains prolonged fine thermal control during the Cinderleaf storm pour (beat-260) and night-long lip-softening tests to shave the Fifth Bell burr cleanly (beat-264).",
        key_facts=[
            "Daria ages from 16 in Y112 SA (beat-091) to 17 on 11 Frostveil Y112 SA (beat-111), 18 in Y113 SA (beat-186), and 19 in Y114 SA (beat-261).",
            "During the 4-minute Ash-Eclipse Fire-Craft fade on 15 Siltfall Y114 SA, she strains her right eye through her cracked obsidian draft-lens to locate Pier Nine's superheated leak (beat-247).",
            "She endures a Cinderleaf gale smelt (beat-260) and overnight heat-softening intervals to tune the Fifth Bell cleanly (beat-264).",
        ],
        partial_criteria="Tracks Daria's 16-to-19 birthdays and thermal work without detailing the Beat 247 Ash-Eclipse optical strain or Beat 264 lip-tuning.",
        spans=[
            ("beat-111", "Daria Kilnspark's seventeenth birthday"),
            ("beat-186", "celebrate Daria Kilnspark turning eighteen"),
            ("beat-247", "narrows her left eye tightly shut and raises her father's cracked volcanic obsidian lens"),
            ("beat-261", "celebrating Daria Kilnspark turning nineteen"),
            ("beat-264", "spending half the night testing heat-softening intervals"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q1",
        subcategory="nadira_ashveil_vault_three_injuries_and_recovery",
        prominence="major", temporal_band="late",
        question="What specific physical injuries does Envoy Nadira Ashveil sustain during Master Kuro's Vault Three break-in on 15 Siltfall Y114 SA (beat-249), and how does her condition progress through her 26th birthday and the Y115 Conclave (beat-252, beat-292, beat-297)?",
        gold_answer="During the Ash-Eclipse afternoon on 15 Siltfall Y114 SA while Taro's team defends Pier Nine, Envoy Nadira Ashveil (then 25) and Clerk Kell physically bar the inner door of Directorate Vault Three until Kuro's sappers pry her elbows backward and Kuro forces the coffer with a crow-wedge (beat-249). Taro finds Nadira crouching beside the split coffer with one cheekbone bruised and dusted gray with limestone flour, one sleeve cuff scorched neatly, and two ribs broken in her steel-ribbed diplomatic fan (beat-249). Treated promptly without lasting internal injury, Nadira celebrates her 26th birthday by 19 Amberwind Y114 SA with a replacement steel-ribbed fan (beat-252), helps haul the six-foot Fifth Bell mold on Tea-Atoll (beat-262), and completes the Y115 winter glider ascent and Great Convergence in full health (beat-292, beat-297).",
        key_facts=[
            "On 15 Siltfall Y114 SA in Directorate Vault Three, Nadira suffers backward-pried elbows, a bruised limestone-dusted cheekbone, and a scorched sleeve cuff while defending the Ingot coffer (beat-249).",
            "She recovers fully by her 26th birthday (beat-252), assists with the Fifth Bell hoist (beat-262), and participates uninjured in the Y115 Convergence (beat-292, beat-297).",
        ],
        partial_criteria="Identifies Nadira being injured by Kuro in Vault Three without naming her pried elbows, bruised cheekbone, scorched cuff, and full recovery by beat-252.",
        spans=[
            ("beat-249", "one bruised cheekbone dusted gray with limestone flour, one sleeve scorched neatly at the cuff"),
            ("beat-249", "barred the inner vault slot until two sappers pried my elbows clean backward"),
            ("beat-252", "handed me my new steel-ribbed fan on my twenty-sixth birthday"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q1",
        subcategory="hina_galehelm_y106_fatal_crash_and_forensic_recovery",
        prominence="major", temporal_band="full_arc",
        question="What happened physiologically to Warden Yuna Galehelm's younger sister Hina Galehelm in Year 106 SA (beat-011, beat-113), and what physical recovery in Doldrum Y114 SA proves her death was caused by bronze resonance sabotage rather than weather (beat-219, beat-226, beat-227)?",
        gold_answer="In Year 106 SA -- six years before Book 1 -- Warden Yuna's younger sister Hina Galehelm flew ochre-silk marked patrol runs when an unlogged granite-chimney wind-shear shattered her cedar wing-frame and killed her, leaving only her cracked spar and frayed ochre flight-scarf recovered by Cloud-Spire (beat-011, beat-113). Yuna spent six years blaming unseen lowland merchants while sealing the Y106 shear-gust log (beat-219, beat-227). On 14 Doldrum Y114 SA, after unsealing Hina's blue-waxed cylinder on the western cliff promontory (beat-226), Mina climbs along East-Spire's juniper ledge and extracts two corroded high-tin bronze flakes buried inside the cliff wall beside Hina's crash corridor, proving a concealed acoustic bolt triggered the lethal Y106 shear-eddy (beat-227).",
        key_facts=[
            "Hina Galehelm died permanently in Year 106 SA when a granite-chimney shear-gust shattered her wing-spar, leaving her frayed ochre silk flight-scarf to Yuna (beat-011, beat-113).",
            "On 14 Doldrum Y114 SA, after opening the sealed Y106 blue-waxed cylinder (beat-226), Mina digs two corroded high-tin bronze flakes out of the East-Spire cliff wall, proving sabotage killed Hina (beat-227).",
        ],
        partial_criteria="States Hina died in a Y106 glider crash and was Yuna's sister without citing the corroded bronze flakes recovered by Mina in beat-227.",
        spans=[
            ("beat-011", "brought Hina's cracked spar up from the granite chimneys in Year One Hundred and Six"),
            ("beat-226", "western cliff promontory"),
            ("beat-227", "bolt that killed my sister sat buried in our own cliff wall"),
            ("beat-227", "two corroded bronze flakes from Mina's cliff pocket"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_192", category="Q1",
        subcategory="old_joren_kilnspark_fatal_pit_three_betrayal",
        prominence="major", temporal_band="mid",
        question="What happened to Daria Kilnspark's father, Master-Wright Joren Kilnspark, and how do physical and documentary proofs across Books 2 through 6 establish his permanent death and posthumous vindication (beat-071, beat-079, beat-250, beat-261, beat-297)?",
        gold_answer="Retired Crucible-Bay master-wright Joren Kilnspark, a generous craftsman who once repaired potter Halen Claywheel's glaze-kiln free of charge (beat-079), died permanently in Pit Three after refusing Master Kuro Slagbane's illicit high-tin alloy orders, leaving his orphaned daughter Daria with only his cracked volcanic obsidian draft-lens and his concealed Pit Three scrap ledger (beat-070, beat-071, beat-247). Throughout Books 2 to 4, Slagbane wardens slandered Joren's memory and docked his daughter's apprentice stipend (beat-077, beat-250). Following Daria's Ash-Eclipse heroism, Guild-Director Orion and the faithful Directorate purge Kuro's record, posthumously restore Joren Kilnspark's master-wright guild seal onto Crucible-Bay's Directorate roll by 11 Frostveil Y114 SA (beat-250, beat-261), and compel Kuro's public restitution at the Y115 Conclave (beat-297).",
        key_facts=[
            "Daria's father, Master-Wright Joren Kilnspark, died permanently before Book 2 after Master Kuro locked Pit Three, leaving Daria his cracked obsidian draft-lens (beat-071, beat-079, beat-247).",
            "Guild-Director Orion clears Joren's name after the Ash Eclipse (beat-250) and restores his master-wright guild seal onto Crucible-Bay's Directorate roll (beat-261).",
        ],
        partial_criteria="Identifies Joren Kilnspark as Daria's deceased father without mentioning his obsidian lens heirloom or the formal restoration of his master-wright seal in beat-261.",
        spans=[
            ("beat-071", "about the cracked obsidian prism"),
            ("beat-079", "Old Joren Kilnspark patched my cracked glaze-kiln twice"),
            ("beat-250", "twenty young smiths spent two lonely years whispering her father's name"),
            ("beat-261", "your father's restored master-wright guild seal from Crucible-Bay's Directorate roll"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_192", category="Q1",
        subcategory="cloud_spire_pilot_nori_crash_rescue_and_recovery",
        prominence="major", temporal_band="mid",
        question="Trace Cloud-Spire scout pilot Nori's physiological ordeal after crashing into Cinder-Shoal Cove on 11 Frostveil Y112 SA (beat-112) through his awakening, thermal/splint care, and solo flight return from Tern-Spire (beat-113, beat-114, beat-115).",
        gold_answer="During the sudden Frostveil squall on 11 Frostveil Y112 SA, a Cloud-Spire scout glider snaps its port bamboo wing-spar above Cinder-Shoal Cove and plunges into freezing harbor surf (beat-112). Taro reaches the tangled cockpit first, cuts the soaked chest-buckle with his pocket clasp-knife, and hauls the bruised, half-drowned pilot -- Nori -- out of cold water before carrying him to dry wool beside Bren's hearth (beat-112). Nori wakes fever-free at First Bell on 12 Frostveil wearing an ochre gauntlet-knot honoring Hina (beat-113). Over 13 Frostveil, Taro splices Nori's snapped spar via Tomas's scarf-joinery while Daria reshapes his crushed ferrule and warms river-stones for his chilled limbs (beat-114), enabling Nori to launch healthy from Tern-Spire Sea-Stack on 15 Frostveil Y112 SA (beat-115).",
        key_facts=[
            "Pilot Nori crashes into cold Frostveil surf off Cinder-Shoal on 11 Frostveil Y112 SA when a squall snaps his port spar, and Taro cuts him free (beat-112).",
            "He wakes fever-free on 12 Frostveil (beat-113), receives warm river-stone comfort while his spar and ferrule are repaired (beat-114), and flies safely north from Tern-Spire on 15 Frostveil (beat-115).",
        ],
        partial_criteria="Mentions Nori's crash and rescue on Tea-Atoll without noting his fever-free waking, ochre gauntlet-knot, or 15 Frostveil Tern-Spire launch.",
        spans=[
            ("beat-112", "soaked leather chest-buckle"),
            ("beat-113", "rescued Cloud-Spire pilot wakes fever-free beside our hearth"),
            ("beat-114", "reshape Nori's crushed brass ferrule"),
            ("beat-115", "putting Nori within a single"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_192", category="Q1",
        subcategory="saboteur_garret_ash_oar_stall_and_net_capture",
        prominence="major", temporal_band="late",
        question="How is saboteur Garret Ash-Oar incapacitated without physical injury during the High-Pinion Wind-Harp raid on 08-09 Doldrum Y114 SA (beat-223, beat-224), and what physical evidence links him to Crucible-Bay (beat-225)?",
        gold_answer="After slicing High-Pinion's outer Wind-Harp tension strand and hurling flare-sparks at Nightwatch Bell on 08 Doldrum Y114 SA (beat-222, beat-223), saboteur Garret Ash-Oar launches into pre-dawn canyon shear where his damaged glider stalls toward limestone cliffs (beat-224). Taro dives after him, orders him to unbuckle his heavy lead ballast pouch, and weaves an ascending wind-spiral cushion so both gliders skid onto High-Pinion's hemp safety net-deck without snapping a single bone (beat-224). Unharmed in body, Garret Ash-Oar is shackled cleanly and yields his Slagbane-stamped bronze tuning-key, which Mina confirms rings at eighty-eighteen-two high-tin bronze before the Council of Thermals (beat-224, beat-225).",
        key_facts=[
            "During pre-dawn canyon shear on 09 Doldrum Y114 SA, Taro instructs the stalling saboteur to drop his lead ballast pouch and cushions him into High-Pinion's hemp net-deck with zero broken bones (beat-224).",
            "Captured alive and unharmed, Garret Ash-Oar carries a Slagbane-stamped bronze tuning-key tested before the Council of Thermals (beat-224, beat-225).",
        ],
        partial_criteria="Notes Taro saved the saboteur with a safety net without citing the jettisoned lead ballast pouch, zero bone fractures, or his Slagbane bronze key.",
        spans=[
            ("beat-223", "slices the outer tension strand and hurls flare-sparks"),
            ("beat-224", "unbuckles his heavy lead ballast pouch"),
            ("beat-224", "skid cleanly across hemp mesh without snapping a single bone"),
            ("beat-225", "Slagbane-stamped bronze tuning-key"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_192", category="Q1",
        subcategory="divers_korak_and_vesh_capture_without_lethality",
        prominence="major", temporal_band="mid",
        question="Contrast the physical outcomes for Crucible-Bay divers Korak (beat-134, beat-135) and Vesh (beat-143, beat-145) during Reedhaven's Lock-Basin Four operations.",
        gold_answer="On 21 Kitebloom Y113 SA inside Basin Four's southwest sluice-tunnel, two of Kuro's hidden divers ambush Taro's party underwater; Renji pins one diver -- Korak -- with pressurized water ribbons without breaking bones, leaving Korak intact and uninjured for interrogation by Chancellor Meilin and Envoy Nadira on 28 Kitebloom (beat-134, beat-135). Seventeen days later during the 15 Suncrest Y113 SA Minor Lunar-Tide Eclipse, master saboteur Diver Vesh strikes a submerged bronze chime-fork on Heron-Bar outer breakwater to drive Basin Four toward collapse (beat-143), until Mina drives her chisel into the central collar wedge and shears the high-tin ring clean, stopping Vesh's harmonic weapon and securing him alive without lethal force (beat-145).",
        key_facts=[
            "Diver Korak is subdued non-lethally in Basin Four's southwest sluice-tunnel on 21 Kitebloom Y113 SA and questioned unharmed on 28 Kitebloom (beat-134, beat-135).",
            "During the 15 Suncrest Y113 SA Lunar-Tide Eclipse, Diver Vesh triggers the submerged chime-fork on Heron-Bar before Mina shears the central collar wedge to neutralize his sabotage (beat-143, beat-145).",
        ],
        partial_criteria="Distinguishes Korak's tunnel capture from Vesh's eclipse breakwater strike without noting the specific dates or non-lethal containment.",
        spans=[
            ("beat-134", "Two of Kuro's hidden divers ambush"),
            ("beat-135", "after questioning Diver Korak"),
            ("beat-143", "Diver Vesh strikes his master bronze chime-fork"),
            ("beat-145", "drives her chisel into the central collar wedge"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_192", category="Q1",
        subcategory="bren_emberpalm_barehanded_thermal_mastery_and_aging",
        prominence="major", temporal_band="full_arc",
        question="Trace Master Bren Emberpalm's aging (63 to 65) and how his bare-handed thermal physiology contrasts with standard Hearth-Foundry protection from Book 2 through Book 6 (beat-087, beat-096, beat-236, beat-260, beat-264).",
        gold_answer="Master Bren Emberpalm appears on Neutral Tea-Atoll at age 63 in Siltfall Y112 SA (beat-096), reaches 65 on 30 Doldrum Y114 SA -- quietly toasted by Taro's quartet before their Ash-Gorge launch (beat-236) -- and remains vigorous through Frostveil Y114 SA (beat-265). Unlike Daria, who relies on scorched leather gauntlets at the forge (beat-087), Bren folds boiling grease-flares and moderates molten kiln heat wholly bare-handed without burns or wasted breath by curving a flame's own heat-spine inward (beat-087), enabling him to guide the Fifth Bell's storm-gale bronze pour at age 65 with steady unblistered control (beat-260, beat-264).",
        key_facts=[
            "Master Bren ages from 63 in Y112 SA (beat-096) to 65 on 30 Doldrum Y114 SA (beat-236).",
            "Whereas Daria wears scorched leather gauntlets, Bren folds live grease-flares bare-handed with zero burns (beat-087) and leads the Fifth Bell bronze pour cleanly (beat-260).",
        ],
        partial_criteria="Notes Bren's bare-handed flame control and advanced age without citing his 63-to-65 age milestones or contrast with Daria's leather gauntlets.",
        spans=[
            ("beat-087", "both scorched leather gauntlets hanging forgotten"),
            ("beat-087", "Ordinary camellia farmers don't fold grease-flares bare-handed"),
            ("beat-096", "sixty-three-year-old MASTER BREN EMBERPALM"),
            ("beat-236", "sixty-five-year-old mentor's Thirtieth Doldrum birthday"),
            ("beat-260", "molten four-republic bronze hits flawless pouring pitch"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_192", category="Q1",
        subcategory="kuro_slagbane_smelter_scars_disarming_and_surrender",
        prominence="major", temporal_band="full_arc",
        question="Trace Chief Bell-Master Kuro Slagbane's physical presentation, his injury-free non-lethal defeat in the Master Belfry on 15 Galewake Y115 SA (beat-292, beat-293), and his physical posture at the Conclave (beat-297).",
        gold_answer="Chief Bell-Master Kuro Slagbane (48 in Y115 SA) carries decades of furnace experience in his weathered, smelter-scarred hands while masking fierce pride behind cool scholarly poise (beat-064, beat-292, beat-297). During the Great Convergence battle on 15 Galewake Y115 SA, Kuro unleashes blistering thermal-acoustic whips and attempts to jam the stolen Hearth Keystone Ingot solo into the Astrolabe collar; Daria draws the white-hot thermal edge off his whip without burning either fighter, Renji snuffs his pressurized nozzles in cold mist, and Taro locks the Third Detent as four craft-teams ring the Fifth Bell cleanly (beat-292, beat-293, beat-294). Defeated without broken bones or lethal wounds, Kuro sits unshackled without wrist-irons before the Four-Republic Conclave on 18 Galewake Y115 SA, folding his smelter-scarred hands atop the oak table to surrender his hidden holdings (beat-297).",
        key_facts=[
            "Master Kuro Slagbane (48) bears weathered smelter-scarred hands and wields thermal-acoustic whips during the Zenith Bell clash (beat-292, beat-297).",
            "Daria and Renji disarm his thermal nozzles non-lethally (beat-292), and on 18 Galewake Y115 SA he sits unchained without wrist-irons to confess before the Conclave (beat-297).",
        ],
        partial_criteria="Describes Kuro's defeat at Zenith Bell and Conclave surrender without noting his smelter-scarred hands, Daria/Renji's non-lethal disarming, or absence of wrist-irons.",
        spans=[
            ("beat-292", "MASTER KURO SLAGBANE (48) snaps his bronze tuning-fork"),
            ("beat-292", "Cooling water-mist snuffs Kuro's pressurized nozzles"),
            ("beat-297", "seated quietly without wrist-irons at the foot of the broad oak table"),
            ("beat-297", "weathered smelter-scarred hands atop the oak table"),
        ],
    ))

    # --- core_96: 6 marginal ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_96", category="Q1",
        subcategory="taro_scraped_left_palm_gondola_rescue",
        prominence="marginal", temporal_band="early",
        question="What minor hand injury does Taro Windward sustain during the Supply Gondola downdraft rescue on 05 Galewake Y112 SA (beat-004), and how is it treated?",
        gold_answer="While banking an Air-Craft helical cushion to lift the falling supply gondola flush with Nimbus-Crown's timber pier and rolling across his right shoulder beside the capstan, Taro scrapes his left palm raw on limestone grit and bruises his ribs against the iron corner-post (beat-004). Brother Jiro immediately unwinds a clean linen strip from his tool-pouch and wraps Taro's scraped left palm in practiced knots before Taro clears his mild Resonance Strain with ginger tea (beat-004, beat-005).",
        key_facts=[
            "Saving Novice Kip and the supply gondola on 05 Galewake Y112 SA, Taro scrapes his left palm raw on limestone grit and aches along his ribs (beat-004).",
            "Brother Jiro dresses Taro's scraped left palm with a clean linen strip from his tool-pouch (beat-004).",
        ],
        partial_criteria="Notes Taro hurt his hand during the gondola rescue without specifying his scraped left palm on limestone grit and Jiro's linen wrapping.",
        spans=[
            ("beat-004", "left palm scraped raw by limestone grit"),
            ("beat-004", "wraps Taro's scraped left palm with brisk, practiced knots"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_96", category="Q1",
        subcategory="apprentices_kel_and_nori_shaft_nine_pinned_boot",
        prominence="marginal", temporal_band="early",
        question="What specific physical danger and entrapment befall quarry apprentices Kel (15) and Nori (14) inside Shaft Nine's East Drift on 28 Galewake Y112 SA (beat-025)?",
        gold_answer="When a premature metallic harmonic pulse fractures the grey shale ceiling-shelf inside Shaft Nine's East Drift, the seasoned oak prop snaps sideways, trapping fourteen-year-old Apprentice Nori's boot underneath the fallen beam while choking rock-dust blinds and suffocates both Nori and fifteen-year-old Apprentice Kel (beat-025). Taro channels cool mountain air down from the timber vent to clear their lungs while Mina guides the stone haul, freeing Nori's pinned boot and clearing both boys alive (beat-025).",
        key_facts=[
            "On 28 Galewake Y112 SA, a snapped oak prop traps 14-year-old Apprentice Nori's boot while thick grey rock-dust chokes both Nori and 15-year-old Kel (beat-025).",
            "Taro vents fresh air to restore Nori's breathing and frees his pinned boot alongside Mina without lasting injury (beat-025).",
        ],
        partial_criteria="Identifies Kel and Nori trapped by a rockfall in Shaft Nine without noting Nori's pinned boot and choking dust cleared by Taro's air-pocket.",
        spans=[
            ("beat-025", "KEL (15), freckled and wiry in heavy leather knee-pads, and NORI (14)"),
            ("beat-025", "Nori's boot is pinned under the oak prop"),
            ("beat-025", "can't breathe -- the dust"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_96", category="Q1",
        subcategory="canal_divers_inner_ear_resonance_symptoms",
        prominence="marginal", temporal_band="early",
        question="What specific physiological symptoms do River-Canton canal-divers exhibit near Lock-Gate Two and Willow-Weir in Kitebloom Y112 SA (beat-028, beat-031), and why does Renji rule out marsh-fever?",
        gold_answer="Canal-divers emerging from Lock-Gate Two and Willow-Weir's submerged sluices appear pale-cheeked and press two fingers behind their jaw-hinge to ease throbbing inner-ear pressure, yet maintain cool, fever-free brows (beat-028, beat-031). Observing a stricken diver on the Willow-Weir basket, Renji points out to Taro and Mina that a fever-free forehead rules out marsh-fever and identifies the ailment as acoustic Resonance Strain caused by hidden submerged bronze resonators (beat-031, beat-039).",
        key_facts=[
            "Canal-divers show pale cheeks and press behind their jaw-hinge for inner-ear pressure while remaining cool and fever-free (beat-028, beat-031).",
            "Renji distinguishes those symptoms from marsh-fever, confirming Resonance Strain from submerged acoustic tampering (beat-031).",
        ],
        partial_criteria="Mentions divers had inner-ear pain mistaken for fever without citing the jaw-hinge pressure cue and cool fever-free brow.",
        spans=[
            ("beat-028", "Inner-ear hum on your canal-divers? Like Resonance Strain?"),
            ("beat-031", "pale cheeks, cool fever-free brow, pressing two fingers behind his jaw-hinge"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_96", category="Q1",
        subcategory="old_garren_crippled_knees_pier_nine",
        prominence="marginal", temporal_band="mid",
        question="What chronic joint ailment forced retired Pier Nine crane-rigger Old Garren out of heavy dock work in Year 110 SA (beat-066, beat-067)?",
        gold_answer="Old Garren operated Pier Nine's heavy iron-and-oak derrick in Crucible-Bay for thirty-two years until his knees gave out in Year 110 SA, forcing his retirement to the south sail-loft (beat-066). Though physically unable to haul cargo cranes afterward, Garren preserved his private grease-smudged hoist counterweight-slips, which he shares with Taro's team after four weeks of ginger-ale visits, exposing Kuro's fourteen-hundred-pound unregistered bronze shipments (beat-066, beat-067).",
        key_facts=[
            "After 32 years on Pier Nine's iron-and-oak derrick, Old Garren retired in Year 110 SA when his knees gave out (beat-066).",
            "From the south sail-loft, he passes his counterweight-slips to Taro's group, proving 1,400-pound bronze shipments left Pier Nine (beat-066, beat-067).",
        ],
        partial_criteria="Notes Old Garren was a retired rigger who gave Taro hoist slips without mentioning his 32-year service and Y110 knee breakdown.",
        spans=[
            ("beat-066", "Worked Pier Nine's big iron-and-oak derrick for thirty-two years before his knees gave out in Year One Hundred and Ten"),
            ("beat-067", "Old Garren's Pier Nine counterweight-slips"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_96", category="Q1",
        subcategory="sana_mistbrook_aging_and_blind_cousin_precedent",
        prominence="marginal", temporal_band="full_arc",
        question="Trace Healer Sana Mistbrook's aging (60 to 62) and how her late blind cousin's physical precedent directly supports Mina Stonehand's instrumentation (beat-036, beat-037, beat-136, beat-212).",
        gold_answer="Healer Sana Mistbrook turns 60 on 21 Raincrest Y112 SA (beat-036), reaches 61 on 21 Raincrest Y113 SA (beat-136), and turns 62 on 21 Raincrest Y114 SA -- one day before Mina's 20th birthday (beat-212). Drawing on thirty years of watching her late blind cousin run River-Canton's south canal-gauge station as a blind reed-basket weaver, Sana keeps tactile knotted-cord thermal logs in her Floating Mist-Clinic and places them directly into Mina's hands on 25 Raincrest Y112 SA (beat-037).",
        key_facts=[
            "Healer Sana ages from 60 on 21 Raincrest Y112 SA (beat-036) to 61 (beat-136) and 62 on 21 Raincrest Y114 SA (beat-212).",
            "Having learned from her late blind cousin who ran the south canal-gauge station for 30 years, Sana supplies Mina with tactile knotted-cord pulse charts (beat-037).",
        ],
        partial_criteria="Mentions Sana's tactile cords or birthday age without connecting her blind cousin's 30-year gauge career and her 60-to-62 aging.",
        spans=[
            ("beat-036", "not even a two-copper reed-card on my sixtieth birthday four days back"),
            ("beat-037", "late cousin was a blind reed-basket weaver who ran our south canal-gauge station for thirty years"),
            ("beat-136", "Healer Sana Mistbrook's sixty-first birthday"),
            ("beat-212", "Healer Sana's 62nd birthday yesterday"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_96", category="Q1",
        subcategory="clerks_darin_and_pell_shaft_nine_shale_slide",
        prominence="marginal", temporal_band="late",
        question="What physical peril do Quarry-Senate clerks Darin and Pell survive in Shaft Nine's lower south cross-cut on 10 Cinderleaf Y113 SA (beat-184)?",
        gold_answer="During the thirty-day tremor peak on 10 Cinderleaf Y113 SA, two bribed scree-carters trip the lower south cross-cut wedges to bury Daria's ledger and trap Senate clerks Darin and Pell behind cascading shale and spilled lamp flames (beat-184). Darin and Pell press flat beside the solid north rib as Mina holds the chimney arch, Daria suppresses the lamp fire, Renji knocks dust out of the air with water-mist, and Taro clears an air pocket so both clerks survive uncrushed (beat-184).",
        key_facts=[
            "On 10 Cinderleaf Y113 SA, two bribed carters collapse wedges in Shaft Nine's south cross-cut, trapping Senate clerks Darin and Pell with falling shale and spilled lamp fire (beat-184).",
            "Taro's four-element rescue shields both clerks beside the north rib with zero fatalities (beat-184).",
        ],
        partial_criteria="Notes Darin and Pell were trapped in a Shaft Nine collapse without naming the bribed carters, spilled lamp flame, or coordinated four-craft rescue.",
        spans=[
            ("beat-184", "trap Senate clerks Darin and Pell"),
            ("beat-184", "Darin! Pell! Stay flat beside the solid north rib"),
        ],
    ))

    # --- core_192: 6 marginal ---
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q1",
        subcategory="pilot_toma_east_spire_shear_and_clinic_care",
        prominence="marginal", temporal_band="late",
        question="What happens to Cloud-Spire patrol pilot Toma during the 14 Doldrum Y114 SA eddy incident above Red-Cedar Notch, and what post-rescue care does he receive (beat-227)?",
        gold_answer="While Taro and Warden Yuna inspect the East-Spire fault line on 14 Doldrum Y114 SA, a sudden thirty-day canyon eddy tilts pilot Toma's single-seat cedar patrol glider violently nose-down along the exact corridor where Hina perished (beat-227). Taro and Yuna fly twin rescue lines to stabilize Toma's craft cleanly onto the shelf, and Renji walks shaken pilot Toma to High-Pinion's bunkhouse clinic for dry wool and warm broth (beat-227).",
        key_facts=[
            "Pilot Toma's single-seat patrol glider pitches nose-down inside a canyon eddy above East-Spire on 14 Doldrum Y114 SA (beat-227).",
            "Taro and Yuna guide Toma down safely, and Renji escorts him to the bunkhouse clinic for dry wool and warm broth (beat-227).",
        ],
        partial_criteria="Identifies Toma being saved by Taro and Yuna without noting his canyon eddy stall or Renji's dry-wool and broth clinic care.",
        spans=[
            ("beat-227", "single-seat cedar patrol glider tilts violently nose-down"),
            ("beat-227", "Walk Toma down to the bunkhouse clinic for dry wool and warm broth"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q1",
        subcategory="falcon_storm_wing_exhaustion_without_sprain",
        prominence="marginal", temporal_band="late",
        question="What is the exact physical diagnosis of Senior Warden Orin's courier peregrine Storm-Wing upon reaching Crucible-Bay on 20 Amberwind Y114 SA (beat-253)?",
        gold_answer="After flying two hundred and sixty leagues southward in under three days through early ridge sleet and freezing headwinds from Nimbus-Crown, courier falcon Storm-Wing collapses exhausted onto Warden Yuna's gauntlet at Pier Four on 20 Amberwind Y114 SA (beat-253). Taro and Renji inspect the bird carefully and confirm Storm-Wing suffered zero wing sprain -- solely acute flight exhaustion and chill -- reviving him swiftly with warm minced broth rations (beat-253).",
        key_facts=[
            "Storm-Wing flies 260 leagues from Senior Warden Orin's northern tower in under three days through freezing sleet (beat-253).",
            "Taro confirms zero wing sprain, diagnosing pure freezing-headwind exhaustion treated with warm minced broth (beat-253).",
        ],
        partial_criteria="Notes Storm-Wing arrived exhausted from Nimbus-Crown without giving the 260-league distance, absence of wing sprain, and broth revival.",
        spans=[
            ("beat-253", "two hundred and sixty leagues flown in under three days through early ridge sleet"),
            ("beat-253", "no wing sprain, strictly three days of freezing headwinds"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q1",
        subcategory="crucible_bay_fitters_chilled_helplessness_during_ash_eclipse",
        prominence="marginal", temporal_band="late",
        question="How does the four-minute Solar-Annular Ash Eclipse blackout physically affect Guild-Director Orion's six seasoned furnace-fitters on Pier Nine (beat-247)?",
        gold_answer="When total solar-annular alignment extinguishes ambient Fire-Craft across Crucible-Bay for four critical minutes on 15 Siltfall Y114 SA, Orion's six seasoned furnace-fitters crouch helplessly along Pier Nine's cold basalt coping over chilled ash-wood pinch-bars, unable to conjure spark or sense the invisible thermal fracture beneath the quay until Daria spots it through her cracked obsidian lens (beat-247).",
        key_facts=[
            "During the 4-minute Ash-Eclipse blackout on 15 Siltfall Y114 SA, all Fire-Craft drops cold across Crucible-Bay (beat-247).",
            "Orion's six seasoned furnace-fitters crouch blind and powerless over cold pinch-bars while Daria uses optical refraction to guide the team (beat-247).",
        ],
        partial_criteria="Notes Fire-Craft stopped working during the eclipse without specifying Orion's six furnace-fitters crouching powerless over cold pinch-bars on Pier Nine.",
        spans=[
            ("beat-247", "six seasoned furnace-fitters crouch helplessly over their cold ash-wood pinch-bars"),
            ("beat-247", "Without flame or"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q1",
        subcategory="taro_and_mina_two_day_cold_flight_to_lark_ledge",
        prominence="marginal", temporal_band="early",
        question="What physical strain do Taro Windward and blind Mina Stonehand endure during their two-day flight from High-Pinion's cistern shelf to Lark-Ledge on a cracked wing-rib (beat-013, beat-015, beat-016)?",
        gold_answer="After Warden Yuna's crosswind-snare cracks Taro's starboard glider wing-rib on 10 Galewake Y112 SA (beat-013) and Taro hides through Chimeday in High-Pinion's damp cistern vaults before launching off the cliff shelf with Mina on 12 Galewake (beat-015), the two travel two full days on a splinted wing (beat-016). Mina rides strapped tightly in a braided hemp chest-loop behind Taro's shoulders with her heels tucked clear of his ankles, rigid in rushing cold altitude wind without solid ground beneath her feet until landing cleanly on Lark-Ledge's granite apron (beat-016).",
        key_facts=[
            "Yuna's snare cracks Taro's starboard glider rib on 10 Galewake Y112 SA (beat-013), forcing a 2-day low-altitude flight on a waxed hemp splint (beat-016).",
            "Blind Mina hangs silent and rigid in a hemp chest-loop behind Taro's shoulders in rushing cold wind until touching down on Lark-Ledge granite (beat-016).",
        ],
        partial_criteria="Mentions the damaged wing flight to Lark-Ledge without detailing the Chimeday cistern hiding, Mina's chest-loop posture, or the splinted starboard rib.",
        spans=[
            ("beat-013", "Cornered on the South Basalt Abutment with a cracked starboard rib"),
            ("beat-016", "Mina hangs silent and rigid, heels tucked clear of his ankles"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q1",
        subcategory="lantern_pier_dock_ruffians_non_lethal_subdual",
        prominence="marginal", temporal_band="early",
        question="How are the four masked dock-ruffians physically incapacitated during the 23 Raincrest Y112 SA Lantern-Pier ambush without lethal bloodshed (beat-034)?",
        gold_answer="When four masked ruffians dart from an alley-skiff on Silk-Weaver Canal Promenade to wrench Taro's sky-chart satchel off his shoulder while ignoring his coin-pouch, Renji whips two pressurized arcs of canal water around the lead grabber's wrist and boots while Taro sweeps a non-lethal Air-Craft draft and Mina locks their ankles by foot-rhythm (beat-034). Left soaked, bruised, and spluttering on the cedar pier without grave wounds, one attacker drops the oiled-canvas smelter crate-tag linking them to Crucible-Bay (beat-034, beat-035).",
        key_facts=[
            "On 23 Raincrest Y112 SA, four masked dock-ruffians target Taro's sky-chart satchel rather than his coin-pouch (beat-034).",
            "Renji, Taro, and Mina subdue them non-lethally with canal-water whips, air-drafts, and foot-trips, recovering an oiled-canvas crate-tag (beat-034, beat-035).",
        ],
        partial_criteria="Notes the satchel ambush was repelled without describing Renji's water-whips and the non-lethal recovery of the smelter crate-tag.",
        spans=[
            ("beat-034", "grabbing straight for Taro's satchel strap -- ignoring his coin-pouch completely"),
            ("beat-034", "draws up two gleaming, whip-crisp arcs of pressurized canal water"),
            ("beat-035", "captured oiled-canvas crate-tag"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q1",
        subcategory="reedhaven_orphanage_children_winter_coughs_to_warmth",
        prominence="marginal", temporal_band="full_arc",
        question="What physical hardship do the children at Reedhaven's dockside orphanage suffer during winter storms prior to Y114 SA (beat-066, beat-271), and how does Captain Haru Saltwake alleviate it?",
        gold_answer="Two winters before Snowspire Y114 SA, after Basalt-Terrace border friction doubled canal timber prices, half the roof-shingles on Reedhaven's dockside orphanage off Pilgrim Raft blew loose, leaking cold winter rain onto sixteen straw pallets and leaving half the orphans coughing through Bellwatch (beat-066, beat-271). To pay for shingle cedar and dry bedding, Captain Haru accepted a silent Pier Nine cargo run for unmarked silver and repeatedly slipped his charter earnings into the orphanage's blue box (beat-032, beat-066, beat-150), later supplemented by full Ash-Sovereign Circle restitution at the Y115 Conclave (beat-297).",
        key_facts=[
            "Doubled timber prices left half the orphanage roof-shingles missing, soaking sixteen straw pallets and making half the children cough through Bellwatch (beat-066, beat-271).",
            "Haru secretly funded roof repairs via the blue orphanage box (beat-032, beat-066) before the Y115 Conclave ordered full restitution (beat-297).",
        ],
        partial_criteria="Notes Haru gave money to the dockside orphanage without mentioning the missing shingles, sixteen soaked straw pallets, and coughing children.",
        spans=[
            ("beat-066", "Half the roof-shingles on the dockside orphanage down off Pilgrim Raft"),
            ("beat-271", "roof leaked cold rain onto sixteen straw pallets while half our kids coughed"),
        ],
    ))
    return items


def build_q2(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q2",
        subcategory="year_eighty_two_isobar_chart_and_kenzo_companion_roll",
        temporal_band="full_arc",
        question="Trace the custody, hidden double-strike tampering, and multi-republic forensic comparison of Abbot Soren's Year Eighty-Two (Y082) Silk Isobar Chart Roll from Book 1 through Book 5 (beat-002, beat-010, beat-011, beat-067, beat-162, beat-217).",
        gold_answer="On 04 Galewake Y112 SA inside Nimbus-Crown's Astrolabe Rotunda, Abbot Soren withdraws the cedar-cased Year Eighty-Two isobar roll and shows Taro a suspicious dark overlap where a double-strike seal disguises a sharp mid-winter kink in the pressure arc (beat-002). Taro carries the chart to High-Pinion on 08 Galewake, lays it beside Archivist Kenzo Plume's unscraped Wind-Harp companion ledger proving Y082 suffered a sudden shear-bend (beat-010), and seals Kenzo's archived Y082 roll inside his waterproof leather scroll-tube (beat-011). In Doldrum Y112 SA, Taro aligns the Y082 chart beside Old Garren's Pier Nine counterweight-slips to reveal the 30-day tampering cycle (beat-067). Returned to Nimbus-Crown in Y113 SA (beat-162), Soren's smudged Y082 roll is finally presented alongside Kenzo's clean companion roll and Daria's alloy slips before High-Pinion's Council of Thermals on 06 Suncrest Y114 SA to prove 32 years of artificial resonance drift (beat-217).",
        key_facts=[
            "Abbot Soren reveals the double-strike smudge disguising a sharp Y082 mid-winter curve in beat-002 and entrusts the roll to Taro.",
            "Taro compares it with Archivist Kenzo's unscraped High-Pinion ledger (beat-010, beat-011) and Old Garren's Pier Nine counterweight-slips (beat-067).",
            "Both Y082 companion rolls are laid jointly before the Council of Thermals on 06 Suncrest Y114 SA to prove 32 years of engineered shear (beat-217).",
        ],
        partial_criteria="Mentions Soren's Y082 chart being checked by Kenzo without noting the double-strike smudge, the Pier Nine counterweight comparison, or the beat-217 Council proof.",
        spans=[
            ("beat-002", "dark overlap of the double-strike stamp"),
            ("beat-010", "lay my Y112 silk chart roll beside Cloud-Spire's wind-harp ledgers"),
            ("beat-011", "pack his archived Year Eighty-Two isobar roll carefully inside my waterproof leather scroll-tube"),
            ("beat-067", "Abbot Soren's Year Eighty-Two sky-chart roll"),
            ("beat-217", "align Soren's smudged Y082 chart beside Kenzo's logs"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q2",
        subcategory="master_wind_astrolabe_third_detent_mechanism",
        temporal_band="full_arc",
        question="Trace the diagnostic discovery, architectural decoding, and climax operation of Nimbus-Crown's Master Wind-Astrolabe and its sticking Third Southeast Detent across Books 1, 2, 4, and 6 (beat-002, beat-098, beat-162, beat-282, beat-293, beat-294).",
        gold_answer="At the opening of Book 1 on 04 Galewake Y112 SA, Nimbus-Crown's nine-foot Master Wind-Astrolabe hangs stubborn on its third southeast brass detent, which Abbot Soren attributes to seasonal frost or salt wear (beat-002). On Tea-Atoll in Y112 SA, Master Bren examines Taro's Rotunda sketches and warns that a sticking third detent points to an unlogged coupling (beat-098). Unlocking the Astrolabe pedestal on 18 Doldrum Y113 SA, Taro and Daria discover hidden brass bevel-gears inside the third southeast slot (beat-162). In Bellwatch Y114 SA, Brother Jiro smuggles out a mulberry-tissue charcoal rubbing of the lower ring (beat-281), allowing Mina, Daria, and Taro to map its exact 45-tooth main wheel, 27-tooth idler, and 15-tooth vertical drop-spindle connecting straight into the Fifth Bell's hollow limestone plinth (beat-282). During the 15 Galewake Y115 SA Convergence, Taro slams the wheel past the 45-degree leaf-spring onto Notch Three and eases it back into harmonic alignment as all four Keystones seat (beat-293, beat-294).",
        key_facts=[
            "The Master Wind-Astrolabe's sticking third southeast detent (beat-002) conceals unlogged brass bevel-gears discovered on 18 Doldrum Y113 SA (beat-162).",
            "Brother Jiro's charcoal rubbing (beat-281) lets Daria and Mina measure its 45-27-15 tooth gear train leading into the Fifth Bell's hollow plinth (beat-282).",
            "Taro forces the 45-degree spring catch onto Notch Three and eases it into harmonic lock during the Zenith Bell climax (beat-293, beat-294).",
        ],
        partial_criteria="Identifies the Third Detent as containing hidden gears activated in beat-293 without giving the Y112 Bren warning, Jiro's charcoal rubbing, or the 45-27-15 gear count.",
        spans=[
            ("beat-002", "calibrate the Master Wind-Astrolabe myself"),
            ("beat-098", "sticking third southeast brass detent"),
            ("beat-162", "Bevel-gears?! Inside the third southeast detent?!"),
            ("beat-282", "forty-five teeth on the main wind-wheel driving twenty-seven teeth on the brass idler, driving fifteen teeth"),
            ("beat-293", "past the tempered bronze leaf-spring -- locking the detent dog dead home onto Notch Three"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q2",
        subcategory="fifth_bell_mold_and_cast_fifth_bell_lifecycle",
        temporal_band="full_arc",
        question="Trace the history, secret preservation, Four-Republic bronze casting, tuning, and final installation of the Fifth Bell and its Casting-Mold across Books 2 and 6 (beat-096, beat-097, beat-257, beat-260, beat-262, beat-264, beat-265, beat-294, beat-299).",
        gold_answer="Thirty winters before Book 1, Master Bren Emberpalm carried an iron vault-key out of Crucible-Bay and concealed the ancient clay-and-iron Fifth Bell Casting-Mold beneath his Tea-Atoll camellia roastery hearthstone (beat-096, beat-097). After Kuro's stokers seize Nimbus-Crown, Taro reveals Bren's secret to Director Orion (beat-254) and sails Starling back to Tea-Atoll on 26 Amberwind Y114 SA (beat-256). On 05 Cinderleaf, the five companions pack the mold with Cloud-Spire quartz, Basalt cope, River-Canton silt-clay, and Hearth-Foundry bronze (beat-257), smelting through a Cinderleaf gale on 22 Cinderleaf to pour the 180-pound bell (beat-260). Unearthed on 11 Frostveil (beat-262), the bell shows a microscopic lip-burr detected by Mina (beat-263), which Daria heat-softens and Mina shaves cleanly on 13 Frostveil (beat-264). Lashed into Starling's oak cradle on 15 Frostveil (beat-265), hauled by sled and cargo-glider to High-Pinion and Nimbus-Crown (beat-273, beat-276), the Fifth Bell rings in five-voice harmony at Zenith Bell on 15 Galewake Y115 SA (beat-294) and remains hanging from Nimbus-Crown's Rotunda yoke under Brother Jiro's care (beat-299).",
        key_facts=[
            "Master Bren hid the ancient Fifth Bell Casting-Mold beneath his Tea-Atoll hearthstone for 30 winters (beat-096, beat-097).",
            "In Cinderleaf-Frostveil Y114 SA, the companions cast the 180-pound four-earth bell (beat-257, beat-260), shave a tiny lip-burr detected by Mina (beat-263, beat-264), and lash it aboard Starling (beat-265).",
            "Transported via Silt-Pass and High-Pinion, it completes the five-voice chord at Nimbus-Crown (beat-294) and stays suspended in the Rotunda (beat-299).",
        ],
        partial_criteria="Notes Bren hid the mold and the heroes cast and delivered the Fifth Bell without covering the 4-earth casting materials, Mina/Daria's lip-burr tuning, or its 180-pound weight.",
        spans=[
            ("beat-097", "ancient clay-and-iron Fifth Bell Casting-Mold inside Master Bren's dry basalt vault"),
            ("beat-257", "grind pure Cloud-Spire quartz into the crown mortar"),
            ("beat-263", "detects a microscopic lip-burr sharpening the high"),
            ("beat-265", "hundred-and-eighty-pound Fifth Bell securely into Captain Haru's midship oak cradle"),
            ("beat-299", "central timber yoke hangs the hundred-and-eighty-pound Fifth Bell"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q2",
        subcategory="tomas_y104_charred_copper_bolt_forensic_chain",
        temporal_band="full_arc",
        question="Trace the complete forensic custody and metallurgical verification of Scout Tomas Ridgewing's charred Year 104 copper bolt from Lark-Ledge through Crucible-Bay, Reedhaven, and Durn-Crag's Open Assay Hall (beat-017, beat-018, beat-020, beat-035, beat-078, beat-147, beat-178).",
        gold_answer="Recovered by Scout Tomas from shattered limestone after the Year 104 SA Silt-Pass landslide (beat-017, beat-147), the charred copper bolt sits inside Tomas's Lark-Ledge floorboards until Mina detects its faint triple-flute Crucible-Bay stamp on 16 Galewake Y112 SA (beat-018). Tomas entrusts the bolt to Taro on 18 Galewake (beat-020). In Reedhaven on 24 Raincrest, Mina matches the bolt's alloy density to the captured Lantern-Pier smelter crate-tag (beat-035); in Master Halen's Crucible-Bay cellar on 21 Doldrum Y112 SA, Daria tests a shaved filing from Kuro's alloy against the bolt over flame (beat-078). After Envoy Nadira verifies the triple-flute bolt beside Basin Four's ring-sample in Reedhaven on 17 Suncrest Y113 SA (beat-147), Scout Tomas testifies in Durn-Crag's Open Assay Hall on 19 Amberwind Y113 SA, where Master Assayer Orlo proves with acid needles, cupel fire, and twin tuning-forks that the Y104 bolt matches Daria's Pit Three high-tin ledger (beat-177, beat-178).",
        key_facts=[
            "Scout Tomas dug the charred triple-flute copper bolt from the Y104 Silt-Pass landslide and gave it to Taro at Lark-Ledge (beat-018, beat-020).",
            "It is matched against the Lantern-Pier tag in Reedhaven (beat-035), Daria's cellar brazing test (beat-078), and Basin Four's ring-sample before Envoy Nadira (beat-147).",
            "Master Assayer Orlo certifies its identical high-tin alloy under acid needles and cupel fire in Durn-Crag's Open Assay Hall on 19 Amberwind Y113 SA (beat-178).",
        ],
        partial_criteria="Tracks Tomas giving Taro the Y104 bolt and its presentation at Durn-Crag without citing its triple-flute mark, Reedhaven/cellar matches, and Orlo's assay.",
        spans=[
            ("beat-018", "carry the charred copper bolt out to the flat granite anvil"),
            ("beat-020", "accept Scout Tomas's charred copper bolt with a firm promise"),
            ("beat-078", "thermal-acoustic comparison over a small clay brazier"),
            ("beat-147", "lay Scout Tomas Ridgewing's charred Y104 copper bolt"),
            ("beat-178", "under Master Orlo's acid needles, cupel fire"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q2",
        subcategory="blue_orphanage_coin_box_and_haru_covert_silver",
        temporal_band="full_arc",
        question="Trace how the blue-painted dockside orphanage coin-box on Reedhaven's Pilgrim Raft links Captain Haru Saltwake's secret charity to his Pier Nine smuggling confession across Books 1, 2, 3, and 6 (beat-032, beat-066, beat-150, beat-271, beat-297).",
        gold_answer="Upon mooring Starling at Smugglers' Reed-Slip on 21 Raincrest Y112 SA, Captain Haru covertly drops half of Taro's silver charter-fee straight into the weathered blue-painted wooden orphanage box nailed beside Pilgrim Raft's salt-warehouse doorpost (beat-032). Taro keeps that quiet observation private until 08 Doldrum Y112 SA in Crucible-Bay, when Haru confesses he hauled two unmarked crates out of Pier Nine for twenty blank silver bars solely to buy replacement cedar shingles for that leaking Reedhaven orphanage roof (beat-066). On 22 Suncrest Y113 SA as Starling departs north, Haru again slips a heavy coin-pouch into the same blue box behind cheering dockside orphans (beat-150). Later on 14 Snowspire Y114 SA, the orphans remind Haru how those shingles ended their winter coughing (beat-271), and on 18 Galewake Y115 SA the Conclave orders full Ash-Sovereign Circle restitution to the orphanage (beat-297).",
        key_facts=[
            "On 21 Raincrest Y112 SA, Haru quietly drops half of Taro's charter silver into the blue orphanage box on Pilgrim Raft (beat-032).",
            "In beat-066, Haru admits he took the 20-bar Pier Nine smuggling job to replace the orphanage's blown-off roof shingles; he feeds the blue box again on 22 Suncrest Y113 SA (beat-150).",
            "The Conclave mandates Ash-Sovereign Circle restitution for Captain Haru's harbor orphans on 18 Galewake Y115 SA (beat-297).",
        ],
        partial_criteria="Notes Haru secretly put money in the orphanage box without tying it to his beat-066 Pier Nine smuggling motive, beat-150 repeat deposit, or beat-297 restitution.",
        spans=[
            ("beat-032", "dropped half our charter silver straight into the orphanage box"),
            ("beat-066", "slot of that exact blue orphanage box"),
            ("beat-150", "beside the salt-warehouse doorpost"),
            ("beat-297", "restitution toward Captain Haru Saltwake's harbor orphans"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q2",
        subcategory="nadira_silver_lined_falcon_cipher_tube_custody",
        temporal_band="full_arc",
        question="Trace the repeated exchanges and diplomatic role of Envoy Nadira Ashveil's silver-lined falcon scroll-tube across Books 2, 3, 4, and 5 (beat-059, beat-060, beat-127, beat-149, beat-172, beat-241).",
        gold_answer="On 11 Suncrest Y112 SA at Crucible-Bay's Outer Quarantine mooring, a passing barge wake dislodges Nadira's silver-lined diplomatic falcon scroll-tube onto Starling's deck coils (beat-059). Refusing to break its crimson wax, Taro lifts it cleanly onto Nadira's sash by Air-Craft draft as she climbs the Directorate stairs, forging silent mutual trust (beat-060). In Reedhaven on 26 Galewake Y113 SA, Nadira lays the silver-lined tube on Tide-Assembly's garden bench as a truce token (beat-127), departing aboard Cinder-Swift on 20 Suncrest Y113 SA under a silver-tube contingency pact (beat-149). When Kuro's spies close Durn-Crag, a bazaar dye-merchant slips Taro Nadira's silver-wrapped quill warning of stolen wax (beat-172, beat-173), and on 06 Siltfall Y114 SA beside Old Kiln Gate, Taro breaks Nadira's unbroken crimson wax on the silver-lined falcon tube to read her sworn confession exposing Kuro's Ash-Eclipse plot (beat-241).",
        key_facts=[
            "Nadira drops her silver-lined falcon tube aboard Starling on 11 Suncrest Y112 SA (beat-059), and Taro returns it with unbroken wax at the Directorate stairs (beat-060).",
            "She offers it as a truce token in Reedhaven (beat-127), establishes a silver-tube pact on 20 Suncrest Y113 SA (beat-149), and sends a silver-wrapped quill warning to Durn-Crag (beat-172).",
            "Taro breaks the tube's crimson wax on 06 Siltfall Y114 SA to read Nadira's sworn confession exposing Kuro (beat-241).",
        ],
        partial_criteria="Describes Taro returning Nadira's dropped cipher tube in Book 2 without tracking its Book 3 truce use, Book 4 quill warning, and Book 5 confession delivery.",
        spans=[
            ("beat-059", "Nadira's dropped silver-lined diplomatic falcon"),
            ("beat-060", "empty hip-sash"),
            ("beat-127", "Laying her silver-lined falcon tube gently upon the stone tea-bench"),
            ("beat-241", "Breaking Envoy Nadira's unbroken crimson wax seal on the silver-lined falcon tube"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q2",
        subcategory="borin_six_year_tactile_limestone_tablet_for_mara",
        temporal_band="late",
        question="Where was Senator Borin Cragfoot's six-year-old tactile limestone tablet concealed, how is it discovered, and what happens to it on Mina Stonehand's 20th birthday (beat-182, beat-212, beat-213)?",
        gold_answer="Six years prior to Y114 SA, Senator Borin carved a raised-letter tactile limestone confession addressed to his late sister Mara inside an unmortared inspection alcove behind Shaft Nine's foundation cross-cut (beat-182, beat-213). Forewoman Tessa Marl uncovers that unmortared slit on 05 Cinderleaf Y113 SA and alerts Mina privately without exposing family matters to outsiders (beat-182). On 22 Raincrest Y114 SA -- Mina's twentieth birthday -- Senator Borin unlocks the cedar chest inside Mara's Tier Two pine-courtyard shed and places the six-year-old tactile tablet into Mina's hands, letting her read by fingertip how cowardice before Gorm's stone-brokers led him to hide Mara's craft-house and blind Mina from the Senate roll (beat-212, beat-213).",
        key_facts=[
            "Forewoman Tessa discovers an unmortared private alcove in Shaft Nine on 05 Cinderleaf Y113 SA and quietly shows it to Mina alone (beat-182).",
            "On 22 Raincrest Y114 SA, Borin unlocks a chest in Mara's Tier Two pine courtyard and gives Mina the six-year-old tactile limestone tablet confessing why he omitted her from the Senate ledger (beat-212, beat-213).",
        ],
        partial_criteria="Notes Borin gave Mina a carved confession tablet on her 20th birthday without mentioning Tessa's beat-182 alcove discovery or the tablet's contents regarding Sister Mara and Gorm.",
        spans=[
            ("beat-182", "uncovers an unmortared inspection slit opening onto a small private vault alcove"),
            ("beat-212", "Senator Borin ope"),
            ("beat-213", "reads Senator Borin's six-year-old tactile limestone tablet by fingertip"),
            ("beat-213", "Gorm's stone-brokers swore they would strip our family guild seat"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q2",
        subcategory="daria_cracked_obsidian_draft_lens_optical_uses",
        temporal_band="full_arc",
        question="Trace the provenance, optical mechanism, and four pivotal field uses of Daria Kilnspark's cracked volcanic obsidian draft-lens from Book 2 through Book 5 (beat-071, beat-074, beat-085, beat-132, beat-189, beat-247).",
        gold_answer="Inherited from her late father Old Joren Kilnspark, the cracked black obsidian lens hangs on a cord around Daria's neck (beat-071, beat-247). A three-degree internal fracture plane refracts ambient light across thermal density gradients, revealing invisible superheated drafts and hidden heat-sources (beat-247). Daria uses it to spot safe gaps across Slagbane's boiling twenty-foot cooling grate (beat-074), guide Starling blindly into the mid-strait sulfur fog-bank away from Kuro's cutters (beat-085), expose four submerged Crucible-Bay bronze rings in Lock-Basin Four (beat-132), detect a hooded saboteur's hidden pocket stove in Silt-Pass's winter market (beat-189), and pinpoint the invisible superheated steam seam beneath Pier Nine during the four-minute Ash-Eclipse Fire-Craft blackout (beat-247).",
        key_facts=[
            "Inherited from her father Joren, Daria's obsidian lens uses a 3-degree fracture plane to refract invisible thermal gradients (beat-071, beat-247).",
            "It guides escape across Slagbane's grate (beat-074) and into Ember-Strait sulfur fog (beat-085), reveals Basin Four's submerged rings (beat-132), and catches a hidden pocket stove in Silt-Pass (beat-189).",
            "During the 4-minute Ash-Eclipse blackout on 15 Siltfall Y114 SA, it exposes Pier Nine's superheated rupture seam (beat-247).",
        ],
        partial_criteria="Identifies Daria's cracked obsidian lens as revealing hidden heat without citing her father's provenance, the 3-degree fracture refraction, or its Basin Four/Silt-Pass/Ash-Eclipse uses.",
        spans=[
            ("beat-074", "bent obsidian draft-lens swiftly up to her right eye"),
            ("beat-085", "Daria's bent obsidian lens"),
            ("beat-132", "Through the split volcanic glass of Daria's crooked prism"),
            ("beat-189", "catches an impossible sharp thermal shimmer"),
            ("beat-247", "jagged three-degree fracture plane inside Daria's father's ancient lens"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q2",
        subcategory="daria_pit_three_alloy_ledger_scrap_custody",
        temporal_band="full_arc",
        question="Trace the custody, physical hazards survived, and evidentiary validation of Daria's smuggled Pit Three alloy ledger scrap across Books 2 through 5 (beat-070, beat-071, beat-078, beat-147, beat-178, beat-184, beat-244).",
        gold_answer="On 10 Doldrum Y112 SA in Crucible-Bay's glass-blower alley, Daria Kilnspark passes Taro a creased, soot-rimmed parchment scrap listing seventy-eight-twenty-two high-tin bronze alloy ratios smuggled out of locked Pit Three (beat-070, beat-071). Verified by cellar brazing test (beat-078), it escapes Crucible-Bay aboard Starling (beat-080), rests beside Tomas's bolt before Envoy Nadira in Reedhaven on 17 Suncrest Y113 SA (beat-147), and proves high-tin tampering under Master Assayer Orlo's Durn-Crag assay fire on 19 Amberwind Y113 SA (beat-178). Bribed carters try to bury the ledger in Shaft Nine's 10 Cinderleaf collapse (beat-184), and after testifying in Silt-Pass and High-Pinion (beat-226), it returns to Crucible-Bay on 10 Siltfall Y114 SA where Taro lays it on Guild-Director Orion's cedar study desk (beat-244).",
        key_facts=[
            "Daria passes the soot-rimmed Pit Three alloy scrap (78-22 bronze ratios) to Taro in beat-070 and beat-071.",
            "It survives Starling's flight (beat-080), verifies Tomas's bolt before Nadira (beat-147) and Orlo (beat-178), and escapes burial in Shaft Nine (beat-184).",
            "It is laid before Guild-Director Orion in Crucible-Bay on 10 Siltfall Y114 SA to authorize action against Kuro (beat-244).",
        ],
        partial_criteria="Notes Daria smuggled an alloy ledger from Pit Three without tracking its Durn-Crag assay, Shaft Nine ambush survival, and presentation to Orion.",
        spans=[
            ("beat-070", "creased, soot-rimmed parchment scrap"),
            ("beat-071", "examining her smuggled alloy ledger scrap"),
            ("beat-178", "match her smuggled Slagbane alloy ledger against Tomas's Y104 bolt"),
            ("beat-184", "bury Daria's ledger"),
            ("beat-244", "Daria's Pit Three alloy ledger"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q2",
        subcategory="four_sovereign_keystones_custody_theft_and_seating",
        temporal_band="full_arc",
        question="Trace the individual custody chains of all four Sovereign Keystones (River Chalice, Basalt Shard, Cloud Vane, and Hearth Ingot) from their respective republics to their Zenith Bell plinths on 15 Galewake Y115 SA (beat-148, beat-214, beat-230, beat-249, beat-271, beat-274, beat-294).",
        gold_answer="River-Canton's celadon River Keystone Chalice is pledged by Chancellor Meilin on 19 Suncrest Y113 SA (beat-148) and entrusted to Renji Tideweaver at Pilgrim Harbor Pier on 14 Snowspire Y114 SA (beat-271). Basalt-Terrace's veined lodestone Keystone Shard Alpha is transferred from Borin's concealed high-quarry vault into Mina Stonehand's accredited custody on 22 Raincrest Y114 SA (beat-214). Cloud-Spire's silvered cedar Cloud Keystone Vane is retrieved from High-Pinion's south abutment masonry pit on 18 Doldrum Y114 SA and escorted by Warden Yuna and Torin to Silt-Pass (beat-230, beat-274). Hearth-Foundry's star-bronze Keystone Ingot is stolen from Directorate Vault Three by Kuro during the 15 Siltfall Y114 SA Ash Eclipse (beat-249) and carried ahead to Nimbus-Crown (beat-291), where Daria and Nadira recover it cleanly after disarming Kuro so all four native teams seat their Keystones on Nimbus-Crown's four cardinal plinths at Zenith Bell on 15 Galewake Y115 SA (beat-294).",
        key_facts=[
            "River-Canton's celadon Chalice passes from Meilin to Renji (beat-148, beat-271); Basalt's lodestone Shard Alpha passes from Borin to Mina (beat-214); Cloud-Spire's silvered cedar Vane comes from High-Pinion's south pit under Yuna's escort (beat-230, beat-274).",
            "Kuro steals Hearth-Foundry's star-bronze Ingot from Vault Three on 15 Siltfall Y114 SA (beat-249), and Daria/Nadira recover it in beat-292.",
            "All four native teams seat their Keystones on Nimbus-Crown's four plinths at Zenith Bell on 15 Galewake Y115 SA (beat-294).",
        ],
        partial_criteria="Names the four Keystones and Zenith Bell seating without detailing their distinct custodians and Kuro's Vault Three theft of Hearth-Foundry's Ingot.",
        spans=[
            ("beat-214", "formally entrust its veined lodestone Keystone Shard into Mina's"),
            ("beat-230", "Cloud-Spire's silvered cedar Keystone Vane"),
            ("beat-249", "broken vault coffer"),
            ("beat-271", "celadon River Keystone Chalice into Renji's custody"),
            ("beat-294", "cradling the recovered star-bronze Hearth Keystone Ingot"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q2",
        subcategory="sea_skiff_starling_repairs_and_six_book_voyages",
        temporal_band="full_arc",
        question="Trace the structural repairs, rigging upgrades, and major voyages of Captain Haru Saltwake's sea-skiff Starling from Book 1 through Book 6 (beat-032, beat-054, beat-086, beat-099, beat-120, beat-155, beat-251, beat-265, beat-272).",
        gold_answer="Captain Haru's saffron-and-indigo sailed cedar sea-skiff Starling first carries Taro and Mina through Reedhaven's outer lock-bar on 21 Raincrest Y112 SA (beat-032). Careened and checked cleat-by-cleat by Mina at South Slipway on 05 Suncrest Y112 SA (beat-054), Starling crosses Ember-Strait to Crucible-Bay (beat-057), runs the breakwater blockade under ash-squalls (beat-081), and limps crippled onto Tea-Atoll's Cinder-Shoal beach on 08 Siltfall (beat-086). Re-stepped with a new seasoned cedar mast and boom by 25 Amberwind (beat-090, beat-099) and scraped of winter kelp on 05 Bellwatch (beat-120), Starling ferries the party back to Reedhaven and up-canal to Silt-Pass before returning south on 14 Hearthhigh Y113 SA (beat-155). After meeting Taro at Pier Four on 15 Amberwind Y114 SA (beat-251), oak-cradled Starling hauls the 180-pound Fifth Bell across winter head-chop from Tea-Atoll through Reedhaven's ice-breakers to Silt-Pass Basin on 19 Snowspire Y114 SA (beat-265, beat-272).",
        key_facts=[
            "Starling carries Taro's party from Reedhaven to Crucible-Bay (beat-054, beat-057), survives Kuro's chase onto Tea-Atoll on 08 Siltfall Y112 SA (beat-086), and receives a new cedar mast/boom (beat-090, beat-099).",
            "Scraped in Bellwatch (beat-120), she sails up-canal to Silt-Pass in Y113 SA (beat-155), then returns to Crucible-Bay in Amberwind Y114 SA (beat-251).",
            "Fitted with a midship oak cradle, Starling delivers the 180-pound Fifth Bell through Frostveil storms and Snowspire brash-ice to Silt-Pass on 19 Snowspire Y114 SA (beat-265, beat-272).",
        ],
        partial_criteria="Identifies Starling as Haru's ship carrying the team and the Fifth Bell without noting its Tea-Atoll mast replacement, Bellwatch hull-scraping, and Silt-Pass ice voyage.",
        spans=[
            ("beat-054", "Mina tests every seasoned oak foot-cleat barefoot"),
            ("beat-099", "finish stepping Starling's gleaming new cedar mast"),
            ("beat-120", "scrape winter kelp and barnacles"),
            ("beat-272", "scarred bow strakes"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q2",
        subcategory="renji_stained_y110_bamboo_tally_tube_arc",
        temporal_band="full_arc",
        question="Trace the concealment, confession, and legal clearing of Renji Tideweaver's water-stained Year 110 SA bamboo tally tube from Lock-Gate Two in Book 1 to Nimbus-Crown in Book 6 (beat-028, beat-154, beat-193, beat-295).",
        gold_answer="On 06 Kitebloom Y112 SA at Silt-Pass's Lock-Gate Two, Taro notices young hydro-medic Renji hide a faded bamboo tube stamped with a Year 110 River-Canton canal-house seal behind his belt when Basalt clerks mention the dry-sluice scandal -- and protects Renji instead of exposing him (beat-028). Renji carries that secret until confessing privately on Tea-Atoll (beat-088, beat-193), later tucking the tube into Taro's Accord satchel. When Basalt-Terrace produces Assessor Varrick's altered Y110 lock-roll at the Four-Border Tribunal on 19 Snowspire Y113 SA, Renji waives immunity and sets the water-stained bamboo tally tube directly onto Magistrate Fiona's slate deskplate, swearing how Senior Lock-Master Morven coerced him at age sixteen (beat-193). Four years after Silt-Pass, Renji toasts Tide-Chancellor Meilin alongside Taro on 15 Galewake Y115 SA, fully cleared (beat-295).",
        key_facts=[
            "Taro sees Renji conceal the Y110 River-Canton bamboo tally tube at Lock-Gate Two on 06 Kitebloom Y112 SA and keeps his secret (beat-028).",
            "Renji later places the tube into Taro's Accord satchel and lays it on Magistrate Fiona's Tribunal deskplate on 19 Snowspire Y113 SA while waiving legal immunity (beat-193).",
            "The episode is recalled in daylight after Clause Seven's ratification on 15 Galewake Y115 SA (beat-295).",
        ],
        partial_criteria="Knows Renji hid a Y110 lock tube at Silt-Pass and confessed at the Tribunal without linking Taro's beat-028 protection and beat-295 resolution.",
        spans=[
            ("beat-028", "River-Canton canal-house seal dated Year One Hundred and Ten"),
            ("beat-193", "lifts the water-stained bamboo lock-gate tally tube he carried hidden for four years"),
            ("beat-295", "covered for a frightened eighteen-year-old medic hiding a stained bamboo tally tube"),
        ],
    ))

    # --- core_192 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q2",
        subcategory="taro_barometric_folding_staff_damage_and_repair",
        temporal_band="early",
        question="Trace the construction, midair fracture, scarf-joint repair, and Directorate impoundment/return of Taro Windward's Barometric Folding-Staff across Books 1 and 2 (beat-003, beat-013, beat-016, beat-019, beat-063, beat-064).",
        gold_answer="Abbot Soren gifts Taro a cedar Barometric Folding-Staff inlaid with a brass aneroid chime and folding glider-ribs on 04 Galewake Y112 SA (beat-003, beat-004). On 10 Galewake at High-Pinion's South Basalt Abutment, Warden Yuna's crosswind-snare cracks its starboard cedar wing-rib (beat-013), forcing a two-day splinted glide to Lark-Ledge (beat-016). Scout Tomas Ridgewing executes a six-inch heart-cedar scarf-joint cured in iron glue clamps by 17 Galewake (beat-017, beat-019). Later at Crucible-Bay's Guild-Directorate portico on 17 Suncrest Y112 SA, Senior Bailiff Korr compels Taro to leave the folding-staff and pocket anemometer in sealed Directorate custody during the council hearing before returning them afterward (beat-063, beat-064).",
        key_facts=[
            "Given by Abbot Soren on 04 Galewake Y112 SA (beat-003), Taro's folding-staff cracks its starboard rib in Yuna's snare on 10 Galewake (beat-013).",
            "Scout Tomas repairs it with a six-inch heart-cedar scarf-joint clamped until 17 Galewake (beat-019).",
            "Senior Bailiff Korr temporarily impounds the staff and anemometer during Crucible-Bay's 17 Suncrest council hearing (beat-063).",
        ],
        partial_criteria="Mentions the folding-staff cracking and being repaired at Lark-Ledge without giving Tomas's six-inch heart-cedar scarf-joint or Korr's beat-063 seal.",
        spans=[
            ("beat-013", "cracked starboard rib"),
            ("beat-019", "six-inch heart-cedar scarf"),
            ("beat-063", "place my Barometric Folding-Staff and brass pocket anemometer in sealed"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q2",
        subcategory="brass_wind_depth_tally_birthday_gift_for_mina",
        temporal_band="early",
        question="What custom object does Taro file in Willow-Weir's smithy for Mina Stonehand's 18th birthday (beat-032, beat-033), and how does Mina immediately put it to technical use at Reedhaven's Great Tidal Heat-Sink (beat-035, beat-038, beat-050)?",
        gold_answer="Across rainy afternoons in Willow-Weir's smithy, Taro files a tactile notched brass wind-depth tally equipped with a weighted internal balance-vane, wrapping it in linen inside his vest until presenting it four inches left of Mina's soup-bowl on her 18th birthday on 22 Raincrest Y112 SA (beat-032, beat-033). Wearing it at her throat alongside her Basalt chisel, Mina runs fingertips across its notched rim during dawn rowing at Lock-Basin Four on 26 Raincrest, feeling the internal vane click three notches down to confirm a barometric hollow ahead of Marsh-Swallow's bow (beat-038), and chimes its rim with her chisel at Vespers on 28 Raincrest (beat-050).",
        key_facts=[
            "Taro files a notched brass wind-depth tally with a weighted balance-vane in Willow-Weir's smithy and gifts it to Mina on 22 Raincrest Y112 SA (beat-033).",
            "At Lock-Basin Four on 26 Raincrest, Mina detects a three-notch barometric drop by fingertip on the tally's vane (beat-038).",
        ],
        partial_criteria="Identifies the brass tally as Mina's 18th birthday gift without detailing its Willow-Weir origin or its 3-notch Lock-Basin Four reading.",
        spans=[
            ("beat-033", "what I was filing in the Willow-Weir smithy on all those rainy afternoons"),
            ("beat-035", "eighteenth-birthday brass wind-depth tally"),
            ("beat-038", "Three notches down on your brass tally"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q2",
        subcategory="double_banded_peregrines_and_jiros_falconry_register",
        temporal_band="mid",
        question="Trace how the anomalous second copper band on Nimbus-Crown peregrines reveals Brother Jiro's coerced channel and transforms into a secure double-ledger relay across Books 1 through 4 (beat-006, beat-053, beat-062, beat-117, beat-163, beat-164, beat-165).",
        gold_answer="At dawn on 06 Galewake Y112 SA, Taro spots a second narrow copper ring gleaming below the brass monastery band on Brother Jiro's grey peregrine (beat-006). On 05 Suncrest Y112 SA, Reedhaven Roost-Master Kippin warns of double-banded intercept birds (beat-053), and a double-banded Nimbus-Crown falcon lands in Crucible-Bay on 15 Suncrest (beat-062). After rescuing a salt-crusted double-banded log from a Bellwatch drift-net on 04 Bellwatch Y112 SA (beat-117), Taro confronts Jiro alone on Nimbus-Crown's roost deck on 20 Doldrum Y113 SA (beat-163). Opening his falconry register and Yuna's private notes on 21 Doldrum (beat-164), Jiro receives clemency and helps Taro convert the roost into a double-ledger secure relay by 24 Doldrum Y113 SA (beat-165).",
        key_facts=[
            "Taro first notices the second copper ring on Jiro's peregrine in beat-006, sees Kippin's warning in beat-053, spots it again in Crucible-Bay (beat-062), and fishes a double-banded dispatch from a drift-net (beat-117).",
            "Confronted in beat-163 and confessing via his falconry register in beat-164, Jiro helps reorganize the roost into a double-ledger secure relay in beat-165.",
        ],
        partial_criteria="Connects the double-banded falcons to Jiro's confession without tracing the intermediate Reedhaven/Crucible-Bay/Bellwatch sightings and the beat-165 double-ledger conversion.",
        spans=[
            ("beat-006", "unusual second copper ring gleaming below the brass monastery band"),
            ("beat-062", "familiar narrow second copper ring"),
            ("beat-117", "unseal the salt-crusted Cloud-Spire dispatch tube"),
            ("beat-164", "review Brother Jiro's complete band register"),
            ("beat-165", "reorganize the Falcon Roost into a double-ledger secure relay"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q2",
        subcategory="mina_bronze_tuning_chisel_maintenance_and_field_uses",
        temporal_band="full_arc",
        question="Trace the material maintenance and pivotal acoustic/structural uses of Mina Stonehand's bronze tuning-chisel across Books 1, 3, and 6 (beat-014, beat-039, beat-041, beat-093, beat-109, beat-145, beat-198, beat-264).",
        gold_answer="Mina carries a Basalt bronze tuning-chisel in a stitched leather sheath (re-stitched on Reedhaven's market quay on 27 Raincrest Y112 SA, beat-041) that serves as both diagnostic instrument and precision tool. She uses it to ring High-Pinion's hollow D-flat boundary pillar (beat-014), probe Reedhaven's muffled seawall (beat-039), expose counterfeit charcoal-wax seals on Tea-Atoll (beat-093) and Silt-Pass (beat-198), shear Basin Four's central bronze collar wedge during the Lunar-Tide Eclipse (beat-145), and shave the Fifth Bell's lip-burr at an exact three-degree tangent (beat-264). On 29 Cinderleaf Y112 SA at Bren's outdoor forge, Daria re-wraps its frayed hemp grip in copper wire while Taro pumps the bellows (beat-109).",
        key_facts=[
            "Mina's bronze tuning-chisel has its sheath stitched in Reedhaven (beat-041) and its frayed hemp grip re-wrapped in copper wire by Daria on Tea-Atoll (beat-109).",
            "She uses it to expose High-Pinion's hollow pillar (beat-014), test wax seals (beat-093, beat-198), shear Basin Four's central collar wedge (beat-145), and tune the Fifth Bell's lip (beat-264).",
        ],
        partial_criteria="Lists at least two uses of Mina's tuning-chisel without mentioning its beat-041/109 upkeep or its role in both Basin Four and the Fifth Bell tuning.",
        spans=[
            ("beat-041", "frayed leather chisel-sheath stitched down"),
            ("beat-109", "strips the frayed hemp off Mina's bronze tuning-chisel"),
            ("beat-145", "drives her chisel into the central collar wedge"),
            ("beat-264", "honed flat bevel of her bronze tuning-chisel"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q2",
        subcategory="tessa_marl_locked_tablet_and_seismograph_spools",
        temporal_band="full_arc",
        question="Trace Forewoman Tessa Marl's wax-etched Shaft Nine seismograph spools and her 27 Raincrest Y112 SA locked limestone tablet from Book 1 through Book 5 (beat-024, beat-042, beat-107, beat-179, beat-208, beat-235).",
        gold_answer="In Shaft Nine on 27 Galewake Y112 SA, Forewoman Tessa Marl places her wax-etched seismograph rolls beside Taro's sky-charts to confirm a thirty-day D-flat vibration pattern (beat-024). On 27 Raincrest Y112 SA in Reedhaven, Tessa's relay falcon delivers a slim locked limestone tablet (beat-042) whose knot Taro decodes on Tea-Atoll on 25 Cinderleaf Y112 SA (beat-107). Returning to Durn-Crag, Tessa presents six months of Shaft Nine spools against Pillar Four's vibration in beat-179, then lays a full twelve-month seismograph spool alongside Mina's tactile damper plate before the Quarry-Senate on 18 Kitebloom Y114 SA to win their Accord vote (beat-208), before her calm flat rolls signal the vault damper's neutralization on 28 Doldrum Y114 SA (beat-235).",
        key_facts=[
            "Tessa shares Shaft Nine wax-etched seismograph rolls in beat-024 and sends a locked limestone tablet decoded by Taro in beat-042 and beat-107.",
            "Her 6-month (beat-179) and 12-month seismograph spools (beat-208) persuade the Quarry-Senate, and her flat rolls confirm Durn-Crag is safe on 28 Doldrum Y114 SA (beat-235).",
        ],
        partial_criteria="Mentions Tessa's seismographs and falcon tablet without tracking the beat-107 Tea-Atoll decoding, the 12-month Senate presentation, and beat-235 stabilization.",
        spans=[
            ("beat-024", "wax-etched seismograph"),
            ("beat-107", "unknot Forewoman Tessa's"),
            ("beat-208", "present her twelve-month seismograph spool"),
            ("beat-235", "Forewoman Tessa's flat, calm seismograph rolls"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q2",
        subcategory="forged_feldspar_wax_ultimatums_detection_and_seizure",
        temporal_band="full_arc",
        question="Compare the two forged Basalt-Terrace war ultimatums deployed in Book 1 (beat-046, beat-047) and Book 4 (beat-195, beat-198), and explain the physical wax and travel-time tests that expose both.",
        gold_answer="On 28 Raincrest Y112 SA in Reedhaven's Tide-Assembly Hall, a mud-splashed runner delivers a purported Basalt ultimatum demanding canal closure (beat-046). Taro lays Magistrate Fiona's genuine Silt-Pass transit writ beside it, proving both an impossible four-day travel claim from Durn-Crag and counterfeit dark feldspar wax lacking genuine mineral ring-tone (beat-047). Nearly two years later at Silt-Pass on 26 Snowspire Y113 SA and 02 Galewake Y114 SA, a hooded saboteur plants a crimson-waxed Basalt war-ultimatum to trigger a preemptive Cloud-Spire strike (beat-195, beat-196). Before dawn on 05 Galewake Y114 SA, Mina taps the forged crimson seal beside Fiona's genuine Basalt seal with her bronze tuning-chisel, exposing counterfeit tallow-wax dullness to all three republics before Haru and Fiona arrest the courier (beat-198, beat-199).",
        key_facts=[
            "In beat-047, Taro disproves Reedhaven's fake Basalt ultimatum using Fiona's genuine feldspar writ and travel-distance math.",
            "In beat-198, Mina taps the forged crimson tallow-wax ultimatum beside Fiona's authentic seal with her tuning-chisel before all three republics to halt Cloud-Spire's dawn raid.",
        ],
        partial_criteria="Mentions fake Basalt ultimatums in Reedhaven and Silt-Pass without detailing both the travel-time proof and Mina's tallow-wax vs feldspar acoustic test.",
        spans=[
            ("beat-047", "impossible four"),
            ("beat-195", "frost-caked Cloud-Spire courier to burst through the doors"),
            ("beat-198", "taps the forged ultimatum's crimson seal beside Fiona's authentic Basalt seal"),
            ("beat-199", "Harek's tallow-wax forgery"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q2",
        subcategory="salt_crust_tea_and_sixty_four_double_strength_wafers",
        temporal_band="full_arc",
        question="Trace the formulation, field deployment, and high-altitude rationing of Healer Sana's Salt-Crust Tea from Reedhaven through the 30-glider Y115 Galewake ascent (beat-036, beat-075, beat-150, beat-271, beat-284, beat-287).",
        gold_answer="Developed at Healer Sana Mistbrook's Floating Mist-Clinic in Reedhaven (beat-036), her kelp-and-ginger Salt-Crust Tea clears inner-ear Resonance Strain rapidly, rescuing Taro from ringing temples at Pier Four on 16 Doldrum Y112 SA (beat-075). Sana packs fresh tea stores aboard Starling on 22 Suncrest Y113 SA (beat-150) and later bakes sixty-four double-strength Salt-Crust Tea wafers packed dry in two cedar tins handed over on 14 Snowspire Y114 SA (beat-271, beat-284). On 24 Bellwatch Y114 SA at High-Pinion, Renji and Mina apportion two wafers per oiled parchment packet across all thirty tandem gliders plus four spare double-strength rations (beat-284), saving Taro from blinding Resonance Strain at 12,000 feet during the 08 Galewake Y115 SA gale (beat-287).",
        key_facts=[
            "Healer Sana's kelp-and-ginger Salt-Crust Tea cures Taro's Resonance Strain at Pier Four (beat-075).",
            "She supplies 64 double-strength wafers in two cedar tins (beat-271, beat-284), rationed two per glider across 30 gliders plus 4 spares (beat-284) to prevent Resonance Strain at 12,000 feet (beat-287).",
        ],
        partial_criteria="Notes Salt-Crust Tea treats Resonance Strain without giving the 64-wafer count, two-per-glider rationing, and beat-287 12,000-foot survival.",
        spans=[
            ("beat-075", "steaming tin mug of Healer Sana's kelp-and-g"),
            ("beat-284", "Sixty-four double-strength wafers baked crisp at Pilgrim Pier"),
            ("beat-284", "two wafers per oiled parchment packet across all thirty tandem gliders, plus four spare"),
            ("beat-287", "steady Wind-Wren against crippling Resonance Strain"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q2",
        subcategory="hina_blue_waxed_y106_cylinder_and_ochre_gauntlet_knot",
        temporal_band="full_arc",
        question="Trace the material clues linking Warden Yuna Galehelm's faded ochre wrist-scarf (beat-011), Pilot Nori's ochre gauntlet-knot (beat-113), and the sealed blue-waxed Y106 cylinder (beat-219, beat-226).",
        gold_answer="Warden Yuna wraps a frayed, weather-faded ochre silk flight-scarf around her leather bracer in honor of her younger sister Hina, who wore ochre silk on high-altitude patrol runs before dying in Year 106 SA (beat-011). In Frostveil Y112 SA, rescued Cloud-Spire scout Nori wears a matching ochre gauntlet-knot symbolizing Yuna's lost sister (beat-113). On 13 Suncrest Y114 SA in High-Pinion's Chart-Hall, Yuna quietly asks Taro for the sealed Y106 shear-gust log (beat-219), and on 14 Doldrum Y114 SA atop High-Pinion's western promontory she breaks the blue-waxed Y106 cylinder beside Daria's alloy ledger and Kenzo's storm logs, uncovering the falsified storm record that sets up Mina's cliff recovery (beat-226, beat-227).",
        key_facts=[
            "Yuna's ochre wrist-scarf (beat-011) and Nori's ochre gauntlet-knot (beat-113) both commemorate Hina's Y106 patrol crash.",
            "Yuna requests the sealed Y106 log (beat-219) and breaks its unbroken blue-waxed cylinder beside Daria's ledger on 14 Doldrum Y114 SA (beat-226).",
        ],
        partial_criteria="Connects Yuna's ochre scarf to Hina without linking Nori's gauntlet-knot and the beat-219/226 unsealing of the blue-waxed Y106 cylinder.",
        spans=[
            ("beat-011", "narrow, weather-faded scarf of dull ochre silk"),
            ("beat-113", "wearing his ochre gauntlet-knot honoring Warden Yuna's lost sister"),
            ("beat-219", "asks for the sealed Y106 shear-gust log"),
            ("beat-226", "lay our foundry alloy ledger and thirty-two-year storm logs beside Warden Yuna's unbroken"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q2",
        subcategory="clause_seven_parchment_transcript_to_four_seal_ratification",
        temporal_band="full_arc",
        question="Trace the documentary lifecycle of Accord Clause Seven (Article Seven) from Tide-Chancellor Meilin's unsealed transcript in Book 2 through its four-seal ratification on 15 Galewake Y115 SA (beat-051, beat-128, beat-194, beat-280, beat-295).",
        gold_answer="On 03 Suncrest Y112 SA in her floating cedar library, Tide-Chancellor Meilin Reed shows Taro an unsealed working copy of the faded Seventh Clause omitted from Crucible-Bay's public rolls thirty years prior (beat-051, beat-295). On 29 Galewake Y113 SA inside Reedhaven's archive vault, Envoy Nadira lays Hearth-Foundry's incomplete charter beside River-Canton's complete Year One vellum roll, confirming the deliberate excision (beat-128). At Silt-Pass on 22 Snowspire Y113 SA, Taro reads Meilin's Clause Seven transcript aloud before the Tribunal while Kenzo confirms Cloud-Spire's archive index still lists it (beat-194). In High-Pinion's hangar on 16 Bellwatch Y114 SA, all four accredited envoys ink the restored treaty vellum around the Fifth Bell (beat-280), and at Fourth Bell on 15 Galewake Y115 SA all four senior sovereign delegations countersign Clause Seven in open daylight atop Abbot Soren's Year One ivory-and-hemp charter (beat-295).",
        key_facts=[
            "Meilin shares the unsealed Seventh Clause copy in beat-051, and Nadira compares Hearth-Foundry's missing version against River-Canton's full Year One roll in beat-128.",
            "Taro reads Clause Seven before the Silt-Pass Tribunal (beat-194), the four youth envoys ink it around the Fifth Bell (beat-280), and all four sovereign delegations ratify it on 15 Galewake Y115 SA (beat-295).",
        ],
        partial_criteria="Knows Clause Seven was missing from Crucible-Bay's charter and restored at the end without citing the beat-051, beat-128, beat-194, and beat-280 milestones.",
        spans=[
            ("beat-051", "Meilin Reed's cedar library at First Bell"),
            ("beat-128", "lays Hearth-Foundry's incomplete Accord charter"),
            ("beat-194", "unroll Chancellor Meilin's working transcript of Accord Clause Seven"),
            ("beat-280", "dipping four clean goose-quills into walnut-gall ink"),
            ("beat-295", "ivory-and-hemp Original Accord Vellum Charter"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q2",
        subcategory="daria_seventeenth_birthday_forged_kettle_bell",
        temporal_band="mid",
        question="What custom object do Taro, Mina, Renji, Haru, and Master Bren craft for Daria Kilnspark's 17th birthday on 11 Frostveil Y112 SA (beat-111), and how does it bridge her craft heritage?",
        gold_answer="Secretly collaborating over Frostveil nights beside Master Bren's outdoor stone forge, the companions hand-forge a stout black iron tea-kettle bell tuned precisely across its brazed bronze chime-band for Daria's seventeenth birthday at First Bell on 11 Frostveil Y112 SA (beat-111). Cradled barefoot by Mina and presented ahead of Daria's hearth duties, the kettle-bell blends Hearth-Foundry metalwork, Basalt acoustic tuning, and Tea-Atoll camellia hospitality, serving Daria as a cherished traveling companion piece.",
        key_facts=[
            "On 11 Frostveil Y112 SA, the companions unveil a hand-forged black iron tea-kettle bell tuned on Master Bren's outdoor forge for Daria's 17th birthday (beat-111).",
            "It carries a brazed chime-band uniting Hearth-Foundry craft with Tea-Atoll camellia tea brewing (beat-111).",
        ],
        partial_criteria="Identifies the kettle-bell as Daria's 17th birthday gift without specifying its iron-and-brazed chime construction and 11 Frostveil date.",
        spans=[
            ("beat-111", "secret forged-iron tea-kettle bell we tuned for her"),
            ("beat-111", "stout, hand-forged black iron tea-kettle"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q2",
        subcategory="high_tin_bronze_damper_collars_and_tuning_key",
        temporal_band="full_arc",
        question="Trace the discovery, extraction, and courtroom custody of Crucible-Bay's illicit 78-22 high-tin bronze damper collars and tuning-key across Books 2 through 5 (beat-067, beat-078, beat-132, beat-145, beat-225, beat-233, beat-244).",
        gold_answer="Unregistered fourteen-hundred-pound Pier Nine shipments (beat-067) turn up across all four republics as 78-22 high-tin bronze acoustic damper rings calibrated to D-flat: Daria tests a shaved filing from Slagbane's furnace in Halen's cellar (beat-078), exposes four submerged bronze rings inside Reedhaven's Lock-Basin Four (beat-132), and watches Mina shear the central Basin Four collar wedge during the Lunar-Tide Eclipse (beat-145). In Doldrum Y114 SA, High-Pinion seizes Garret Ash-Oar's Slagbane-stamped bronze tuning-key (beat-225), and Durn-Crag exposes a concealed bronze damper pillar beneath the Quarry-Senate floor (beat-233, beat-234). Taro lays Durn-Crag's extracted collars beside Garret's tuning-key on Director Orion's study desk on 10 Siltfall Y114 SA (beat-244).",
        key_facts=[
            "Unregistered 1,400-pound high-tin (78-22) bronze castings (beat-067, beat-078) appear as four submerged Basin Four rings sheared by Mina (beat-132, beat-145) and a damper vault beneath Durn-Crag's Senate (beat-233).",
            "Combined with Garret Ash-Oar's seized Slagbane tuning-key (beat-225), the extracted bronze collars are presented to Guild-Director Orion on 10 Siltfall Y114 SA (beat-244).",
        ],
        partial_criteria="Notes Kuro planted bronze dampers across the republics without citing the Basin Four rings, Durn-Crag's Senate vault, Garret's tuning-key, and Orion's beat-244 review.",
        spans=[
            ("beat-132", "four Crucible-Bay bronze rings exposed"),
            ("beat-225", "captured saboteurs' confession and Slagbane-stamped bronze tuning-key"),
            ("beat-233", "CONCEALED BRONZE DAMPER VAULT BENEATH QUARRY-SENATE"),
            ("beat-244", "Durn-Crag's extracted bronze collars, and Garret Ash-Oar's High-Pinion tuning-key"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q2",
        subcategory="kuro_ash_cipher_notebook_and_taro_guide_commission",
        temporal_band="late",
        question="What two contrasting documentary artifacts change hands at the Y115 Conclave (beat-297) and the Rotunda farewell (beat-299) to seal both past accountability and future Youth Exchange governance?",
        gold_answer="At the Four-Republic Conclave on 18 Galewake Y115 SA, Envoy Nadira Ashveil places her slate-bound ash-cipher notebook -- carried out of Crucible-Bay before the Ash Eclipse -- beside Master Kuro's elbow, prompting Kuro to surrender every Ash-Sovereign Circle ledger and buried damper chart for restitution (beat-297). Four days later at Vespers Bell on 22 Galewake Y115 SA, after Taro declines Nimbus-Crown's Senior Cartographer Mantle in favor of Brother Jiro, Abbot Soren presents Taro with the freshly stamped ivory-and-hemp Inaugural Guide Commission of Clause Seven's Youth Cartographer Exchange alongside the four republics' travel seals (beat-299).",
        key_facts=[
            "On 18 Galewake Y115 SA, Nadira lays her slate-bound ash-cipher notebook beside Master Kuro, leading him to surrender all hidden Circle ledgers (beat-297).",
            "On 22 Galewake Y115 SA, Abbot Soren hands Taro the ivory-and-hemp Inaugural Guide Commission for Clause Seven's Youth Cartographer Exchange (beat-299).",
        ],
        partial_criteria="Mentions Nadira's notebook or Taro's final commission without contrasting both documentary transfers at beat-297 and beat-299.",
        spans=[
            ("beat-297", "sets a slate-bound cipher notebook down softly beside her uncle's elbow"),
            ("beat-299", "ivory-and-hemp Inaugural Guide Commission of Clause Seven's Youth Cartographer Exchange"),
        ],
    ))
    return items


def build_q3(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q3",
        subcategory="taro_apprentice_self_doubt_betrayal_ache_to_peaceful_resolve",
        temporal_band="full_arc",
        question="Trace Taro Windward's emotional progression from nervous apprentice hesitation at Nimbus-Crown (beat-003, beat-006) through the personal ache of discovering Brother Jiro's double-banded rings (beat-118, beat-164) to serene resolve at his farewell (beat-299, beat-300).",
        gold_answer="At the start of Book 1, sixteen-year-old Taro balances habitual deference against anxious candor when questioning Abbot Soren about risking an unproven apprentice across four hostile borders (beat-003), then suppresses dread when spotting a second copper ring on Brother Jiro's peregrine so he will not miss dawn thermals (beat-006). By 04 Bellwatch Y112 SA on Tea-Atoll, discovering proof that his oldest boyhood friend ran an intercept channel leaves Taro wrestling with sharp personal ache and fear for Soren's monastery (beat-118). Offering Jiro honest clemency instead of wrath heals that wound in beat-164 and beat-165, carrying Taro into calm maturity by 22 Galewake Y115 SA, where he gratefully declines the Senior Cartographer Mantle in emotional peace to guide Clause Seven's exchange (beat-299, beat-300).",
        key_facts=[
            "Taro transitions from anxious apprentice self-doubt and shock over Jiro's second copper ring (beat-003, beat-006) to deep personal ache on Tea-Atoll (beat-118).",
            "Forgiving Jiro in beat-164 resolves his dread, culminating in calm gratitude as he declines the Senior Mantle for the Youth Exchange (beat-299, beat-300).",
        ],
        partial_criteria="Mentions Taro's sadness over Jiro and calm ending without tracing his beat-003 hesitation, beat-118 ache, and beat-299 emotional serenity.",
        spans=[
            ("beat-003", "waits for Soren to finish a lesson before offering"),
            ("beat-118", "wrestle with the sharp personal ache of knowing my boyhood friend"),
            ("beat-164", "watching Jiro break down"),
            ("beat-299", "Fourteen years these walls raised me, Master Soren"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q3",
        subcategory="mina_stonehand_defiance_homesickness_and_courtyard_tenderness",
        temporal_band="full_arc",
        question="Trace Mina Stonehand's emotional arc from prickly independence on High-Pinion's cistern shelf (beat-015) through fierce homesickness on Tea-Atoll (beat-108) to stunned emotional warmth in Durn-Crag and Nimbus-Crown (beat-213, beat-298).",
        gold_answer="Early in Book 1, Mina guards her autonomy fiercely against pity, refusing any offered arm or guiding rope (beat-014, beat-015) and grinning fearlessly on her 18th birthday outside her uncle's shadow (beat-033). By 27 Cinderleaf Y112 SA on Tea-Atoll's winter headland, however, separation from Basalt bedrock and Senator Borin's obstruction trigger raw homesickness and hot anger (beat-108). Returning to Durn-Crag on her 20th birthday, Mina's chest rises sharply in quiet vulnerability as her thumbs trace Borin's six-year-old confession tablet, yielding to measured, iron-disciplined grace (beat-213), before she is caught completely off-guard in genuine tenderness when Borin and Tessa celebrate Basalt's new academy at Nimbus-Crown (beat-298).",
        key_facts=[
            "Mina moves from proud, defiant self-reliance (beat-015, beat-033) to fierce homesickness and anger over Borin locking away the Keystone (beat-108).",
            "Reading Borin's tactile confession moves her deeply yet steadily (beat-213), and by 20 Galewake Y115 SA she lowers her guard in genuine emotional surprise (beat-298).",
        ],
        partial_criteria="Tracks Mina's pride and reconciliation with Borin without citing her beat-108 Tea-Atoll homesickness or beat-298 unguarded emotion.",
        spans=[
            ("beat-033", "Mina Stonehand's eighteenth birthday"),
            ("beat-108", "wrestling with fierce homesickness and anger over Senator Borin"),
            ("beat-213", "her chest rising sharply only once before steadying into silent, iron discipline"),
            ("beat-298", "caught entirely off-guard for one rare, genuine heartbeat"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q3",
        subcategory="renji_tideweaver_fear_guilt_remorse_and_exonerated_pride",
        temporal_band="full_arc",
        question="Trace Renji Tideweaver's emotional transition from nervous deflection at Lock-Gate Two (beat-028) and frayed storm defensiveness (beat-084, beat-089) to unarmored remorse at Silt-Pass (beat-193) and healed joy at Pilgrim Pier (beat-271).",
        gold_answer="Beneath joking charm at Lock-Gate Two on 06 Kitebloom Y112 SA, eighteen-year-old Renji hides four years of cold fear over his coerced Y110 seal, his heart racing like a trapped finch when Basalt wardens descend (beat-028). Sea exhaustion in Ember-Strait makes him snap defensively at Mina (beat-084), driving honest public remorse beside Bren's hearth on 15 Siltfall Y112 SA (beat-089). At Silt-Pass on 19 Snowspire Y113 SA, Renji sets aside lingering shame and self-sacrifice (beat-154) to confess cleanly without legal armor before all four borders (beat-193), earning quiet absolution that blooms into solemn pride when Chancellor Meilin entrusts him with the celadon Chalice on 14 Snowspire Y114 SA (beat-271).",
        key_facts=[
            "Renji hides racing fear over his Y110 secret behind humor in beat-028 and snaps under storm exhaustion in beat-084 before apologizing openly in beat-089.",
            "He sheds shame by waiving immunity to confess cleanly in beat-193, attaining proud peace when entrusted with River-Canton's Chalice in beat-271.",
        ],
        partial_criteria="Mentions Renji's guilt and Tribunal confession without linking his beat-028 panic, beat-084/089 Ember-Strait rupture, and beat-271 pride.",
        spans=[
            ("beat-028", "Heart hitting like a trapped finch"),
            ("beat-084", "bone-deep fatigue frays nerves raw"),
            ("beat-193", "I panicked at sixteen, Senators"),
            ("beat-271", "places the celadon River Keystone Chalice into Renji's custody"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q3",
        subcategory="daria_kilnspark_anger_awe_grief_and_vindicated_pride",
        temporal_band="full_arc",
        question="Trace Daria Kilnspark's emotional transformation from bitter grievance over Crucible-Bay tariffs and her father's disgrace (beat-072, beat-077) through stunned awe on Tea-Atoll (beat-087) to vindicated pride at Guild-Directorate Hall (beat-250).",
        gold_answer="In Crucible-Bay, sixteen-year-old Daria carries hot resentment against River-Canton's tariffs and bitter grief over Master Kuro locking Pit Three and docking her stipend after her father's death (beat-072, beat-077). Watching Master Bren fold live grease-flares bare-handed on Tea-Atoll freezes Daria in floored artistic awe (beat-087), reorienting her fire from defensive anger toward disciplined harmony (beat-101, beat-144). After risking exile to present her father's alloy ledger in Durn-Crag (beat-178) and saving Pier Nine during the Ash Eclipse (beat-247), Daria watches twenty young smiths whisper her father's name with lifted shoulders as Director Orion restores Joren Kilnspark's honor and invests her with an envoy sash on 18 Siltfall Y114 SA (beat-250).",
        key_facts=[
            "Daria begins with flared anger over tariffs and bitterness over Kuro's persecution (beat-072, beat-077), shifting into floored awe at Bren's bare-handed skill (beat-087).",
            "Her pride swells cleanly when Crucible-Bay's Directorate vindicates her father and invests her as envoy on 18 Siltfall Y114 SA (beat-250).",
        ],
        partial_criteria="Notes Daria's anger in Book 2 and pride in Book 5 without citing her awe at Bren in beat-087 or the young smiths cheering her father's memory in beat-250.",
        spans=[
            ("beat-072", "tempers flare hot between Daria and Renji"),
            ("beat-087", "staring in sheer, floored"),
            ("beat-250", "Daria Kilnspark's shoulders lift smoothly"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q3",
        subcategory="yuna_galehelm_grief_guardedness_remorse_and_reversal",
        temporal_band="full_arc",
        question="What triggers Sky-Warden Yuna Galehelm's shift from rigid border hostility (beat-011, beat-012) to private shaken vulnerability (beat-168, beat-219) and public remorse before the Council of Thermals (beat-227, beat-229)?",
        gold_answer="For six years after Hina's Y106 crash, Warden Yuna channels unprocessed grief into austere border vigilance, habitually tugging her frayed ochre wrist-scarf (beat-011, beat-012). Two triggers crack that armor: Pilot Nori's winter survival thanks to Taro's quartet shakes her harder than she admits aloud (beat-168), and reading Taro's thirty-day shear logs drives her to request the sealed Y106 file quietly in beat-219. When Mina unearths the corroded Crucible-Bay bronze flakes in Hina's cliff on 14 Doldrum Y114 SA, Yuna faces crushing remorse over blaming innocent lowland merchants for six years (beat-227), leading her to step calmly into the Council well on 17 Doldrum to reverse her own six-year closure decree (beat-229).",
        key_facts=[
            "Yuna's six-year austerity is rooted in grief over Hina's ochre scarf (beat-011), shaken first by Nori's winter rescue (beat-168) and her private request for the Y106 file (beat-219).",
            "Discovering Kuro's buried bronze bolt on Hina's cliff moves Yuna to sharp remorse (beat-227) and public reversal of her closure policy (beat-229).",
        ],
        partial_criteria="Identifies Yuna grieving Hina and reversing policy without citing Nori's rescue as an intermediate trigger or the beat-227 bronze-flake discovery.",
        spans=[
            ("beat-011", "Yuna tugs the knot of that ochre flight-scarf"),
            ("beat-168", "Nori's winter survival shook her harder than she ever admitted"),
            ("beat-227", "blaming unseen lowland merchants while the bolt that killed my sister"),
            ("beat-229", "reverse her six-year"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q3",
        subcategory="borin_cragfoot_patrician_frostiness_shame_and_family_warmth",
        temporal_band="full_arc",
        question="Trace Senator Borin Cragfoot's emotional transition from frostily dismissive authority (beat-023, beat-174) through silent shame over Sister Mara (beat-195, beat-213) to joyful grandfatherly pride at Nimbus-Crown (beat-298).",
        gold_answer="In Durn-Crag's courtyard in Y112 SA and again in Amberwind Y113 SA, Senator Borin shields Basalt pride behind frosty severity, refusing to hear unratified rumors (beat-023, beat-174). That stony composure breaks first in awe at Renji's unarmored Tribunal confession on 26 Snowspire Y113 SA, prompting Borin to withdraw Basalt's embargo motions (beat-195). On Mina's 20th birthday on 22 Raincrest Y114 SA, Borin stands motionless behind his back-clasped hands in silent penitence while Mina reads his six-year confession of cowardice before Gorm (beat-213). Reconciled as Mina's proud kinsman, Borin warmly rallies Basalt's support (beat-283) and playfully delights Mina and Tessa with Durn-Crag's new Stone-and-Wind Academy at Nimbus-Crown (beat-298).",
        key_facts=[
            "Borin shifts from frosty senatorial dismissal (beat-023, beat-174) to humbled awe at Renji's candor in beat-195.",
            "He awaits Mina's judgment in quiet penitence on 22 Raincrest Y114 SA (beat-213) before beaming warmly over Basalt's academy on 20 Galewake Y115 SA (beat-298).",
        ],
        partial_criteria="Notes Borin softened from stern senator to loving uncle without citing Renji's beat-195 trigger or Borin's tense silence during beat-213.",
        spans=[
            ("beat-174", "Senator Borin Cragfoot -- who frostily refuses"),
            ("beat-195", "withdraws Basalt-Terrace's embargo motions in awe of Renji's candor"),
            ("beat-213", "Senator Borin stands motionless beside the cedar shed upright"),
            ("beat-298", "MINA STONEHAND (20) turns quickly toward her uncle's voice"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q3",
        subcategory="brother_jiro_guilt_breakdown_courage_and_caught_breath_joy",
        temporal_band="full_arc",
        question="Trace Brother Jiro Bellkeeper's emotional arc from tense complicity (beat-004, beat-006) through tearful breakdown under confrontation (beat-164) to courageous defiance during occupation (beat-281) and stunned joy in beat-299.",
        gold_answer="From beat-004 onward, Brother Jiro's freckled face tightens whenever his leather falcon-jesses remind him of his coerced double-banded messages (beat-004, beat-006). When Taro gently confronts him inside Nimbus-Crown's upper Falconry Loft on 21 Doldrum Y113 SA, Jiro breaks down in grief and relief, surrendering his complete band register (beat-164). Granted clemency under a secure double-ledger pact (beat-165), Jiro channels remorse into quiet bravery while Kuro's stokers occupy the monastery, smuggling out the charcoal rubbing of the Astrolabe's lower ring (beat-281). On 22 Galewake Y115 SA, when Taro urges Abbot Soren to entrust the Rotunda and Fifth Bell to Jiro instead of himself, Jiro catches his breath sharply in stunned emotion at Soren's radiant approval (beat-299).",
        key_facts=[
            "Jiro hides tight anxiety over his falcon-jesses (beat-004) until breaking down in grief when confronted by Taro on 21 Doldrum Y113 SA (beat-164).",
            "Redeemed through clemency (beat-165) and smuggling the Astrolabe rubbing (beat-281), he is stunned with emotion at earning Abbot Soren's trust in beat-299.",
        ],
        partial_criteria="Mentions Jiro's confession and promotion without noting his beat-004 nervousness, beat-281 smuggling courage, or beat-299 stunned breath.",
        spans=[
            ("beat-004", "his freckled face tight"),
            ("beat-164", "break down"),
            ("beat-281", "single-banded winter"),
            ("beat-299", "catches his breath sharply in stunned emotion"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q3",
        subcategory="nadira_ashveil_impenetrable_poise_to_family_grief_and_relief",
        temporal_band="full_arc",
        question="Trace Envoy Nadira Ashveil's emotional evolution from impenetrable diplomatic poise (beat-058, beat-060) through trembling grief over the Y104 bolt (beat-147) and aching hope for Uncle Kuro (beat-290, beat-297).",
        gold_answer="When boarding Starling on 11 Suncrest Y112 SA, Envoy Nadira projects razor-edged composure -- cracking only for one alarmed instant when she finds her hip-sash empty of her silver cipher-tube (beat-058, beat-060). In Reedhaven on 17 Suncrest Y113 SA, examining Scout Tomas's Y104 copper bolt beside Basin Four's ring-sample breaks her poise completely: she lowers her face into both palms with trembling shoulders (beat-147). By her 26th birthday on 19 Amberwind Y114 SA, she expresses quiet gratitude for genuine friendship without political bargains (beat-252), confesses on 14 Galewake Y115 SA how desperately she hoped Uncle Kuro would lay down his tongs willingly (beat-290), and pleads tenderly for him to confess cleanly at the Conclave (beat-297).",
        key_facts=[
            "Nadira's cool diplomatic mask slips briefly at her missing cipher-tube (beat-060) and shatters into trembling grief over Tomas's Y104 bolt in Reedhaven (beat-147).",
            "She moves from grateful belonging at 26 (beat-252) to bittersweet sorrow over Uncle Kuro's obstinacy before appealing gently for his honesty at the Conclave (beat-290, beat-297).",
        ],
        partial_criteria="Notes Nadira shifted from cold envoy to warm ally without citing her beat-060 alarm, beat-147 trembling palms, or beat-290/297 family sorrow.",
        spans=[
            ("beat-060", "razor-sharp instant of alarm snapping across Nadira's usually impenetrable poise"),
            ("beat-147", "shoulders tremble once"),
            ("beat-252", "realized how long it had been since anyone toasted my name without asking"),
            ("beat-290", "Uncle Kuro might lay down his tongs willingly"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q3",
        subcategory="haru_saltwake_mercenary_mask_and_birthday_embarrassment",
        temporal_band="full_arc",
        question="How does Captain Haru Saltwake's emotional demeanor swing between gruff, tight-fisted practicality and embarrassed tenderness on 08 Doldrum Y112 SA (beat-066) and 22 Cinderleaf Y114 SA (beat-260)?",
        gold_answer="Captain Haru disguises deep compassion for Reedhaven's harbor orphans behind cynical dockside bargaining, claiming in beat-032 and beat-066 that coin rules every sail while secretly emptying silver into Pilgrim Raft's blue orphanage box. When Renji playfully reveals on 22 Cinderleaf Y114 SA that he knows Haru's fortieth birthday falls on 25 Cinderleaf, the veteran smuggler drops his gruff stoicism into flustered mock-bluster -- threatening to make Renji scrub brine barrels if the crew makes a fuss (beat-260) -- before yielding to genuine warmth alongside the cheering orphans on 14 Snowspire (beat-271).",
        key_facts=[
            "Haru masks fierce generosity toward Reedhaven's orphans behind mercenary banter (beat-032, beat-066).",
            "Uncovered on 22 Cinderleaf Y114 SA regarding his 40th birthday, he masks flustered warmth behind brine-barrel scrubbing threats (beat-260).",
        ],
        partial_criteria="Notes Haru acts gruff while caring for orphans without citing his beat-260 40th-birthday flustered reaction.",
        spans=[
            ("beat-032", "Captain Haru talks like a shark about coin"),
            ("beat-260", "Keep my fortieth quiet, Master Medic, or you scrub every brine barrel"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q3",
        subcategory="elder_koran_and_tide_assembly_humiliation_averted",
        temporal_band="early",
        question="What triggers Elder Koran and River-Canton's canal-wardens' shift from panic-fueled belligerence to fragile prideful embarrassment in beat-046 and beat-048, and how does Taro's response transform their mood?",
        gold_answer="When the mud-splashed rider delivers a forged Basalt war-ultimatum on 28 Raincrest Y112 SA, Elder Koran and the Tide-Assembly wardens nearly vote in reactive panic for immediate trade war (beat-046, beat-048). Once Taro disproves the forgery by wax and travel-math (beat-047), twenty proud wardens freeze on a knife-edge between relief and hot humiliation over nearly being duped (beat-048). Recognizing that a single smug syllable would harden their pride into resentment, Taro refrains from lecturing and invites Elder Koran's practical aid on harbor security, converting their embarrassment into dignified cooperation (beat-048).",
        key_facts=[
            "Exposure of the fake ultimatum leaves Elder Koran and 20 wardens suspended between relief and hot humiliation over nearly voting for war (beat-048).",
            "Taro spares them public lecturing and invites their practical counsel, turning embarrassment into cooperative resolve (beat-048).",
        ],
        partial_criteria="Notes the Assembly backed down from war after the forgery failed without describing Elder Koran's stiff prideful embarrassment or Taro's tactful salvage.",
        spans=[
            ("beat-048", "caught between hot humiliati"),
            ("beat-048", "that brittle knife-edge in Elder Koran's stiffened shoulders"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q3",
        subcategory="kuro_slagbane_suave_composure_fierce_pride_to_sobered_remorse",
        temporal_band="full_arc",
        question="Trace Master Kuro Slagbane's emotional shift across his four direct confrontations with Taro: Crucible-Bay Hall (beat-064), Ember-Strait (beat-082), Nimbus-Crown Belfry (beat-292), and the Scriptorium Conclave (beat-297).",
        gold_answer="At Guild-Directorate Hall on 17 Suncrest Y112 SA, Kuro exudes silky, patronizing courtesy, dismissing Taro's dossier as naive Cloud-Spire meddling (beat-064). Ten leagues out on Ember-Strait on 27 Doldrum, Kuro drops a half-heartbeat flash of razor-sharp alarm beneath his smooth smile when Taro keeps calm custody of proof (beat-082). Cornered at Zenith Bell on 15 Galewake Y115 SA when Taro names the Ash-Sovereign Circle aloud, Kuro flinches sharply before erupting in fierce wounded pride, insisting his secret Circle kept the continent from tearing apart (beat-292). Three days later at the Conclave on 18 Galewake, moved by Daria and Nadira's appeals, Kuro stares quietly at the oak table recalling young Bren Emberpalm and yields steadily without bitterness (beat-297).",
        key_facts=[
            "Kuro shifts from silky condescension (beat-064) and a fleeting flash of alarm at sea (beat-082) to fierce defensive pride when unmasked as Ash-Sovereign leader (beat-292).",
            "On 18 Galewake Y115 SA, remembering young Bren Emberpalm breaks his pride into quiet, steady surrender (beat-297).",
        ],
        partial_criteria="Traces Kuro from confident villain to defeated prisoner without citing his beat-082 fleeting alarm, beat-292 flinch and pride, and beat-297 memory of Bren.",
        spans=[
            ("beat-064", "with polished courtesy"),
            ("beat-082", "razor-sharp tightening flashes once across Master Kuro's cool iron-grey eyes"),
            ("beat-292", "flinching once sharply at hearing his secret Ash-Sovereign Circle named aloud"),
            ("beat-297", "remembering a twenty-year-old apprentice standing beside Master Bren Emberpalm"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q3",
        subcategory="abbot_soren_mentorial_worry_shock_and_radiant_pride",
        temporal_band="full_arc",
        question="Trace Abbot Soren Ashbell's emotional arc from worried caution sending sixteen-year-old Taro out (beat-003, beat-299) and stunned disbelief over the Astrolabe's hidden gears (beat-162) to serene pride at the Rotunda farewell (beat-299).",
        gold_answer="Behind calm monastic composure on 04 Galewake Y112 SA, sixty-five-year-old Abbot Soren silently fears risking an unproven sixteen-year-old apprentice across four hostile borders (beat-003, beat-299). Upon Taro's return in Doldrum Y113 SA, Soren reacts with genuine shock when Daria exposes unlogged bevel-gears inside the Astrolabe's Third Detent after thirty years of his own stewardship (beat-162). Following the Fifth Bell symphony and Four-Republic Conclave in Galewake Y115 SA, Soren beams with radiant pride -- first praising nineteen-year-old Taro for reconciling four nations, then smiling warmly as he transfers monastery stewardship to Brother Jiro and commissions Taro to lead Clause Seven's exchange (beat-299).",
        key_facts=[
            "Soren admits he quietly feared sending unproven 16-year-old Taro across hostile borders in Y112 SA (beat-299).",
            "Shocked when bevel-gears are found inside the Astrolabe after 30 years as Chart-Keeper (beat-162), he radiates pride when naming Jiro successor and commissioning Taro (beat-299).",
        ],
        partial_criteria="Notes Soren worried at first and felt proud at the end without mentioning his beat-162 shock over the bevel-gears or his beat-299 radiant smile toward Jiro.",
        spans=[
            ("beat-162", "Impossible -- I served thirty years as Master Chart-Keeper"),
            ("beat-299", "feared sending an unproven apprentice across four hostile borders"),
            ("beat-299", "Abbot Soren turns smoothly toward him with a radiant, approving smile"),
        ],
    ))

    # --- core_192 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q3",
        subcategory="meilin_reed_guarded_diplomacy_to_fifty_fourth_birthday_joy",
        temporal_band="full_arc",
        question="How does Tide-Chancellor Meilin Reed's emotional bearing shift between her private Reedhaven library confession (beat-051) and celebrating her 54th birthday inside liberated Nimbus-Crown's cellar (beat-289)?",
        gold_answer="In her cedar library on 03 Suncrest Y112 SA, Tide-Chancellor Meilin Reed sheds ceremonial aloofness to confide weary frustration over Crucible-Bay's excised Seventh Clause while testing whether young Taro can carry heavy truth quietly (beat-051). Six years after promising Reedhaven's dock elders never to beg for spring rains again, she flies north across winter winds at age 53 (beat-286) and smiles with quiet, fulfilled tenderness inside Abbot Soren's liberated eastern cellar on her 54th birthday on 12 Galewake Y115 SA -- savoring the end of Reedhaven's long isolation ahead of Clause Seven's daylight ratification (beat-289, beat-295).",
        key_facts=[
            "Meilin shares quiet, weary resolve over the omitted Seventh Clause in beat-051 and flies 300 leagues north in winter (beat-286).",
            "She smiles softly in fulfilled emotion turning 54 inside Nimbus-Crown's cellar on 12 Galewake Y115 SA, recalling her six-year vow to dock elders (beat-289).",
        ],
        partial_criteria="Identifies Meilin as a steadfast River-Canton leader without contrasting her private beat-051 caution with her beat-289 birthday emotion.",
        spans=[
            ("beat-051", "wears no heavy ceremonial silk collar this morning"),
            ("beat-289", "promised Reedhaven's dock elders we would never beg for spring rains again"),
            ("beat-289", "newly inked fifty-fourth-birthday date"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q3",
        subcategory="mina_and_renji_ember_strait_rupture_to_tea_atoll_accountability",
        temporal_band="early",
        question="What triggers the sharp emotional quarrel between Mina and Renji aboard Starling on 30 Doldrum Y112 SA (beat-084), and how do they achieve emotional repair on Neutral Tea-Atoll (beat-088, beat-089)?",
        gold_answer="After three relentless days tacking through grey Ember-Strait squalls, salt-soaked exhaustion triggers a frayed slip on 30 Doldrum Y112 SA while rigging a corroded bronze jib-shackle, erupting into raw accusations between Renji and Mina (beat-084). Refusing cheap comfort on Tea-Atoll, Mina summons Renji onto a flat basalt cliff-shelf on 11 Siltfall so both stand on solid ground face to face (beat-088), and on 15 Siltfall beside Master Bren's outdoor forge Taro guides Renji into honest public accountability rather than sullen pride, restoring warm mutual trust across the quartet (beat-089).",
        key_facts=[
            "Three-day storm fatigue aboard Starling sparks a sharp quarrel between Mina and Renji over a corroded jib-shackle on 30 Doldrum Y112 SA (beat-084).",
            "Mina demands a solid-stone reckoning on 11 Siltfall (beat-088), and Taro guides honest accountability beside Bren's forge on 15 Siltfall (beat-089).",
        ],
        partial_criteria="Mentions Mina and Renji fought during the sea voyage and made up on Tea-Atoll without citing the jib-shackle fatigue trigger or the beat-088/089 steps.",
        spans=[
            ("beat-084", "bone-deep fatigue frays nerves raw aboard Starling while rigging a wet bronze jib-shackle"),
            ("beat-088", "settle his storm-deck slip face to face on solid stone"),
            ("beat-089", "Uncle Bren's outdoor stone forge-hearth"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q3",
        subcategory="daria_and_renji_copper_bellows_courtyard_flareup",
        temporal_band="early",
        question="What triggers the heated argument between Daria Kilnspark and Renji Tideweaver in Copper Bellows Tavern's back courtyard on 14 Doldrum Y112 SA (beat-072), and what calms them?",
        gold_answer="Tension snaps into hot mutual anger between Daria and Renji on 14 Doldrum Y112 SA when Renji blames Crucible-Bay's upper smelters for failing monsoons while Daria defends Foundry apprentices squeezed by River-Canton canal tariffs (beat-072). Instead of lecturing either youth, Taro steps calmly between them and connects their shared elemental work around the charcoal map -- reminding them how air, stone, water, and fire hum on one chord -- cooling their anger into focused tactical unity ahead of the Slagbane climb (beat-072).",
        key_facts=[
            "Daria and Renji clash angrily on 14 Doldrum Y112 SA over upper-smelter blame for failing monsoons versus River-Canton canal tariffs (beat-072).",
            "Taro diffuses their anger without preaching by reframing all four elements around the Slagbane map (beat-072).",
        ],
        partial_criteria="Notes Daria and Renji argued over politics before Slagbane without citing the monsoon/tariff dispute or Taro's non-preachy mediation.",
        spans=[
            ("beat-072", "over failing monsoons and River-Canton canal tariffs"),
            ("beat-072", "step in calmly without lecturing"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q3",
        subcategory="pilot_nori_captive_terror_to_comradeship_on_tea_atoll",
        temporal_band="mid",
        question="What triggers Cloud-Spire pilot Nori's sudden defensive panic upon waking in Master Bren's roastery on 12 Frostveil Y112 SA (beat-113), and what dissolves his hostility?",
        gold_answer="Waking beside Master Bren's hearth after his surf crash, Cloud-Spire scout Nori spots Daria's Hearth-Foundry smelter apron and stiffens in instant alarm, bracing for interrogation or Foundry prison (beat-113). When Taro, Mina, Renji, and Daria treat him with unguarded warmth -- returning his ochre gauntlet-knot dry, explaining their peaceful goal without demanding oaths, and repairing his snapped spar and ferrule together (beat-113, beat-114) -- Nori's suspicion melts into grateful camaraderie, carrying Taro's honest letter north from Tern-Spire (beat-115).",
        key_facts=[
            "Nori tenses in fear upon seeing Daria's Hearth-Foundry apron on 12 Frostveil Y112 SA, expecting captivity (beat-113).",
            "Kind care, respect for his ochre gauntlet-knot, and joint repair of his glider convert his fear into loyal cooperation (beat-113, beat-114, beat-115).",
        ],
        partial_criteria="Notes Nori trusted the group after his crash without citing his reaction to Daria's Foundry apron or the joint wing repair.",
        spans=[
            ("beat-113", "tenses at seeing Daria's Foundry apron and expects priso"),
            ("beat-114", "splice Nori's snapped bamboo wing-spar"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q3",
        subcategory="orion_cinderhall_caution_shock_and_civic_pride",
        temporal_band="late",
        question="Trace Guild-Director Orion Cinderhall's emotional progression from formal distance (beat-064) to outraged betrayal in his cedar study (beat-244) and triumphant civic pride in Directorate Grand Hall (beat-250).",
        gold_answer="During Book 2's hearing on 17 Suncrest Y112 SA, Guild-Director Orion watches Taro's dossier cautiously while deferring to Master Kuro's Furnace-Safety Committee (beat-064). On 10 Siltfall Y114 SA inside his private cedar study, seeing Nadira's cipher slate, Daria's Pit Three ledger, Durn-Crag's bronze collars, and Garret's tuning-key shocks Orion into immediate decisive action against Kuro's thirty-three-year betrayal (beat-244). Eight days later on 18 Siltfall, Orion addresses a packed, cheering Grand Hall with solemn pride, praising Crucible-Bay's unity and awarding crimson-and-bronze envoy sashes to Daria and Nadira (beat-250).",
        key_facts=[
            "Orion moves from cautious deference in beat-064 to decisive shock when shown physical proof of Kuro's network on 10 Siltfall Y114 SA (beat-244).",
            "On 18 Siltfall Y114 SA, he honors Crucible-Bay's survival with joyful civic pride and invests Daria and Nadira with envoy sashes (beat-250).",
        ],
        partial_criteria="Notes Orion turned against Kuro and rewarded Daria/Nadira without citing his beat-064 hesitation and beat-244 study evidence confrontation.",
        spans=[
            ("beat-064", "watch closely how Guild-Director Orion"),
            ("beat-244", "lay out Nadira's cipher slate, Daria's Pit Three alloy ledger"),
            ("beat-250", "lifting two richly woven crimson-and-bronze envoy sashes"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q3",
        subcategory="tomas_ridgewing_weary_cynicism_moral_resolve_and_birthday_warmth",
        temporal_band="full_arc",
        question="Trace Scout Tomas Ridgewing's emotional arc from weary border cynicism at Pinion Overlook / Lark-Ledge (beat-007, beat-017) to resolute courage at Durn-Crag's Open Assay Hall (beat-177) and touched surprise on his 35th birthday (beat-281).",
        gold_answer="Early in Book 1, veteran Lark-Ledge rigger Tomas Ridgewing speaks with gruff, battle-worn bitterness about forty years of pilots blaming Hearth-Foundry smelters for sheared wings while harboring Taro and Mina quietly (beat-007, beat-017). Yet when summoned south in Amberwind Y113 SA, Tomas overcomes lifelong border caution to swear truth under oath before forty skeptical Durn-Crag quarry-masters in the Open Assay Hall (beat-177). By 18 Bellwatch Y114 SA inside High-Pinion's hangar, Tomas's crusty solitude softens into genuine, touched delight when the five young envoys interrupt his work to celebrate his thirty-fifth birthday before Jiro's rubbing arrives (beat-281).",
        key_facts=[
            "Tomas shifts from weathered cynicism over sheared spars (beat-007, beat-017) to brave public testimony in Durn-Crag's Open Assay Hall on 19 Amberwind Y113 SA (beat-177).",
            "On 18 Bellwatch Y114 SA, he experiences rare communal warmth when surprised on his 35th birthday in High-Pinion's hangar (beat-281).",
        ],
        partial_criteria="Mentions Tomas testifying in Durn-Crag without noting his early Lark-Ledge cynicism or his 35th birthday celebration in beat-281.",
        spans=[
            ("beat-007", "blamed Hearth-Foundry smelters for every broken spar"),
            ("beat-177", "present Scout Tomas Ridgewing to testify under oath"),
            ("beat-281", "Celebrating Scout Tomas Ridgewing turning thirty-five"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q3",
        subcategory="wing_captain_garrick_belligerent_zeal_to_disciplined_restraint",
        temporal_band="late",
        question="What triggers Wing-Captain Garrick's shift from aggressive raid clamor inside the Council of Thermals (beat-278) to disciplined restraint during the ascent and Conclave (beat-279, beat-297)?",
        gold_answer="At Fourth Bell on 16 Bellwatch Y114 SA after learning Kuro's stokers seized Nimbus-Crown, Wing-Captain Garrick (47) and hawkish Cloud-Spire officers fiercely demand an immediate midnight glider assault across the belfries (beat-278). When Taro invites Nadira and Daria to expose Kuro's rooftop trap and proposes the split two-wing ascent protecting the Fifth Bell and hostages (beat-278, beat-279), Garrick's hot martial impatience yields to respectful tactical discipline -- flying the heavy armistice escort cleanly and guarding unchained Master Kuro peacefully beside Stoker Captain Bramwell at the Y115 Conclave (beat-297).",
        key_facts=[
            "On 16 Bellwatch Y114 SA, Wing-Captain Garrick pushes angrily for an immediate midnight glider raid on occupied Nimbus-Crown (beat-278).",
            "Persuaded by Daria and Nadira's trap intelligence and Taro's two-wing plan (beat-279), Garrick transitions into calm honorable guardianship beside Bramwell at the Conclave (beat-297).",
        ],
        partial_criteria="Notes Garrick wanted an attack and backed down without giving the beat-278/279 council context or his beat-297 Conclave guard role.",
        spans=[
            ("beat-278", "Wing-Captain Garrick and hawkish Cloud-Spire officers"),
            ("beat-279", "propose that Warden Yuna's thirty-glider armada"),
            ("beat-297", "flanked respectfully by Wing-Captain Garrick (47) and Stoker Captain Bramwell"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q3",
        subcategory="bren_emberpalm_thirty_year_isolation_to_hopeful_farewell",
        temporal_band="mid",
        question="Trace Master Bren Emberpalm's emotional arc from thirty years of guarded self-exile on Tea-Atoll (beat-096) to joyful confidence blessing the departing Fifth Bell voyage (beat-265).",
        gold_answer="Having hidden beneath a camellia roaster's apron for thirty winters since leaving Crucible-Bay with Master Oren's vault-key, Master Bren opens his subterranean hearth-vault in beat-096 with solemn, guarded apprehension, swearing the four teenagers to strict secrecy (beat-096). Over months of coaching their four-element chorus under Amberwind starlight (beat-100) and seeing them return two years later alongside Envoy Nadira to cast the Fifth Bell cleanly through a Cinderleaf gale (beat-256, beat-260, beat-264), Bren's decades of solitary vigilance bloom into serene pride and deep fellowship as he blesses Starling's departure on 15 Frostveil Y114 SA (beat-265).",
        key_facts=[
            "Bren guards his hearth-vault in solemn isolation for 30 winters before swearing the four teens to secrecy on 22 Amberwind Y112 SA (beat-096).",
            "Watching four nations unite to cast and tune the Fifth Bell converts his long exile into joyful, tearless peace in beat-264 and beat-265.",
        ],
        partial_criteria="Notes Bren lived in exile and helped cast the Fifth Bell without contrasting his beat-096 guardedness with his beat-264/265 fellowship.",
        spans=[
            ("beat-096", "For thirty winters since I walked out of Crucible-Bay"),
            ("beat-264", "six friends clink stoneware mugs filled with roasted barley tea"),
            ("beat-265", "Master Bren Emberpalm's farewell blessing"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q3",
        subcategory="durn_crag_working_guilds_suspicion_to_roaring_solidarity",
        temporal_band="late",
        question="What sequence of events shifts Durn-Crag's working quarry-masters and citizens from tense distrust (beat-175) to roaring solidarity cheering Taro's party off on 14 Cinderleaf Y113 SA (beat-185)?",
        gold_answer="When Mina first faces Durn-Crag's guild elders beside the shored portico on 04 Amberwind Y113 SA, skeptical stone-workers regard a Foundry apprentice in their halls with stiff caution (beat-175). Fifteen days later in the Open Assay Hall on 19 Amberwind, Master Assayer Orlo's cupel fire and tuning-forks match Daria's ledger to Tomas's Y104 bolt, provoking sharp gasps of stunned realization across six senior bronze-casters and forty quarry-masters (beat-177, beat-178). Finally, when Taro's quartet saves trapped clerks Darin and Pell in Shaft Nine's 10 Cinderleaf collapse (beat-184), civic reserve erupts into roaring guild cheers escorting them south on 14 Cinderleaf (beat-185).",
        key_facts=[
            "Skeptical Durn-Crag guild elders shift in stunned astonishment during Orlo's 19 Amberwind Y113 SA assay proof (beat-175, beat-178).",
            "Saving clerks Darin and Pell on 10 Cinderleaf (beat-184) sparks roaring civic cheers on 14 Cinderleaf Y113 SA (beat-185).",
        ],
        partial_criteria="Mentions Durn-Crag guilds cheering the team without citing Orlo's assay surprise and the Shaft Nine rescue trigger.",
        spans=[
            ("beat-178", "sharp hiss of astonishment passes through six senior bronze-casters"),
            ("beat-185", "Four days after the Shaft Nine rescue wins roaring support"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q3",
        subcategory="halen_claywheel_quiet_compassion_to_fearless_defiance",
        temporal_band="early",
        question="What emotional loyalty drives retired potter Master Halen Claywheel to risk arrest sheltering Daria and Taro's team in Crucible-Bay on 17-24 Doldrum Y112 SA (beat-076, beat-079)?",
        gold_answer="Master Halen Claywheel acts out of warm, fiercely principled gratitude rather than payment: remembering how Daria's late father Old Joren Kilnspark repaired his cracked glaze-kiln twice without charging a copper bit, Halen flatly refuses Taro's silver coin and insists on hiding all four youths in his dry volcanic cellar through Kuro's harbor sweeps (beat-076, beat-079), even offering to keep their shelter free whenever they return in daylight (beat-079).",
        key_facts=[
            "Halen refuses silver out of warm gratitude because Daria's father Old Joren mended his glaze-kiln twice for free (beat-079).",
            "His quiet loyalty turns into fearless defiance hiding all four companions from Kuro's harbor wardens (beat-076, beat-079).",
        ],
        partial_criteria="Notes Halen sheltered the heroes out of friendship with Daria's father without citing the two unpaid glaze-kiln repairs and refusal of Taro's silver.",
        spans=[
            ("beat-079", "Put that silver back in your sky-satchel"),
            ("beat-079", "twice without charging me a copper bit"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q3",
        subcategory="canal_warden_hideo_hostility_to_sobered_tribunal_unity",
        temporal_band="mid",
        question="Trace River-Canton elders and Canal-Warden Hideo's emotional shift from vocal anti-Foundry anger (beat-148) and panicked dread over the Y110 lock-roll (beat-192) to sobered forgiveness after Renji's confession (beat-193, beat-194).",
        gold_answer="At Tide-Assembly Hall on 19 Suncrest Y113 SA, elderly Canal-Warden Hideo and three younger wardens bristle with angry distrust toward Envoy Nadira, demanding immediate public condemnation of Crucible-Bay (beat-148). Months later at Silt-Pass on 19 Snowspire Y113 SA, River-Canton elders panic when Senator Borin produces Assessor Varrick's authentic Y110 ink seal, fearing diplomatic ruin (beat-192). That panicked dread dissolves into hushed shock and moral respect when Renji waives immunity to confess his coerced sixteen-year-old mistake openly, turning River-Canton toward unified support of Clause Seven (beat-193, beat-194).",
        key_facts=[
            "Hideo voices sharp anti-Foundry suspicion in beat-148, and River-Canton elders panic over the genuine Y110 seal in beat-192.",
            "Renji's unarmored confession on 19 Snowspire Y113 SA transforms their panic into quiet awe and unity behind Clause Seven (beat-193, beat-194).",
        ],
        partial_criteria="Notes River-Canton feared the Y110 seal and rallied after Renji's confession without mentioning Hideo's beat-148 hostility.",
        spans=[
            ("beat-148", "elderly CANAL-WARDEN HIDEO rises stiffly"),
            ("beat-192", "River-Canton elders panic over the verified Y110 ink seal"),
            ("beat-194", "Tide-Assembly preserved Clause Seven"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q3",
        subcategory="mina_and_daria_sisterly_solidarity_casting_fifth_bell",
        temporal_band="late",
        question="How does the emotional bond between Basalt-born Mina Stonehand and Foundry-born Daria Kilnspark evolve into calm, intuitive trust while unearthing and tuning the Fifth Bell (beat-072, beat-262, beat-264)?",
        gold_answer="Despite early republican distrust between Hearth-Foundry and the inland republics (beat-072), Mina and Daria forge deep sisterly partnership across Tea-Atoll and Durn-Crag. By 11 Frostveil Y114 SA -- Daria's nineteenth birthday -- the two young women from estranged nations kneel side by side wearing matching aprons to break the basalt cope free of the Fifth Bell (beat-262). Two days later on 13 Frostveil, Daria warms a grain-width lip-burr by fingertip precision solely on faith in Mina's blind acoustic ear, while Mina waits ten breathless heartbeats in shared stillness before striking the pure fifth chime (beat-264).",
        key_facts=[
            "Moving past early inter-republic tension (beat-072), Mina and Daria stand side by side in matching aprons on 11 Frostveil Y114 SA to unearth the Fifth Bell (beat-262).",
            "On 13 Frostveil, they share silent, seamless trust as Daria warms the burr to Mina's exact acoustic touch (beat-264).",
        ],
        partial_criteria="Notes Mina and Daria became close friends who cast and tuned the Fifth Bell without citing their matching aprons in beat-262 and silent trust in beat-264.",
        spans=[
            ("beat-262", "two young women from estranged republics now wearing"),
            ("beat-264", "nobody inside Mina's basalt stone ring breathes aloud"),
        ],
    ))
    return items


def build_q4(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96: 4 Order-1 + 4 Order-2 + 4 Order-3 ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q4",
        subcategory="order1_soren_mistakes_astrolabe_detent_for_frost_wear",
        tom_order=1, temporal_band="full_arc",
        question="For thirty years as Master Chart-Keeper and Abbot, what mistaken first-order belief does Abbot Soren hold about why Nimbus-Crown's Master Wind-Astrolabe sticks on its third southeast detent (beat-002, beat-162, beat-282)?",
        gold_answer="Despite serving thirty years as Master Chart-Keeper before becoming Abbot, Abbot Soren genuinely believes the third southeast brass detent sticks merely from winter frost, worn patina, or salt corrosion on the outer azimuth ring (beat-002, beat-162, beat-282). Because no monastery ledger ever logged secondary gear-trains inside the azimuth cradle, Soren is completely blindsided on 18 Doldrum Y113 SA when Daria lifts the outer ring and uncovers hidden brass bevel-gears inside Notch Three (beat-162), later shown to drive a 45-27-15 tooth drop-spindle into the Fifth Bell plinth (beat-282).",
        key_facts=[
            "Abbot Soren assumes for 30 years that seasonal wear, frost, or salt corrosion causes the Third Detent to jam (beat-002, beat-162, beat-282).",
            "Because monastery ledgers omit secondary cradle gearing, Soren is stunned when Daria discovers hidden bevel-gears on 18 Doldrum Y113 SA (beat-162).",
        ],
        partial_criteria="Notes Soren did not know about the hidden gears without stating his specific false belief (wear/corrosion/unlogged ledgers).",
        spans=[
            ("beat-162", "that is not worn patina"),
            ("beat-162", "no monastery ledger mentions secondary gear-trains"),
            ("beat-282", "even Abbot Soren himself -- thought salt-corrosion stuck the Third Southeast Detent"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q4",
        subcategory="order1_oren_skyhook_misled_on_galewake_pressure",
        tom_order=1, temporal_band="early",
        question="On 04 Galewake Y112 SA (beat-001, beat-002), what false first-order belief does Cloud-Spire liaison Oren Skyhook hold about Nimbus-Crown's morning barometric reading, and why?",
        gold_answer="Cloud-Spire liaison Oren Skyhook leaves Nimbus-Crown's East Belfry Gallery believing the monastery logged a steady barometric average of fourteen that morning (beat-001). In fact, Taro deliberately withheld his pocket anemometer's sharp southeast pressure plunge and gave Oren yesterday's smoothed Zenith Bell figures instead so Abbot Soren could examine the anomaly first (beat-001, beat-002).",
        key_facts=[
            "Oren Skyhook believes Nimbus-Crown recorded a steady morning reading of 14 on 04 Galewake Y112 SA (beat-001).",
            "Taro fed him yesterday's smoothed Zenith Bell average to conceal the sharp southeast pressure drop for Abbot Soren (beat-001, beat-002).",
        ],
        partial_criteria="Notes Taro lied to Oren about the reading without specifying the reading (14 vs southeast drop) and Taro's reason.",
        spans=[
            ("beat-001", "give him the smooth average from yesterday's Zenith Bell"),
            ("beat-001", "Fourteen holds steady for early Galewake"),
            ("beat-002", "admit I gave Oren Skyhook yesterday's smoothed figures"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q4",
        subcategory="order1_pilot_nori_fears_foundry_imprisonment",
        tom_order=1, temporal_band="mid",
        question="When Cloud-Spire pilot Nori wakes beside Master Bren's hearth on 12 Frostveil Y112 SA (beat-113), what mistaken first-order assumption does he form upon seeing Daria Kilnspark?",
        gold_answer="Spotting Daria Kilnspark's Hearth-Foundry smelter apron beside the hearth after his glider crash on 11 Frostveil Y112 SA, Nori immediately assumes he has been captured into hostile Hearth-Foundry imprisonment on an unfriendly coast rather than sheltered by neutral rescuers who patched him up without enmity (beat-112, beat-113).",
        key_facts=[
            "Upon waking in Bren's roastery on 12 Frostveil Y112 SA, Nori sees Daria's Foundry apron (beat-113).",
            "He mistakenly assumes he is a prisoner of hostile Crucible-Bay smelters rather than neutral allies (beat-113).",
        ],
        partial_criteria="Notes Nori was scared when waking up without citing Daria's Foundry apron and his expectation of imprisonment.",
        spans=[
            ("beat-113", "tenses at seeing Daria's Foundry apron and expects priso"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q4",
        subcategory="order1_yuna_false_belief_about_hina_y106_crash",
        tom_order=1, temporal_band="full_arc",
        question="From Year 106 SA until 14 Doldrum Y114 SA, what false first-order belief does Warden Yuna Galehelm hold regarding who caused her sister Hina's death (beat-011, beat-226, beat-227)?",
        gold_answer="Because Cloud-Spire's sealed Y106 storm cylinder logged Hina's fatal crash as a natural granite-chimney wind-shear (beat-011, beat-226), Warden Yuna walks East-Spire's cliffs for six years falsely believing unseen lowland merchants or border negligence caused Hina's loss -- remaining blind to the corroded Crucible-Bay bronze bolt embedded forty yards from her weekly patrol path until Mina pulls two bronze flakes from the rock wall on 14 Doldrum Y114 SA (beat-227).",
        key_facts=[
            "For six years, Yuna blames unseen lowland merchants and natural shear for Hina's Y106 death (beat-011, beat-227).",
            "She remains unaware that a bronze acoustic bolt buried inside High-Pinion's own East-Spire cliff caused the lethal eddy until Mina unearths it in beat-227.",
        ],
        partial_criteria="Notes Yuna blamed outsiders for Hina's crash without mentioning the 6-year timeframe and the buried East-Spire bronze bolt.",
        spans=[
            ("beat-011", "cracked spar up from the granite chimneys in Year One Hundred and Six"),
            ("beat-227", "blaming unseen lowland merchants while the bolt that killed my sister sat buried in our own cliff wall"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q4",
        subcategory="order2_taro_reads_elder_koran_humiliated_pride",
        tom_order=2, temporal_band="early",
        question="At Reedhaven's Tide-Assembly Hall on 28 Raincrest Y112 SA (beat-048), what second-order mental state does Taro recognize in Elder Koran and the wardens, and how does it dictate his restraint?",
        gold_answer="After disproving the forged Basalt war-ultimatum (beat-047), Taro looks across the curved benches and recognizes that Elder Koran and the twenty canal-wardens feel acute humiliation over nearly voting for war on a fake scroll -- knowing that if they think an outsider is gloating over their error, wounded pride will turn them defensive and hostile (beat-048). Taro therefore avoids lecturing them and instead invites Elder Koran's assistance on canal security, preserving their dignity (beat-048).",
        key_facts=[
            "Taro recognizes that Elder Koran and the 20 wardens are suspended between relief and humiliating shame over nearly voting for war (beat-048).",
            "Anticipating they will turn defensive if they feel mocked by a teenager, he withholds criticism and invites Koran's counsel (beat-048).",
        ],
        partial_criteria="Notes Taro was polite to Elder Koran without explaining his reading of Koran's humiliation and defensive pride.",
        spans=[
            ("beat-048", "twenty proud canal-wardens and apothecary-elders sit suspended on a razor's edge"),
            ("beat-048", "that brittle knife-edge in Elder Koran's stiffened shoulders"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q4",
        subcategory="order2_mina_and_taro_read_renji_panic_over_y110",
        tom_order=2, temporal_band="early",
        question="At Lock-Gate Two on 06 Kitebloom Y112 SA (beat-028), what do Mina and Taro infer about Renji Tideweaver's hidden fear when the Basalt clerk mentions Year 110 SA?",
        gold_answer="The moment the Basalt clerk mentions the Year 110 dry-sluice scandal and approaching bridge-wardens, Mina feels Renji's pulse double through the limestone flags while Taro catches the Y110 River-Canton canal-house seal on the bamboo tube tucked behind Renji's sash (beat-028). Both realize Renji expects immediate betrayal to Basalt customs if caught -- and Taro chooses silence so Renji knows his secret is safe rather than leveraged (beat-028, beat-154).",
        key_facts=[
            "Mina feels Renji's pulse spike and Taro glimpses the Y110 seal as Renji hides his bamboo tube behind his belt (beat-028).",
            "They recognize Renji fears Basalt discovery and shield him cleanly without coercion (beat-028).",
        ],
        partial_criteria="Notes Taro protected Renji at Lock-Gate Two without detailing Mina's pulse reading and their inference about Renji's Y110 fear.",
        spans=[
            ("beat-028", "pulse just doubled through the quay flags the second the clerk said Year One Hundred and Ten"),
            ("beat-028", "tucked something hard behind his back belt"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q4",
        subcategory="order2_taro_understands_jiros_coerced_fear",
        tom_order=2, temporal_band="mid",
        question="Why does Taro conclude across Books 3 and 4 (beat-118, beat-163, beat-164) that Brother Jiro ran the double-banded falcon relay out of protective dread rather than malice?",
        gold_answer="Analyzing the drift-net dispatch on 04 Bellwatch Y112 SA (beat-118) and later confronting Jiro alone on Nimbus-Crown's roost deck (beat-163, beat-164), Taro reads Jiro's terror that Warden Yuna would treat monastery silence as treason and punish Nimbus-Crown novices if Jiro refused her double-banded slips. Recognizing that Jiro believed his compliance shielded Abbot Soren from Cloud-Spire retaliation, Taro offers clemency instead of public disgrace (beat-164, beat-165).",
        key_facts=[
            "Taro deduces Jiro operated the double-banded relay because Yuna's pressure convinced Jiro that refusal would endanger Nimbus-Crown (beat-118, beat-164).",
            "Because Jiro acted out of coerced fear rather than greed, Taro spares him public ruin under a clemency pact (beat-164, beat-165).",
        ],
        partial_criteria="Notes Taro forgave Jiro without explaining Taro's inference regarding Jiro's fear of Cloud-Spire reprisal against the monastery.",
        spans=[
            ("beat-118", "boyhood friend Brother Jiro"),
            ("beat-164", "Yuna's private notes -- watching Jiro break down"),
            ("beat-165", "Following Jiro's honest confession before Abbot Soren and our formal clemency pact"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q4",
        subcategory="order2_mina_reads_borin_expectation_of_condemnation",
        tom_order=2, temporal_band="late",
        question="In Mara's pine courtyard on 22 Raincrest Y114 SA (beat-213), what does Mina recognize about Senator Borin's mental state as he waits silently behind her?",
        gold_answer="Standing barefoot over her late mother's cedar carving bench as her fingertips finish reading the sixth row of Borin's confession tablet, Mina senses from Borin's rigid, silent stance -- hands clasped tightly behind his back with zero self-defense -- that her uncle expects bitter rejection and views himself as an unforgivable coward who abandoned Mara and blind Mina before Gorm's stone-brokers (beat-213). Stepping out calmly to the gate rather than striking him down verbally acknowledges his remorse without cheapening her pain (beat-213).",
        key_facts=[
            "Reading Borin's six-year tablet, Mina senses from his motionless, unexcusing posture that he expects condemnation for yielding to Gorm's threat (beat-213).",
            "She answers his silent expectation of rejection with measured composure at the pine gate (beat-213).",
        ],
        partial_criteria="Notes Mina read Borin's apology tablet without explaining her perception of Borin's silent expectation of rejection.",
        spans=[
            ("beat-213", "offering neither plea nor defense while waiting"),
            ("beat-213", "Coward that I was, I chose kee"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q4",
        subcategory="order3_taro_withholds_galewake_drop_from_oren_for_yuna",
        tom_order=3, temporal_band="early",
        question="In beats 001-002 and 010, explain Taro Windward's third-order reasoning for giving Cloud-Spire liaison Oren Skyhook yesterday's smoothed Zenith Bell average instead of the morning southeast drop.",
        gold_answer="Taro withholds the sharp southeast drop from Oren Skyhook (beat-001) because Taro knows Oren carries every figure straight to Warden Yuna Galehelm, and anticipates that Yuna already suspects Nimbus-Crown's novice keepers are concealing trouble -- meaning if Yuna learns Oren received unverified anomalous logs, she will use them to justify Cloud-Spire's airspace closure before Abbot Soren can verify the Y082 chart with Archivist Kenzo (beat-001, beat-002, beat-010).",
        key_facts=[
            "Taro conceals the sharp morning drop from Oren because he anticipates Oren will relay it to Warden Yuna (beat-001, beat-002).",
            "Taro foresees Yuna would construe raw unverified anomalies as confirmation of monastery failure to lock Cloud-Spire airspace before Soren verifies the Y082 logs (beat-002, beat-010).",
        ],
        partial_criteria="Notes Taro wanted Soren to see the reading before Oren told Yuna without articulating the three-agent epistemic chain (Taro -> Oren -> Yuna).",
        spans=[
            ("beat-001", "Warden Yuna tells the Chamber that your belfrie"),
            ("beat-002", "yesterday's smoothed figures to buy us time"),
            ("beat-010", "Warden Yuna somehow already kne"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q4",
        subcategory="order3_taro_returns_nadira_cipher_tube_unbroken",
        tom_order=3, temporal_band="early",
        question="Why does Taro return Envoy Nadira Ashveil's dropped silver cipher-tube unbroken by Air-Craft draft in beats 059-060, and what third-order inference does that establish between them?",
        gold_answer="When Nadira drops her silver-lined diplomatic falcon tube aboard Starling (beat-059), Taro leaves its crimson wax intact and lifts it back onto her hip-sash on the Directorate stairs (beat-060). Taro anticipates that Nadira knows Master Kuro's Directorate faction watches her loyalties closely and would treat a leaked scroll as treason; by returning it sealed, Taro lets Nadira know that he understands what Kuro expects of her and that she can trust Taro's discretion -- prompting Nadira later to misdirect Sergeant Brann so Taro escapes (beat-060, beat-080).",
        key_facts=[
            "Taro returns Nadira's dropped silver tube with unbroken wax by Air-Craft draft at Directorate Quay (beat-059, beat-060).",
            "He signals to Nadira that he understands her vulnerability under Kuro's surveillance, winning her covert aid when she misdirects Brann in beat-080.",
        ],
        partial_criteria="Notes Taro returned Nadira's tube cleanly to build trust without explaining how Taro modeled Nadira's standing under Kuro's scrutiny.",
        spans=[
            ("beat-060", "Timing a clean, non-lethal Air-Cra"),
            ("beat-080", "trust Envoy Nadira Ashveil's honor without reaching for my staff"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q4",
        subcategory="order3_taro_decoy_timetable_through_double_banded_relay",
        tom_order=3, temporal_band="mid",
        question="On 05 Bellwatch Y112 SA (beat-118, beat-119), why does Taro deliberately send a gentle decoy timetable into the Reedhaven relay knowing Brother Jiro's double-banded peregrines carry intercepts?",
        gold_answer="Having learned from the drift-net dispatch that Brother Jiro's double-banded birds route through Warden Yuna's interceptors (beat-117, beat-118), Taro crafts a plausible decoy timetable on thin linen on 05 Bellwatch Y112 SA (beat-119). Taro reasons that if he cuts off falcon traffic abruptly, Yuna will realize Jiro's cover has been blown and suspect Abbot Soren is hiding something; by feeding a mild decoy schedule, Taro keeps Yuna convinced her covert surveillance still works while shielding Jiro and concealing Tea-Atoll's Fifth Bell secret (beat-118, beat-119).",
        key_facts=[
            "Knowing Jiro's double-banded birds feed Yuna's interceptors (beat-117, beat-118), Taro sends a thin-linen decoy timetable on 05 Bellwatch Y112 SA (beat-119).",
            "He keeps Yuna believing her intercept channel remains undetected so she neither investigates Tea-Atoll nor punishes Jiro and Abbot Soren (beat-119).",
        ],
        partial_criteria="Notes Taro sent a decoy letter via falcon without explaining the three-level deception (Taro -> Jiro -> Yuna's surveillance beliefs).",
        spans=[
            ("beat-118", "knowing my boyhood friend Brother Jiro"),
            ("beat-119", "draft a gentle decoy timetable onto a slim linen slip"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q4",
        subcategory="order3_nadira_misdirects_sergeant_brann_in_glass_arcade",
        tom_order=3, temporal_band="early",
        question="During the Restday Nightwatch sweep in Crucible-Bay's Glass-Blower Arcade (beat-079, beat-080), how does Envoy Nadira Ashveil exploit Sergeant Brann's beliefs about Master Kuro's orders to save Taro's party?",
        gold_answer="Encountering Sergeant Brann's lantern patrol hunting runaway Daria and Taro's companions behind Master Olin's amber crates on 24 Doldrum Y112 SA, Envoy Nadira realizes Brann assumes she shares Master Kuro's urgency to seize the fugitives (beat-079, beat-080). Leveraging that assumption with icy authority, Nadira tells Brann she already saw silhouettes fleeing up the north clay-terraces -- convincing Brann that Kuro's envoy expects immediate northern pursuit while letting Taro, Mina, Renji, and Daria slip cleanly toward Pier Four and Starling (beat-080).",
        key_facts=[
            "Knowing Sergeant Brann expects Kuro's envoy to help catch Daria and Taro, Nadira uses her Directorate rank to send Brann's squad up the north clay-terraces (beat-079, beat-080).",
            "Her misdirection repays Taro's unbroken cipher-tube trust and clears their escape to Starling (beat-080).",
        ],
        partial_criteria="Notes Nadira sent the wardens the wrong way without explaining how she exploited Brann's assumption about her alignment with Kuro.",
        spans=[
            ("beat-079", "SERGEA"),
            ("beat-080", "deliberately misdirects Sergeant Brann's wardens up the north clay-te"),
        ],
    ))

    # --- core_192: 4 Order-1 + 4 Order-2 + 4 Order-3 ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q4",
        subcategory="order1_basalt_clerk_misreads_renji_bamboo_tube",
        tom_order=1, temporal_band="early",
        question="At Lock-Gate Two on 06 Kitebloom Y112 SA (beat-028), what does the Basalt toll-clerk mistakenly believe about Renji Tideweaver's medical supplies and nervous reaction?",
        gold_answer="While inspecting Renji's corked jars of marsh-camphor and boiled reed-bark salve, the Basalt toll-clerk suspects Renji is merely an ordinary River-Canton smuggler dodging liquor or lock-manifest tariffs under the post-Y110 rules -- remaining completely unaware that Renji actually carries an incriminating Y110 Canal Gate Four tally tube tucked behind his sash (beat-028, beat-193).",
        key_facts=[
            "The Basalt clerk mistakes Renji's mist-salve bottles for taxable brandy and suspects routine undeclared lock-manifest dodging (beat-028).",
            "He has no idea Renji is concealing the Y110 bamboo tally tube from Gate Four (beat-028, beat-193).",
        ],
        partial_criteria="Notes the clerk suspected Renji of smuggling without mentioning the Y110 dry-sluice reference and the hidden bamboo tube.",
        spans=[
            ("beat-028", "smell that cork before you tax it like sweet plum-brandy"),
            ("beat-028", "check your personal pouch for undeclared lock-manife"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q4",
        subcategory="order1_kuro_overlooks_old_garren_and_alloy_ledger",
        tom_order=1, temporal_band="early",
        question="During his Ember-Strait pursuit on 27 Doldrum Y112 SA (beat-080, beat-082), what does Master Kuro Slagbane falsely believe about what physical evidence Taro's fugitives actually hold aboard Starling?",
        gold_answer="Chasing Starling across churning Ember-Strait under Furnace-Safety Emergency Warrant Nine, Master Kuro assumes Taro is merely a sixteen-year-old runner carrying forged River-Canton papers and vague hearsay -- unaware that Taro's waterproof satchel already carries Scout Tomas's Y104 triple-flute bolt, Daria's Pit Three alloy scrap, Renji's brazing test notes, and Old Garren's Pier Nine counterweight-slips (beat-080, beat-082).",
        key_facts=[
            "Kuro dismisses Taro's evidence at sea as theatrical rumors held by a young courier on borrowed paper (beat-082).",
            "He does not know Starling already carries the Y104 bolt, Daria's Pit Three ledger, and Old Garren's counterweight data (beat-080, beat-082).",
        ],
        partial_criteria="Notes Kuro underestimated Taro on Ember-Strait without listing the specific evidence he failed to realize was aboard Starling.",
        spans=[
            ("beat-080", "got the triple-flute Year One Hundred and Four bolt dry in Taro's satchel"),
            ("beat-082", "Such theatrical rumors for a sixteen-year-old sky-chart runner"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q4",
        subcategory="order1_captain_harek_deceived_by_forged_silt_pass_ultimatum",
        tom_order=1, temporal_band="late",
        question="On 04 Galewake Y114 SA at Silt-Pass Viaduct (beat-197, beat-198), why do Cloud-Spire's Captain Harek and his wing pilots rig gliders for a dawn strike despite Senator Borin's protests?",
        gold_answer="Having received the crimson-waxed Basalt war-ultimatum planted by the hooded saboteur on 02 Galewake (beat-196), Captain Harek firmly believes Basalt-Terrace secretly ordered border mobilization and that Senator Borin's verbal denials in the hall are diplomatic stalling -- refusing to stand down until Mina exposes the counterfeit tallow-wax seal in open court on 05 Galewake (beat-197, beat-198).",
        key_facts=[
            "Captain Harek believes the crimson-waxed ultimatum is an authentic Basalt mobilization order and dismisses Borin's denials (beat-197).",
            "He stands down only after Mina proves the crimson seal is tallow-wax against Fiona's authentic feldspar seal (beat-198).",
        ],
        partial_criteria="Notes Harek wanted to launch a strike over a forged scroll without mentioning his dismissal of Borin's denials and Mina's beat-198 test.",
        spans=[
            ("beat-197", "Captain Harek and Warden Yuna's captains rig their gliders"),
            ("beat-198", "taps the forged ultimatum's crimson seal"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q4",
        subcategory="order1_orion_blindness_to_kuro_ash_sovereign_network",
        tom_order=1, temporal_band="full_arc",
        question="Why does Guild-Director Orion Cinderhall remain unaware of Master Kuro's clandestine network until 10 Siltfall Y114 SA (beat-141, beat-244, beat-250)?",
        gold_answer="Throughout Y112-Y114 SA, Master Kuro uses his Furnace-Safety Committee chair to intercept incoming harbor logs (even keeping Orion ignorant of why Cinder-Swift failed to report during Raincrest Y113 SA, beat-141) and scrubs Clause Seven from public rolls, leaving Orion sincerely convinced that Crucible-Bay's Directorate operates lawfully until Taro lays Nadira's cipher slate, Daria's ledger, extracted collars, and Garret's tuning-key onto Orion's desk on 10 Siltfall Y114 SA (beat-244, beat-250).",
        key_facts=[
            "Kuro intercepts dispatches such as Cinder-Swift's missing Raincrest logs, keeping Guild-Director Orion blind to his sabotage (beat-141).",
            "Orion only learns the full scope of Kuro's conspiracy when presented physical artifacts in his cedar study on 10 Siltfall Y114 SA (beat-244).",
        ],
        partial_criteria="Notes Orion did not know Kuro was corrupt until beat-244 without citing Kuro's suppression of Cinder-Swift's dispatches.",
        spans=[
            ("beat-141", "Director Orion turned fifty-eight on Ninth Suncrest wondering why *Cinder-Swift* sent zero tariff dispatches"),
            ("beat-244", "lay out Nadira's cipher slate, Daria's Pit Three alloy ledger"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q4",
        subcategory="order2_taro_reads_yuna_grief_behind_strictness",
        tom_order=2, temporal_band="early",
        question="Peering down through Archivist Kenzo's louvers on 09 Galewake Y112 SA (beat-011), what second-order insight does Taro gain into Warden Yuna Galehelm's motives?",
        gold_answer="Seeing Warden Yuna tug unconsciously at the frayed dull ochre flight-scarf knotted around her bracer while inspecting High-Pinion's bridge patrol, Taro grasps that Yuna's rigid border paranoia is not bureaucratic cruelty -- she genuinely believes relentless patrols prevent another senseless mountain death like her sister Hina's Y106 crash (beat-011).",
        key_facts=[
            "Through Kenzo's louvers on 09 Galewake Y112 SA, Taro watches Yuna tug her frayed ochre wrist-scarf (beat-011).",
            "He realizes she truly believes harsh border policing protects pilots from suffering her sister Hina's fate (beat-011).",
        ],
        partial_criteria="Notes Taro saw Yuna's ochre scarf without explaining what he inferred about how Yuna views her own border strictness.",
        spans=[
            ("beat-011", "Yuna is not a tyrant sitting on a marble chair; she is a grieving older sister"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q4",
        subcategory="order2_factor_corin_assumes_tea_atoll_accepts_charter",
        tom_order=2, temporal_band="early",
        question="On 20 Amberwind Y112 SA at Neutral Tea-Atoll (beat-093, beat-095), what does Factor Corin Grate wrongly assume about Master Bren and Taro's perceptions of his 'Basalt spice-traders' cover?",
        gold_answer="Climbing Bren's terrace steps waving a dull charcoal-wax charter, Factor Corin Grate confidently believes the isolated tea-roaster and four stranded teenagers accept his Basalt merchant cover as genuine -- remaining oblivious until Mina taps the dead wax with her tuning-chisel that his targets already spotted his high-tin calibration piece aboard Saffron-Finch two days earlier (beat-091, beat-093, beat-094).",
        key_facts=[
            "Factor Corin assumes Bren and the youths accept his forged Basalt charter as genuine on 20 Amberwind Y112 SA (beat-093).",
            "He does not know Mina and Taro already inspected Saffron-Finch's hold on 16 Amberwind and immediately spot the dull counterfeit wax (beat-091, beat-093).",
        ],
        partial_criteria="Notes Corin posed as a spice trader on Tea-Atoll without mentioning what he assumed the youths believed or their prior discovery in beat-091.",
        spans=[
            ("beat-091", "wearing Basalt spice-flags with a high-tin D-flat calibration piece"),
            ("beat-093", "waving a charcoal-wax Basalt-Terrace charter"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q4",
        subcategory="order2_taro_anticipates_hideo_and_republic_fears_over_kuro",
        tom_order=2, temporal_band="mid",
        question="In Tide-Assembly Hall on 19 Suncrest Y113 SA (beat-148), what second-order fear drives Canal-Warden Hideo's demand for public condemnation, and why does Taro warn against it?",
        gold_answer="Elderly Canal-Warden Hideo fears that unless Envoy Nadira immediately denounces Master Kuro on Crucible-Bay's public piers, Hearth-Foundry citizens will assume River-Canton quietly bowed to Crucible-Bay bullying (beat-148). Taro counters by reading how Crucible-Bay's guilds think: public accusations without Guild-Director Orion's private audit would let Kuro convince Crucible-Bay's populace that Nadira was coerced by Reedhaven, hardening public hostility instead of exposing him (beat-148).",
        key_facts=[
            "Hideo worries Reedhaven will look weak unless Nadira denounces Kuro openly upon landing in Crucible-Bay (beat-148).",
            "Taro warns that without Orion's private audit, Kuro can persuade Crucible-Bay guilds that Nadira is speaking under foreign duress (beat-148).",
        ],
        partial_criteria="Notes Hideo wanted public denunciation and Taro opposed it without stating both characters' readings of public perception.",
        spans=[
            ("beat-148", "Denouncing Master Kuro loudly on Crucible-Bay's main pier"),
            ("beat-148", "Master Kuro paints her as a coerced hostage"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q4",
        subcategory="order2_nadira_reads_kuro_belief_in_leverage",
        tom_order=2, temporal_band="late",
        question="On 14 Galewake Y115 SA (beat-290) and 18 Galewake Y115 SA (beat-297), what does Envoy Nadira recognize about Master Kuro's persistent self-deception regarding the approaching delegations?",
        gold_answer="Confiding in Taro on the eve of the Convergence (beat-290), Nadira admits she spent three days hoping Uncle Kuro understood he was outmatched -- yet realizes Kuro still genuinely believes he holds supreme leverage over all four republics so long as he stands solo over the Astrolabe collar with Hearth-Foundry's stolen Ingot (beat-290, beat-291). Only after hearing five blended bells ring in daylight and seeing Nadira present her ash-cipher ledger does Kuro abandon his illusion that buried bronze alone stabilizes the sky (beat-297).",
        key_facts=[
            "Nadira realizes Kuro refuses to yield willingly because he still believes his solo control over the stolen Ingot and Astrolabe forces submission (beat-290, beat-291).",
            "Her quiet Conclave appeal and cipher notebook finally break Kuro's belief that buried dampers alone hold the continent together (beat-297).",
        ],
        partial_criteria="Notes Nadira hoped Kuro would surrender without explaining Kuro's belief in his own leverage or how the Conclave shifts him.",
        spans=[
            ("beat-290", "kept telling myself that if enough honest delegations stood before him"),
            ("beat-297", "heard five blended voices ring cleaner across four valleys"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q4",
        subcategory="order3_taro_anticipates_kuro_spin_on_nadira_hostage_claim",
        tom_order=3, temporal_band="mid",
        question="In beat-148, what three-level political calculation leads Taro to reject Canal-Warden Hideo's demand that Envoy Nadira denounce Master Kuro on Crucible-Bay's public pier?",
        gold_answer="Taro calculates across three levels of belief: Hideo wants Nadira to accuse Kuro publicly so Reedhaven's Assembly sees swift justice; however, Taro knows Master Kuro anticipates public foreign outrage and would immediately tell Guild-Director Orion and Crucible-Bay's dock guilds that River-Canton coerced Nadira into slandering her own uncle -- trapping Orion into defending Kuro so the guilds do not think Orion surrendered sovereignty to Reedhaven (beat-148). Therefore, Taro protects Nadira's silent return with verified sealed depositions for a private audit first (beat-148, beat-149).",
        key_facts=[
            "Taro sees that if Nadira accuses Kuro publicly on Pier Four as Hideo urges, Kuro will convince Orion and the guilds that River-Canton coerced Nadira (beat-148).",
            "That would force Orion to reject the accusations to prove Crucible-Bay is not bowing to foreign pressure, so Taro opts for sealed private depositions instead (beat-148, beat-149).",
        ],
        partial_criteria="Notes Taro favored a quiet audit over public accusation without explaining how Kuro would manipulate Orion's and the guilds' beliefs about Nadira.",
        spans=[
            ("beat-148", "before Guild-Director Orion holds verified"),
            ("beat-148", "locks Crucible"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q4",
        subcategory="order3_jiro_and_taro_deceive_occupying_stokers_on_astrolabe",
        tom_order=3, temporal_band="late",
        question="In beats 275 and 281-282, how do Taro and Brother Jiro coordinate encrypted dispatches and the smuggled Astrolabe rubbing to exploit what Kuro's occupying stokers believe Abbot Soren and Jiro know?",
        gold_answer="During Kuro's occupation of Nimbus-Crown, Kuro's stokers keep Abbot Soren and Brother Jiro inside the monastery assuming both monks remain blind to the Astrolabe's hidden lower gearing and isolated from Taro's approaching expedition (beat-275, beat-281). Exploiting that blind spot, Taro sends a clean merchant-coded parchment on a single-banded winter ridge pigeon on 26 Snowspire Y114 SA so stoker sentries pass it as routine supply traffic (beat-275), enabling Jiro to slip out a mulberry-tissue charcoal rubbing of the lower Astrolabe teeth without arousing suspicion that Taro's five-envoy wing now knows the Third Detent drops straight into the Fifth Bell plinth (beat-281, beat-282).",
        key_facts=[
            "Assuming Jiro and Soren are harmlessly ignorant, Kuro's stokers let routine single-banded merchant-coded pigeons pass (beat-275).",
            "Jiro exploits their complacency to smuggle out his mulberry-tissue charcoal rubbing, letting Taro's team decode the 45-27-15 gear link before Kuro realizes they know (beat-281, beat-282).",
        ],
        partial_criteria="Mentions Taro's coded pigeon and Jiro's smuggled rubbing without explaining how they exploited the stokers' assumptions about Jiro's ignorance.",
        spans=[
            ("beat-275", "clean merchant-coded parchment cipher inside Silt-Pass Falcon Loft"),
            ("beat-281", "single-banded winter"),
            ("beat-282", "Jiro's lower drop-spindle meets the hollow core"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q4",
        subcategory="order3_kuro_misjudges_trio_knowledge_of_third_detent_in_belfry",
        tom_order=3, temporal_band="late",
        question="At Zenith Bell on 15 Galewake Y115 SA (beat-291, beat-293), what fatal third-order miscalculation does Master Kuro make inside Nimbus-Crown's Master Belfry Rotunda?",
        gold_answer="Standing over the Astrolabe with the stolen Hearth Ingot poised above the central furnace slot, Master Kuro acts on the belief that Taro and the four delegations still assume the Astrolabe's sticking Third Detent is a broken relic -- unaware that Jiro's smuggled rubbing allowed Daria, Mina, and Taro to map its 45-27-15 bevel coupling to the Fifth Bell plinth (beat-282, beat-291). Because Kuro thinks his opponents cannot bypass the collar mechanically, he leaves the Astrolabe wheel unguarded long enough for Taro to slam it past the 45-degree spring catch onto Notch Three and neutralize his cascade surge (beat-293, beat-294).",
        key_facts=[
            "Kuro assumes Taro and the envoys think the Third Detent is merely stuck and do not know it couples directly to the Fifth Bell plinth (beat-282, beat-291).",
            "That false confidence lets Taro force the wheel past its 45-degree spring onto Notch Three during the Zenith Bell climax (beat-293).",
        ],
        partial_criteria="Notes Kuro failed to stop Taro from using the Astrolabe without explaining Kuro's false belief about what Taro knew regarding Notch Three.",
        spans=[
            ("beat-291", "bronze tongs poised one inch above the central furnace slot"),
            ("beat-293", "slams the Master Wind-Astrolabe wheel past the tempered bronze leaf-spring"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q4",
        subcategory="order3_double_ledger_clemency_masking_intercepts_from_yuna",
        tom_order=3, temporal_band="mid",
        question="On 24 Doldrum Y113 SA (beat-164, beat-165), why do Taro and Abbot Soren convert Brother Jiro's Falcon Roost into a double-ledger secure relay instead of immediately halting all double-banded dispatches to High-Pinion?",
        gold_answer="After Jiro confesses and shows Warden Yuna's private notes (beat-164), Taro and Abbot Soren realize that if double-banded traffic stops abruptly, Warden Yuna will immediately deduce Abbot Soren discovered her covert channel and push Cloud-Spire's Council to close sky-lanes against Nimbus-Crown (beat-165). By keeping a clean outer double-ledger facade while routing verified Accord intelligence through a secure secondary channel, Soren and Taro let Yuna believe her roost surveillance remains intact while neutralizing her intelligence advantage (beat-165).",
        key_facts=[
            "Taro and Soren realize abruptly severing Jiro's double-banded line would alert Warden Yuna that Soren exposed her spy network (beat-164, beat-165).",
            "Converting the roost into a double-ledger secure relay preserves Yuna's illusion of uncompromised oversight while protecting Nimbus-Crown (beat-165).",
        ],
        partial_criteria="Notes Taro and Soren gave Jiro clemency and set up a double-ledger relay without explaining what Yuna was meant to believe about her channel.",
        spans=[
            ("beat-164", "Yuna's private notes"),
            ("beat-165", "turning the double-banded peregrine"),
        ],
    ))
    return items


def build_q5(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q5",
        subcategory="taro_novice_courier_to_exchange_guide",
        temporal_band="full_arc",
        question="Trace Taro Windward's formal rank and diplomatic title transitions from Nimbus-Crown novice courier (beat-001, beat-003) through Accredited Envoy (beat-170) to his final Clause Seven appointment (beat-299).",
        gold_answer="Taro begins on 04 Galewake Y112 SA as an unaccredited sixteen-year-old Nimbus-Crown novice apprentice sent south disguised as an ordinary courier (beat-001, beat-003, beat-008). On 12 Siltfall Y113 SA in the Four Belfries courtyard, Abbot Soren formally invests Taro with the sash of Accredited Envoy of Nimbus-Crown Sky-Monastery -- granting diplomatic sanctuary invoked before Durn-Crag's Senate (beat-170, beat-179). Following the Y115 Accord ratification, Soren offers Taro the Senior Cartographer Mantle on 22 Galewake Y115 SA, which Taro gratefully declines in favor of Brother Jiro, accepting instead the Inaugural Guide Commission of Clause Seven's Youth Cartographer Exchange sealed by all four republics (beat-299, beat-300).",
        key_facts=[
            "Taro begins in Y112 SA as an unaccredited 16-year-old Nimbus-Crown novice courier (beat-001, beat-003, beat-008).",
            "Abbot Soren invests him as Accredited Envoy of Nimbus-Crown on 12 Siltfall Y113 SA (beat-170).",
            "On 22 Galewake Y115 SA, he declines Nimbus-Crown's Senior Cartographer Mantle and receives the Inaugural Guide Commission of Clause Seven's Youth Exchange (beat-299).",
        ],
        partial_criteria="Tracks Taro rising from novice to Envoy without noting his beat-299 refusal of the Senior Mantle and acceptance of the Youth Exchange Commission.",
        spans=[
            ("beat-008", "look like an ordinary apprentice courier"),
            ("beat-170", "formally invests me as Accredited Envoy of Nimbus-Crown Sky-Monastery"),
            ("beat-299", "Inaugural Guide Commission of Clause Seven's Youth Cartographer Exchange"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q5",
        subcategory="mina_omitted_niece_to_basalt_keystone_custodian",
        temporal_band="full_arc",
        question="Trace Mina Stonehand's legal standing and civic rank from her omission from Durn-Crag's Senate ledger (beat-033, beat-213) to Basalt-Terrace's accredited Keystone custodian and Accord co-signatory (beat-214, beat-294, beat-295, beat-298).",
        gold_answer="Until Y114 SA, Mina Stonehand -- Senator Borin's blind niece through his late sister Mara -- lived excluded from Durn-Crag's official Senate ledger after Gorm's stone-brokers intimidated Borin six years earlier (beat-033, beat-213). Following Mina's Senate testimony and Shaft Nine bravery, Basalt-Terrace formally accredits her on 22 Raincrest Y114 SA as official custodian of Basalt Keystone Shard Alpha before statutory Senate witnesses (beat-214). On 15 Galewake Y115 SA, Mina co-seats Basalt's Keystone alongside Borin at Zenith Bell (beat-294), signs Clause Seven as Basalt-Terrace co-signatory (beat-295), and helps lead Durn-Crag's newly chartered Stone-and-Wind Academy (beat-298).",
        key_facts=[
            "Mina was excluded from Durn-Crag's Senate ledger for six years after Gorm pressured Senator Borin (beat-213).",
            "She becomes accredited custodian of Basalt Keystone Shard Alpha on 22 Raincrest Y114 SA (beat-214) and serves as Basalt's co-signatory on 15 Galewake Y115 SA (beat-294, beat-295).",
        ],
        partial_criteria="Notes Mina went from outsider to Keystone bearer without mentioning her formal six-year Senate ledger omission and beat-295 co-signatory status.",
        spans=[
            ("beat-213", "strip our family guild seat if I brought Mara's craft-house and blind Mina onto the Senate ledger"),
            ("beat-214", "formally entrust its veined lodestone Keystone Shard into Mina's accred"),
            ("beat-295", "MINA STONEHAND (20) for Basalt-Terrace"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q5",
        subcategory="renji_unregistered_medic_to_river_canton_keystone_bearer",
        temporal_band="full_arc",
        question="Trace Renji Tideweaver's social and legal trajectory from fugitive Gate Four clerk and unlicensed hydro-medic (beat-028, beat-193) to sworn River Keystone Chalice custodian (beat-271, beat-294, beat-295).",
        gold_answer="When first met at Lock-Gate Two on 06 Kitebloom Y112 SA, Renji is an unlicensed wandering hydro-medic hiding a coerced Y110 Gate Four seal (beat-028). At Silt-Pass's Four-Border Tribunal on 19 Snowspire Y113 SA, Renji publicly waives all Accord immunity and age-statute protections to confess under four-republic oath (beat-193). Exonerated by his candor and heroic Basin Four eclipse defense (beat-145, beat-195), Renji rises to trusted sovereign representative when Tide-Chancellor Meilin places the celadon River Keystone Chalice into his formal custody at Pilgrim Pier on 14 Snowspire Y114 SA (beat-271), qualifying him to co-seat the East plinth and sign Clause Seven for River-Canton (beat-294, beat-295).",
        key_facts=[
            "Renji starts as a wandering hydro-medic concealing his coerced Y110 Gate Four tally (beat-028, beat-193).",
            "After waiving immunity at the Silt-Pass Tribunal (beat-193), he receives formal custody of River-Canton's celadon Chalice on 14 Snowspire Y114 SA (beat-271) and co-seats it at Nimbus-Crown (beat-294).",
        ],
        partial_criteria="Notes Renji confessed his Y110 error and carried River-Canton's Chalice without citing his beat-193 immunity waiver and beat-271 Pilgrim Pier investiture.",
        spans=[
            ("beat-193", "waive every Accord immunity and every age-statute loophole"),
            ("beat-271", "places the celadon River Keystone Chalice into Renji's custody"),
            ("beat-294", "RENJI TIDEWEAVER (21) and TIDE-CHANCELLOR MEILIN REED (54) lift River-Canton's celadon River Keystone Chalice"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q5",
        subcategory="daria_runaway_apprentice_to_accredited_foundry_envoy",
        temporal_band="full_arc",
        question="Trace Daria Kilnspark's rank and status ascent from docked runaway Slagbane apprentice (beat-077, beat-079) to Accredited Hearth-Foundry Envoy (beat-207, beat-250, beat-294, beat-295).",
        gold_answer="Docked three weeks' stipend by Kuro's guild-wardens and hunted as an undocumented fugitive through Crucible-Bay's Glass-Blower Arcade in Doldrum Y112 SA (beat-077, beat-079), Daria achieves protected witness standing in Durn-Crag under Nimbus-Crown sanctuary (beat-179) and breaks twenty years of isolation on 14 Kitebloom Y114 SA as the first Hearth-Foundry craft-hand to address Basalt-Terrace's Quarry-Senate (beat-207). Following her Ash-Eclipse heroism on Pier Nine, Guild-Director Orion invests Daria with Crucible-Bay's woven crimson-and-bronze envoy sash on 18 Siltfall Y114 SA (beat-250), empowering her to cast the Fifth Bell (beat-260) and co-seat Hearth-Foundry's recovered Keystone Ingot at Nimbus-Crown (beat-294, beat-295).",
        key_facts=[
            "Daria begins as a hunted runaway apprentice docked three weeks' stipend by Kuro's wardens (beat-077, beat-079).",
            "She becomes the first Hearth-Foundry craft-hand to address Durn-Crag's Senate in 20 years (beat-207), receives a crimson-and-bronze envoy sash from Orion (beat-250), and co-seats Hearth's Ingot (beat-294).",
        ],
        partial_criteria="Notes Daria went from runaway apprentice to Foundry envoy without citing her 20-year Quarry-Senate milestone (beat-207) or Orion's beat-250 sash investiture.",
        spans=[
            ("beat-077", "docked three weeks' stipend in Kitebloom"),
            ("beat-207", "first Hearth-Foundry craft-hand in twenty year"),
            ("beat-250", "lifting two richly woven crimson-and-bronze envoy sashes"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q5",
        subcategory="brother_jiro_subordinate_keeper_to_monastery_steward",
        temporal_band="full_arc",
        question="Trace Brother Jiro Bellkeeper's station inside Nimbus-Crown Sky-Monastery from pressured junior bellkeeper (beat-004, beat-006) through clemency-protected relay keeper (beat-165) to Abbot Soren's designated Senior Cartographer successor (beat-299).",
        gold_answer="Brother Jiro starts Book 1 at age 17 tending Nimbus-Crown's capstan and peregrines under secret fear of Warden Yuna's double-banded coercion (beat-004, beat-006). After breaking down and opening his falconry band register to Taro and Abbot Soren on 21 Doldrum Y113 SA (beat-164), Jiro receives formal clemency and is entrusted with running Nimbus-Crown's double-ledger secure relay (beat-165). Having risked Kuro's stoker garrison to smuggle out the lower Astrolabe rubbing (beat-281), twenty-year-old Brother Jiro receives Abbot Soren's approval on 22 Galewake Y115 SA when Taro steps aside so Jiro assumes Nimbus-Crown's Senior Cartographer Mantle, Falcon Roost, and Fifth Bell stewardship (beat-299).",
        key_facts=[
            "Jiro moves from compromised junior bellkeeper (beat-006) to pardoned custodian of Nimbus-Crown's double-ledger relay on 24 Doldrum Y113 SA (beat-165).",
            "After smuggling the Astrolabe rubbing under occupation (beat-281), he is designated successor to the monastery's Falcon Roost and Fifth Bell stewardship on 22 Galewake Y115 SA (beat-299).",
        ],
        partial_criteria="Notes Jiro was forgiven and succeeded Soren's cloister role without mentioning the beat-165 double-ledger relay or beat-299 Fifth Bell stewardship.",
        spans=[
            ("beat-165", "double-ledger secure relay"),
            ("beat-299", "Keep your senior cloister chair waiting for Brother Jiro"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q5",
        subcategory="kuro_slagbane_council_oligarch_to_conclave_penitent",
        temporal_band="full_arc",
        question="Trace Chief Bell-Master Kuro Slagbane's collapse in civic rank from Crucible-Bay's dominant Furnace-Safety Chair (beat-064) to stripped fugitive (beat-250) and unchained Conclave detainee (beat-297).",
        gold_answer="In Suncrest Y112 SA, Chief Bell-Master Kuro commands Crucible-Bay's Furnace-Safety Committee from within the seven-member Guild-Directorate, issuing harbor warrants at will (beat-064, beat-082). Exposed by Nadira's cipher slate and Daria's ledger on 10 Siltfall Y114 SA (beat-244), Kuro loses all six faithful Directorate seats in a 6-0 vote on 18 Siltfall after stealing the Hearth Keystone Ingot and fleeing across Ash-Gorge (beat-249, beat-250). Disarmed atop occupied Nimbus-Crown at Zenith Bell on 15 Galewake Y115 SA (beat-292), Kuro sits unshackled at the foot of the Conclave table on 18 Galewake, surrendering every Ash-Sovereign Circle holding for civic restitution and returning to Crucible-Bay under joint Cloud-Spire and Hearth-Foundry custody (beat-297).",
        key_facts=[
            "Kuro falls from Furnace-Safety Chair (beat-064) to stripped outlaw after stealing the Ingot and losing the Directorate 6-0 (beat-249, beat-250).",
            "Disarmed at Nimbus-Crown (beat-292), he surrenders all Circle holdings and returns to Crucible-Bay under joint Cloud-Spire and Hearth-Foundry custody (beat-297).",
        ],
        partial_criteria="Tracks Kuro's downfall from Bell-Master to prisoner without noting the 6-0 Directorate vote or joint Cloud-Spire/Hearth-Foundry custody.",
        spans=[
            ("beat-064", "Chief Bell-Master Kuro Slagbane"),
            ("beat-250", "six faithful voting chairs of Hearth-Foundry's Guild-Directorate cast six Ayes to zero"),
            ("beat-297", "returns under joint Cloud-Spire and Hearth-Foundry"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q5",
        subcategory="nadira_ashveil_subordinate_envoy_to_lead_foundry_signatory",
        temporal_band="full_arc",
        question="Trace Envoy Nadira Ashveil's official standing within Hearth-Foundry from constrained junior diplomat (beat-058, beat-141) to Lead Hearth-Foundry Envoy and Accord co-signatory (beat-250, beat-295).",
        gold_answer="Originally dispatched under Crucible-Bay's Directorate banner while her uncle Master Kuro controlled Furnace-Safety warrants and intercepted harbor dispatches (beat-058, beat-141), Nadira operates as an isolated undercover ally across Reedhaven and Ash-Gorge (beat-149, beat-241). After her Vault Three defense and Kuro's flight, Guild-Director Orion formally re-invests Nadira alongside Daria with a crimson-and-bronze envoy sash on 18 Siltfall Y114 SA (beat-250), placing her at the front of Crucible-Bay's delegation at Nimbus-Crown to seat Hearth-Foundry's Ingot and countersign Clause Seven (beat-294, beat-295).",
        key_facts=[
            "Nadira begins as a subordinate Directorate envoy under Uncle Kuro's shadow (beat-058, beat-141) and risks her post supplying secret evidence (beat-241, beat-249).",
            "Orion re-invests her with a crimson-and-bronze envoy sash on 18 Siltfall Y114 SA (beat-250), making her Hearth-Foundry's co-signatory at Nimbus-Crown (beat-294, beat-295).",
        ],
        partial_criteria="Notes Nadira became a top Hearth-Foundry envoy without citing Orion's beat-250 sash award or her Vault Three loyalty test.",
        spans=[
            ("beat-058", "Envoy Nadira Ashveil boards Starling under Hearth-Foundry's diplomatic pennant"),
            ("beat-250", "crimson-and-bronze envoy sashes"),
            ("beat-294", "DARIA KILNSPARK (19) and ENVOY NADIRA ASHVEIL (26)"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q5",
        subcategory="joren_kilnspark_posthumous_exoneration_and_seal_restoration",
        temporal_band="full_arc",
        question="How does the public reputation and guild standing of Daria's late father, Master-Wright Joren Kilnspark, change between Book 2 (beat-077, beat-079) and Book 6 (beat-250, beat-261)?",
        gold_answer="While alive, Joren Kilnspark earned quiet neighborhood respect from artisans like Master Halen Claywheel (beat-079), yet after Pit Three's closure Kuro's circle smeared his memory and left young smiths whispering his name only in secret (beat-077, beat-250). Once Daria's testimony and the Ash Eclipse expose Kuro's treason, twenty furnace apprentices openly honor Joren in Directorate Grand Hall (beat-250), and Guild-Director Orion sends certified copies of Joren Kilnspark's restored master-wright guild seal on Crucible-Bay's Directorate roll to Daria by 11 Frostveil Y114 SA (beat-261).",
        key_facts=[
            "Kuro's regime tarnished deceased Old Joren Kilnspark's name, leaving furnace apprentices afraid to speak it openly (beat-077, beat-250).",
            "Following the 18 Siltfall Y114 SA Directorate vote (beat-250), Orion formally restores Joren's master-wright guild seal onto Crucible-Bay's Directorate roll (beat-261).",
        ],
        partial_criteria="Notes Daria's father was cleared after his death without mentioning the whispering apprentices in beat-250 and the restored guild seal in beat-261.",
        spans=[
            ("beat-250", "twenty young smiths spent two lonely years whispering her father's name"),
            ("beat-261", "your father's restored master-wright guild seal from Crucible-Bay's Directorate roll"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q5",
        subcategory="haru_saltwake_smugglers_pilot_to_four_republic_carrier",
        temporal_band="full_arc",
        question="Trace Captain Haru Saltwake's standing across port authorities from unregistered smuggler-slip pilot (beat-032, beat-066) to accredited Four-Republic Fifth Bell transport captain (beat-265, beat-270, beat-297).",
        gold_answer="First encountered guiding Starling into Reedhaven's unregistered Smugglers' Reed-Slip to dodge Tide-Assembly dock-clerks (beat-032), Captain Haru carries a past stain of hauling unmarked Pier Nine silver to fix the orphanage roof (beat-066). By Book 4 he sails openly under Chancellor Meilin's diplomatic escort banner to Silt-Pass (beat-188); in Book 6 he is entrusted with carrying the 180-pound Fifth Bell across Ember-Strait (beat-265), cleared through Reedhaven's outer lock by Chancellor Meilin's ice-breakers (beat-270), and formally honored by River-Canton's Conclave restitution grant for his harbor orphans (beat-297).",
        key_facts=[
            "Haru begins as an unregistered pilot mooring at Smugglers' Reed-Slip with a secret Pier Nine smuggling past (beat-032, beat-066).",
            "He becomes Chancellor Meilin's trusted diplomatic pilot (beat-188), carries the Fifth Bell (beat-265, beat-270), and wins Conclave restitution for his orphans (beat-297).",
        ],
        partial_criteria="Notes Haru went from smuggler to respected Fifth Bell captain without mentioning his beat-188 official escort role or beat-297 restitution.",
        spans=[
            ("beat-032", "quiet unregistered mooring at Smugglers' Reed-Slip"),
            ("beat-188", "Chancellor Meilin Reed sails up-canal escorted by Captain Haru's Starling"),
            ("beat-270", "Chancellor Meilin's iron-shod canal ice-breakers surge out"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q5",
        subcategory="bren_emberpalm_reclusive_tea_roaster_to_master_founder",
        temporal_band="mid",
        question="How does Master Bren Emberpalm's public and diplomatic identity evolve from isolated Neutral Tea-Atoll camellia roaster (beat-087, beat-096) to recognized Fifth Bell master founder (beat-254, beat-265, beat-295)?",
        gold_answer="For thirty years after leaving Crucible-Bay, Bren Emberpalm masked his status as a master bell-founder behind an ordinary camellia tea-roaster's life on Neutral Tea-Atoll, hiding the Fifth Bell Casting-Mold beneath his hearthstone (beat-087, beat-096). Only after the four youths earn his trust (beat-096) and Crucible-Bay falls to crisis in Amberwind Y114 SA does Taro reveal Bren's survival inside Guild-Director Orion's vault (beat-254), transforming Bren's neutral island into the Four-Republic casting yard where he supervises the Fifth Bell pour (beat-260) and receives public tribute upon Clause Seven's ratification (beat-295).",
        key_facts=[
            "Bren conceals his Hearth-Foundry past for 30 winters as an ordinary Tea-Atoll tea-roaster (beat-087, beat-096).",
            "Taro reveals his survival to Director Orion on 20 Amberwind Y114 SA (beat-254), restoring Bren's stature as the master founder of the Fifth Bell (beat-260, beat-295).",
        ],
        partial_criteria="Identifies Bren as an exiled bell-founder turned tea-roaster without noting Taro's beat-254 revelation to Orion and beat-295 public tribute.",
        spans=[
            ("beat-096", "For thirty winters since I walked out of Crucible-Bay"),
            ("beat-254", "reveal Master Bren Emberpalm's survival on Tea-Atoll"),
            ("beat-295", "Tell Captain Haru down at Silt-Pass slipway and Master Bren on Cinder-Shoal Cove"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q5",
        subcategory="koji_marshward_dock_agitator_to_detained_conspirator",
        temporal_band="mid",
        question="What happens to Reedhaven dockside organizer Koji Marshward's standing between 13 Galewake Y113 SA and 18 Galewake Y113 SA (beat-122, beat-123, beat-125)?",
        gold_answer="In early Galewake Y113 SA, Koji Marshward acts as an influential Reedhaven market whisperer, spreading anti-Basalt quarry-lime rumors (beat-122) until rallying dockworkers with boat-hooks and rigging-axes to cut Basalt barley barges loose at Willow-Bend Quay on 14 Galewake (beat-123). After Taro's Gauge Basin Three test disproves his claims on 16 Galewake (beat-124), Lock-Master Goro's watchers track Koji slipping over a back-canal footbridge on 18 Galewake, where Taro's team apprehends him non-lethally into Goro's custody (beat-125).",
        key_facts=[
            "Koji Marshward spreads anti-Basalt rumors (beat-122) and leads an armed dock-mob to cut loose barley barges on 14 Galewake Y113 SA (beat-123).",
            "Discredited at Gauge Basin Three (beat-124), he is intercepted on a back-canal footbridge and placed in Lock-Master Goro's watch-house on 18 Galewake (beat-125).",
        ],
        partial_criteria="Notes Koji stirred up Reedhaven dockworkers and was caught without citing the barley barge attack, Basin Three refutation, and Goro's watch-house.",
        spans=[
            ("beat-123", "Koji Marshward's agitated dockside crowd marches forward"),
            ("beat-125", "Koji Marshward slipping across a quiet cedar footbridge"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q5",
        subcategory="tamas_harek_and_garret_ash_oar_conspirator_detentions",
        temporal_band="late",
        question="Compare the legal capture and custody outcomes of Senior Clerk Tamas (beat-149), courier Harek (beat-199), and saboteur Garret Ash-Oar (beat-224, beat-225).",
        gold_answer="Each of Master Kuro's operational field agents is neutralized bloodlessly into lawful custody: following the Basin Four eclipse, Envoy Nadira sails back aboard Cinder-Swift on 20 Suncrest Y113 SA holding Senior Clerk Tamas confined comfortably under two Tide-Assembly harbor marshals (beat-149); on 06 Galewake Y114 SA at Silt-Pass, Magistrate Fiona, Renji, and Haru detain fleeing tallow-wax courier Harek unscathed on barley-sacks beside Lock-Gate Two (beat-199); and on 09 Doldrum Y114 SA at High-Pinion, Taro drops saboteur Garret Ash-Oar unharmed into the safety net-deck for detention and confession before the Council of Thermals (beat-224, beat-225).",
        key_facts=[
            "Senior Clerk Tamas is held under two Tide-Assembly marshals aboard Cinder-Swift (beat-149).",
            "Courier Harek is captured alive on barley-sacks at Silt-Pass (beat-199), and Garret Ash-Oar is shackled unharmed after landing in High-Pinion's safety net (beat-224, beat-225).",
        ],
        partial_criteria="Names at least two captured agents without specifying all three (Tamas, Harek, Garret Ash-Oar) and their respective jurisdictions.",
        spans=[
            ("beat-149", "Senior Clerk Tamas remains comfortably yet firmly secured"),
            ("beat-199", "Harek's tallow-wax forgery"),
            ("beat-224", "drag the unharmed saboteur clear and snap rawhide shackle"),
        ],
    ))

    # --- core_192 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q5",
        subcategory="tessa_marl_sidelined_engineer_to_sworn_guild_inspector",
        temporal_band="full_arc",
        question="Trace Forewoman Tessa Marl's institutional standing in Durn-Crag from covert subterranean ally (beat-024) to sworn Quarry-Guild safety leader and academy architect (beat-179, beat-208, beat-296, beat-298).",
        gold_answer="In Galewake Y112 SA, Forewoman Tessa Marl operates below political radar, slipping Taro down back ventilation stairs into Shaft Nine while Senator Borin's wardens monitor the upper studio (beat-024). By 20 Amberwind Y113 SA, Tessa leads a sworn Quarry-Guild safety crew inspecting Shaft Nine's cracked pillars under Senate authority (beat-179), testifies formally with twelve-month spools before the Quarry-Senate on 18 Kitebloom Y114 SA (beat-208), and closes the chronicle on 20 Galewake Y115 SA sealing Nimbus-Crown's healed plinth (beat-296) and helping launch Durn-Crag's Stone-and-Wind Academy (beat-298).",
        key_facts=[
            "Tessa begins bypassing Borin's upper wardens secretly in Shaft Nine (beat-024) before heading a sworn Quarry-Guild safety inspection crew in beat-179.",
            "She presents her 12-month seismographs to the Senate (beat-208) and co-architects Durn-Crag's Stone-and-Wind Academy (beat-296, beat-298).",
        ],
        partial_criteria="Notes Tessa went from quarry forewoman to Senate witness without citing her covert beat-024 start or beat-298 academy role.",
        spans=[
            ("beat-024", "Slipping down the stone ventilation stairs with Forewoman Tessa Marl"),
            ("beat-179", "sworn Quarry-Guild safety crew down Shaft Nine"),
            ("beat-298", "Senator Borin, Chancellor Meilin"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q5",
        subcategory="yuna_galehelm_border_hardliner_to_accord_guarantor",
        temporal_band="full_arc",
        question="Trace Sky-Warden Yuna Galehelm's military and political role from strict High-Pinion blockade commander (beat-011, beat-012) to peacetime Accord co-signatory (beat-229, beat-286, beat-295).",
        gold_answer="At the opening of Book 1, Sky-Warden Yuna commands Cloud-Spire's patrol squadrons under strict closure orders, intercepting couriers on Wind-Harp Bridge (beat-011, beat-012) and running double-banded roost surveillance (beat-164). Shaken by Nori's rescue and the truth of Hina's Y106 bolt, Yuna publicly surrenders her six-year closure policy before High-Pinion's Council of Thermals on 17 Doldrum Y114 SA (beat-229). Thereafter she leads Cloud-Spire's thirty-glider armada carrying the Fifth Bell north (beat-286), isolates Kuro's stokers bloodlessly with Squadron Two (beat-291), and signs Clause Seven alongside Archivist Kenzo on 15 Galewake Y115 SA (beat-294, beat-295).",
        key_facts=[
            "Yuna shifts from enforcing Cloud-Spire's strict patrol closure (beat-012) to voluntarily reversing her six-year policy before the Council on 17 Doldrum Y114 SA (beat-229).",
            "She commands the 30-glider escort armada (beat-286), executes the bloodless Nimbus-Crown containment (beat-291), and co-signs Clause Seven (beat-295).",
        ],
        partial_criteria="Notes Yuna opposed Taro then became an ally without citing her beat-229 Council reversal and beat-291/295 leadership.",
        spans=[
            ("beat-012", "Warden Yuna steps straight out of the middle watch-arch"),
            ("beat-229", "steps forward to reverse her six-year"),
            ("beat-295", "SKY-WARDEN YUNA GALEHELM (42) and ARCHIVIST KENZO PLUME (50)"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q5",
        subcategory="stoker_captain_bramwell_occupier_to_honorable_surrender",
        temporal_band="late",
        question="How does Stoker Captain Bramwell's status change between Nimbus-Crown's occupation climax (beat-291, beat-295) and the Four-Republic Conclave (beat-297)?",
        gold_answer="Commanding the eleven Crucible-Bay stokers who held Nimbus-Crown's lower courtyard for Master Kuro (beat-291), Stoker Captain Bramwell is pinned bloodlessly behind the iron grate by Squadron Two during Zenith Bell (beat-291). Rather than escalating violence once the Fifth Bell sounds, Bramwell oversees his eleven stokers in quiet orderly withdrawal on Fourth Bell (beat-295), voluntarily surrenders his own stove-keys at dawn on 18 Galewake Y115 SA, and sits respectfully beside Wing-Captain Garrick guarding Master Kuro at the Conclave (beat-297).",
        key_facts=[
            "Captain Bramwell leads Kuro's 11 stokers holding Nimbus-Crown until Squadron Two pins them behind the courtyard grate (beat-291).",
            "He surrenders his stove-keys voluntarily at dawn and serves alongside Garrick as honorable Conclave escort on 18 Galewake Y115 SA (beat-295, beat-297).",
        ],
        partial_criteria="Identifies Bramwell as Kuro's stoker captain who surrendered without noting his voluntary dawn key-surrender and joint Conclave role with Garrick.",
        spans=[
            ("beat-295", "Captain Bramwell and his eleven Crucible-Bay stokers"),
            ("beat-297", "voluntarily surrendered his own stove-keys at dawn"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q5",
        subcategory="assessor_varrick_and_hardline_senators_gorm_vrenn_eclipse",
        temporal_band="mid",
        question="How do Basalt-Terrace hardliners Assessor Varrick, Senator Gorm, and Senator Vrenn lose political dominance across Books 4 and 5 (beat-179, beat-191, beat-206, beat-210, beat-213)?",
        gold_answer="Six years before Y114 SA, Gorm's stone-brokers intimidated Senator Borin into silence (beat-213), and on 20 Amberwind Y113 SA hardline senators Gorm and Varrick attempt to seize Daria Kilnspark as a Foundry spy (beat-179). That faction's moral authority collapses at Silt-Pass on 18 Frostveil Y113 SA when Assessor Varrick's own Y110 ink seal surfaces on the disputed Tribunal tally (beat-191). Returning to Durn-Crag, hardliners Gorm and Vrenn fail to block Daria and Tessa's testimony in Kitebloom Y114 SA (beat-206, beat-208) and are decisively defeated when the twelve-seat Quarry-Senate votes ten-to-two for the Accord (beat-210).",
        key_facts=[
            "Gorm and Varrick try to detain Daria in beat-179, and Varrick's Y110 ink seal implicates Basalt tampering at Silt-Pass (beat-191).",
            "Despite Gorm and Vrenn's quota pushback (beat-206), the Quarry-Senate passes the Accord 10-to-2 on 26 Kitebloom Y114 SA (beat-210).",
        ],
        partial_criteria="Notes hardline Basalt senators lost the vote without citing Varrick's Y110 seal or the 10-to-2 outcome.",
        spans=[
            ("beat-179", "hardline senators Gorm and Varrick erupt at morning session"),
            ("beat-191", "Assessor Varrick's Y110"),
            ("beat-210", "West Courtyard"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q5",
        subcategory="senior_lock_master_morven_fugitive_exposure",
        temporal_band="mid",
        question="What happened to Renji's former superior, Senior Lock-Master Morven, after Year 110 SA, and how is his culpability established at Silt-Pass (beat-193, beat-194)?",
        gold_answer="In Frostveil Y110 SA, Senior Lock-Master Morven supervised sixteen-year-old Renji on night watch at River-Canton's Canal Gate Four, introducing a hooded stranger who coerced Renji into stamping an altered dry-sluice figure before Morven vanished off the delta six days later (beat-193). At the Silt-Pass Tribunal on 22 Snowspire Y113 SA, Magistrate Fiona corroborates Morven's flight from old customs toll-logs showing Morven absconded with unmarked Hearth-Foundry silver -- permanently clearing Renji's coerced role (beat-194).",
        key_facts=[
            "Senior Lock-Master Morven coerced 16-year-old Renji at Gate Four in Frostveil Y110 SA and disappeared six days later (beat-193).",
            "Magistrate Fiona verifies from customs rolls on 22 Snowspire Y113 SA that Morven fled carrying unmarked Hearth-Foundry silver (beat-194).",
        ],
        partial_criteria="Identifies Morven as Renji's corrupt superior without mentioning his six-day disappearance and Fiona's corroboration of unmarked Foundry silver.",
        spans=[
            ("beat-193", "working night watch under Senior Lock-Master Morven at Canal Gate Four"),
            ("beat-194", "corroborates from customs tolls that Morven fled with unmarked Hearth-Foundry silver"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q5",
        subcategory="factor_corin_grate_merchant_cover_to_captive",
        temporal_band="early",
        question="How does Factor Corin Grate's standing reverse between his arrival on Neutral Tea-Atoll on 20 Amberwind Y112 SA (beat-093) and Starling's voyage to Reedhaven (beat-095, beat-099)?",
        gold_answer="Landing aboard Saffron-Finch flying Basalt flags, Factor Corin Grate poses as an authoritative spice-trader carrying a Basalt-Terrace charter while secretly preparing to signal a raid toward Reedhaven's Great Tidal Heat-Sink (beat-091, beat-093, beat-095). Once Mina exposes his dull counterfeit wax and Taro and Daria disarm his flare-lanterns (beat-093, beat-094), Corin and his three couriers are stripped of rank and confined inside Master Bren's stone leaf-storage shed before Captain Haru transports all four captives west to Reedhaven authorities on 26 Amberwind Y112 SA (beat-095, beat-099, beat-100).",
        key_facts=[
            "Factor Corin arrives disguised as a Basalt spice-trader targeting Reedhaven's Heat-Sink (beat-093, beat-095).",
            "Disarmed non-lethally (beat-094), Corin and his three agents are held in Bren's shed and delivered as prisoners to Reedhaven aboard Starling (beat-095, beat-099, beat-100).",
        ],
        partial_criteria="Notes Corin was caught posing as a spice-trader without citing his Heat-Sink target or transport to Reedhaven aboard Starling.",
        spans=[
            ("beat-093", "Basalt spice-traders"),
            ("beat-095", "Factor Corin Grate and his three unharmed couriers sit securely"),
            ("beat-099", "four prisoners' sea-berth"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q5",
        subcategory="fiona_slate_border_magistrate_to_tribunal_chair",
        temporal_band="full_arc",
        question="Trace Magistrate Fiona Slate's judicial authority from Silt-Pass customs gatekeeper (beat-027, beat-153) to presiding judge of the Four-Border Tribunal (beat-191, beat-193, beat-198).",
        gold_answer="In Kitebloom Y112 SA, Magistrate Fiona Slate sits at Silt-Pass Customs House issuing neutral feldspar-sealed transit writs while respecting Cloud-Spire's verbal counter-sign (beat-027, beat-030). Despite tight border chains in Hearthhigh Y113 SA, she honors Chancellor Meilin's Pledge Warrant (beat-153). By Frostveil-Snowspire Y113 SA, Fiona assumes the central judicial gavel of the Four-Border Tribunal in Silt-Pass's vaulted hall (beat-191), receiving Renji's unarmored testimony (beat-193), verifying Morven's toll flight (beat-194), and using her own authentic seal to prove the Galewake ultimatum's forgery (beat-198).",
        key_facts=[
            "Fiona begins as Silt-Pass's neutral customs magistrate issuing genuine feldspar writs (beat-027, beat-030) and honoring Meilin's Warrant (beat-153).",
            "She presides with judicial gavel over the Four-Border Tribunal (beat-191, beat-193) and leads the bloodless detention of courier Harek (beat-198, beat-199).",
        ],
        partial_criteria="Identifies Fiona as Silt-Pass magistrate and Tribunal judge without detailing her beat-027/153 neutral writs and beat-198 seal proof.",
        spans=[
            ("beat-027", "speak the exact counter-sign"),
            ("beat-191", "Four-Border Tribunal opens under Magistrate Fiona's gavel"),
            ("beat-198", "beside Fiona's authentic Basalt seal"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q5",
        subcategory="harbor_marshal_vane_purge_of_corrupt_magistrates",
        temporal_band="late",
        question="What swift judicial cleanup does Crucible-Bay's Harbor Marshal Vane execute across 10-12 Siltfall Y114 SA after Guild-Director Orion breaks open the truth in his study (beat-244, beat-245, beat-251)?",
        gold_answer="During the two intense days after Guild-Director Orion verifies Kuro's conspiracy in his cedar study at Second Bell on 10 Siltfall Y114 SA (beat-244), Harbor Marshal Vane moves silently to purge two Slagbane-indebted magistrates directly off Crucible-Bay's harbor rolls so Kuro's bribes can no longer block warrants (beat-245). On 12 Siltfall Marshal Vane marches beside Orion and Taro to Slagbane Foundry (beat-245), and by 15 Amberwind Y114 SA Vane's winter stone-crews replace Old Brine Gate's shattered seawall sills with fresh granite and brass sluice-frames (beat-251).",
        key_facts=[
            "Over the two days following Orion's 10 Siltfall Y114 SA study hearing (beat-244), Harbor Marshal Vane silently purges two Slagbane-indebted magistrates off Crucible-Bay's harbor rolls (beat-245).",
            "He then backs Orion's advance on Slagbane (beat-245) and oversees rebuilding Old Brine Gate's seawall by 15 Amberwind (beat-251).",
        ],
        partial_criteria="Notes Marshal Vane supported Orion against Kuro without specifying his beat-245 purge of two Slagbane-indebted magistrates.",
        spans=[
            ("beat-245", "Harbor Marshal Vane moved silently to purge two Slagbane-indebted magistrates"),
            ("beat-251", "installed by Harbor Marshal Vane's winter stone-crews"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q5",
        subcategory="abbot_soren_doubted_neutral_abbot_to_conclave_convener",
        temporal_band="full_arc",
        question="Trace Abbot Soren Ashbell's standing across Books 1 through 6 from Cloud-Spire suspect (beat-001, beat-002) through occupied hostage (beat-253, beat-289) to Four-Republic Conclave convener (beat-297, beat-299).",
        gold_answer="At age 65 in Galewake Y112 SA, Abbot Soren faces veiled Cloud-Spire suspicion from Oren Skyhook that Nimbus-Crown's belfries are misreporting winter readings (beat-001). After empowering Taro as Accredited Envoy in Y113 SA (beat-170), Soren turns 68 inside occupied monastery walls while Kuro's stokers seize the belfries in Amberwind-Bellwatch Y114 SA (beat-253, beat-276, beat-289). Liberated peacefully on 15 Galewake Y115 SA, Soren presides without gavel or wrath as convener of the Four-Republic Conclave on 18 Galewake (beat-297) and hands monastery authority cleanly onward on 22 Galewake (beat-299).",
        key_facts=[
            "Soren moves from a beleaguered abbot suspected by Cloud-Spire (beat-001) to a captive elder turning 68 under Kuro's occupation (beat-253, beat-276).",
            "Upon liberation, he presides serenely over the Four-Republic Conclave on 18 Galewake Y115 SA (beat-297) and installs Brother Jiro as successor (beat-299).",
        ],
        partial_criteria="Notes Abbot Soren went from mentor to Conclave host without mentioning his captivity at age 68 during Kuro's occupation.",
        spans=[
            ("beat-276", "Abbot Soren turns sixty-eight behind occupied monastery walls"),
            ("beat-297", "ABBOT SOREN ASHBELL (68) opens the formal Four-Repub"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q5",
        subcategory="wing_leader_torin_and_senior_warden_orin_high_pinion_roles",
        temporal_band="late",
        question="How do Senior Warden Orin (58/61) and Wing-Leader Torin (29) exercise distinct Cloud-Spire roles across High-Pinion's council reversal (beat-229, beat-253) and Nimbus-Crown's Keystone seating (beat-274, beat-294)?",
        gold_answer="Senior Warden Orin anchors High-Pinion's home governance: presiding over the nine-seat Council of Thermals during its unanimous treaty reversal on 17 Doldrum Y114 SA (beat-229) and holding High-Pinion's northern ridge defense while dispatching Storm-Wing across 260 leagues to warn of Nimbus-Crown's seizure (beat-253, beat-296). Meanwhile, twenty-nine-year-old Wing-Leader Torin commands forward flight escorts alongside Warden Yuna -- touching down at Silt-Pass on 24 Snowspire Y114 SA carrying the Cloud Keystone Vane (beat-274) and co-seating that Vane on Nimbus-Crown's North plinth during Zenith Bell (beat-294).",
        key_facts=[
            "Senior Warden Orin chairs the Council of Thermals' treaty vote (beat-229) and dispatches Storm-Wing from the northern ridge (beat-253).",
            "Wing-Leader Torin escorts the Cloud Keystone Vane south to Silt-Pass (beat-274) and co-seats it with Yuna on the North plinth on 15 Galewake Y115 SA (beat-294).",
        ],
        partial_criteria="Mentions Orin and Torin as Cloud-Spire officers without distinguishing Orin's home council/ridge command from Torin's Keystone escort and North plinth seating.",
        spans=[
            ("beat-229", "Three accredited seals stand ready in one room for the first time in a generation, Senior Warden Orin"),
            ("beat-274", "WING-LEADER TORIN (29)"),
            ("beat-294", "WARDEN YUNA GALEHELM (42) and WING-LEADER TORIN (29) lower Cloud-Spire's silvered cedar Cloud Keystone Vane"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q5",
        subcategory="quartet_fugitive_runaways_to_diplomatic_sanctuary_envoys",
        temporal_band="mid",
        question="How does the legal protection around Taro's companions shift between Doldrum Y112 SA in Crucible-Bay (beat-079) and Amberwind Y113 SA in Durn-Crag (beat-179)?",
        gold_answer="In Doldrum Y112 SA, Taro's party consists of undocumented foreign youths and runaway apprentice Daria Kilnspark, hunted through Crucible-Bay's arcades by Sergeant Brann under emergency Furnace-Safety dockets (beat-079). Sixteen months later, after Abbot Soren invests Taro as Accredited Envoy of Nimbus-Crown on 12 Siltfall Y113 SA (beat-170), Taro stands inside Durn-Crag's Quarry-Senate on 20 Amberwind Y113 SA and invokes formal Nimbus-Crown Envoy sanctuary to shield Daria from Senators Gorm and Varrick's arrest motion (beat-179).",
        key_facts=[
            "In Doldrum Y112 SA, Sergeant Brann hunts Daria and her three associates as undocumented fugitives (beat-079).",
            "Following Taro's beat-170 Envoy investiture, he invokes diplomatic sanctuary inside the Quarry-Senate on 20 Amberwind Y113 SA to protect Daria from arrest (beat-179).",
        ],
        partial_criteria="Notes Taro gained Envoy rank and protected Daria without contrasting their hunted beat-079 fugitive status with beat-179 Quarry-Senate sanctuary.",
        spans=[
            ("beat-079", "runaway Slagbane apprentice Daria Kilnspark and three undocumented foreign associates"),
            ("beat-179", "invoking Nimbus-Crown Envoy sanctuary"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q5",
        subcategory="kuors_underwater_saboteurs_korak_and_vesh_downfall",
        temporal_band="mid",
        question="How do Crucible-Bay operatives Diver Korak and Diver Vesh transition from hidden underwater agents in Reedhaven to captured witnesses/saboteurs across Kitebloom-Suncrest Y113 SA (beat-134, beat-135, beat-143, beat-145)?",
        gold_answer="In Kitebloom Y113 SA, Kuro's covert underwater technicians operate unseen inside Basin Four's sluice-tunnels maintaining a copper acoustic bus-wire (beat-134). Subdued during their 21 Kitebloom tunnel ambush, Diver Korak becomes a cooperative witness interrogated by Meilin and Nadira on 28 Kitebloom, yielding the pitch-slate clue linking the sabotage to the Lunar-Tide Eclipse (beat-135, beat-137). His senior confederate Diver Vesh remains at large until attempting to overload Basin Four on Heron-Bar breakwater on 15 Suncrest Y113 SA, where Mina's shearing of the central collar ends his clandestine operation permanently (beat-143, beat-145).",
        key_facts=[
            "Diver Korak is captured in Basin Four's southwest sluice-tunnel (beat-134) and provides the pitch-slate clue during interrogation (beat-135, beat-137).",
            "Diver Vesh strikes the master chime-fork during the 15 Suncrest Y113 SA eclipse before Mina shears the central collar wedge (beat-143, beat-145).",
        ],
        partial_criteria="Mentions Korak and Vesh as enemy divers without distinguishing Korak's interrogation/pitch-slate from Vesh's eclipse strike.",
        spans=[
            ("beat-135", "questioning Diver Korak"),
            ("beat-137", "lay Diver Korak's pitch-slate beside"),
            ("beat-143", "Diver Vesh strikes his master bronze chime-fork"),
        ],
    ))
    return items


def build_q6(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q6",
        subcategory="yuna_revises_blame_and_airspace_closure_doctrine",
        temporal_band="full_arc",
        question="Trace Sky-Warden Yuna Galehelm's deep belief and loyalty revision regarding lowland merchants, Nimbus-Crown, and Cloud-Spire's airspace blockade from Galewake Y112 SA to Doldrum Y114 SA (beat-012, beat-168, beat-219, beat-227, beat-229).",
        gold_answer="From Y106 through Book 1, Yuna believes border isolation protects Cloud-Spire from hostile lowland sabotage, policing High-Pinion's bridges suspiciously (beat-012) and pressing double-banded roost surveillance (beat-164). Two shocks dismantle that worldview: Nori's rescue in Frostveil shakes her distrust (beat-168), and inspecting Taro's thirty-day shear charts leads her to examine the sealed Y106 log (beat-219) and uncover corroded Crucible-Bay bronze embedded in East-Spire's own cliff wall (beat-227). Realizing Hina was killed by concealed high-tin sabotage rather than lowland traders, Yuna revises six years of conviction and urges the Council of Thermals to ratify open skies on 17 Doldrum Y114 SA (beat-229).",
        key_facts=[
            "Yuna shifts from believing border closures protect pilots from lowland enemies (beat-012) after Nori survives (beat-168) and she opens the Y106 log (beat-219).",
            "Unearthing corroded bronze inside East-Spire's cliff (beat-227) convinces her to reverse her six-year airspace blockade before the Council on 17 Doldrum Y114 SA (beat-229).",
        ],
        partial_criteria="Notes Yuna changed from hostile to supportive without tracing Nori's survival, her Y106 file inspection, and the beat-227 cliff discovery.",
        spans=[
            ("beat-168", "Nori's winter survival shook her harder than she ever admitted"),
            ("beat-219", "asks for the sealed Y106 shear-gust log"),
            ("beat-227", "bolt that killed my sister sat buried in our own cliff wall"),
            ("beat-229", "reverse her six-year"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q6",
        subcategory="nadira_breaks_loyalty_with_uncle_kuro_for_accord_truth",
        temporal_band="full_arc",
        question="Trace Envoy Nadira Ashveil's gradual loyalty shift away from her uncle Master Kuro Slagbane from Crucible-Bay (beat-060, beat-080) through Reedhaven (beat-147) and Crucible-Bay's Vault Three (beat-241, beat-249, beat-297).",
        gold_answer="Arriving at Quarantine Mooring as Kuro's polished Directorate envoy (beat-058), Nadira's loyalty pivots first on 11 Suncrest Y112 SA when Taro returns her dropped silver cipher-tube unbroken (beat-060), prompting her covertly to misdirect Sergeant Brann on 24 Doldrum (beat-080). Any remaining doubt vanishes in Reedhaven on 17 Suncrest Y113 SA when Nadira verifies Scout Tomas's Y104 copper bolt beside Basin Four's ring-sample (beat-147). Choosing civic conscience over blood obedience, she secretly gathers her ash-cipher ledger, mails her sworn confession to Taro on 06 Siltfall Y114 SA (beat-241), physically defends Vault Three against Kuro's sappers (beat-249), and calls Kuro to honest restitution at the Conclave (beat-297).",
        key_facts=[
            "Nadira's allegiance shifts from Directorate loyalty (beat-058) after Taro returns her unbroken cipher-tube (beat-060), leading her to misdirect Brann (beat-080).",
            "Examining Tomas's Y104 bolt in beat-147 seals her break with Uncle Kuro, culminating in her sworn 06 Siltfall confession (beat-241) and Vault Three stand (beat-249).",
        ],
        partial_criteria="Notes Nadira betrayed Kuro for Taro's side without citing her beat-060/080 turn, beat-147 forensic shock, and beat-241 confession.",
        spans=[
            ("beat-080", "deliberately misdirects Sergeant Brann's wardens"),
            ("beat-147", "sets the brass magnifying glass down beside Scout Tomas's bolt"),
            ("beat-241", "read her sworn confession exposing Master Kuro's Ash-Eclipse"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q6",
        subcategory="borin_cragfoot_shifts_from_isolationism_to_accord_advocate",
        temporal_band="full_arc",
        question="Trace Senator Borin Cragfoot's opinion revision from dismissing Abbot Soren's sky-charts (beat-023, beat-174) to withdrawing Basalt embargoes (beat-195), reconciling with Mina (beat-213), and leading Basalt's Accord vote (beat-210).",
        gold_answer="In Galewake Y112 SA, Senator Borin dismisses Abbot Soren's Year Eighty-Two charts as sky-monk alarmism (beat-023) and refuses Taro's accredited writ in Amberwind Y113 SA (beat-174). Two blows overturn his stubbornness: first, Orlo's Durn-Crag assay proves high-tin tampering (beat-178) and Renji's unarmored Tribunal confession stuns Borin into withdrawing Basalt's embargo motions on 26 Snowspire Y113 SA (beat-195); second, watching four nations save Durn-Crag clerks in Shaft Nine (beat-184) and reconciling personally with Mina on 22 Raincrest Y114 SA (beat-213) turns Borin into a passionate champion who carries Basalt's 10-to-2 Accord vote (beat-210).",
        key_facts=[
            "Borin moves from dismissing sky-charts and petitions (beat-023, beat-174) to withdrawing Basalt's embargoes in awe of Renji's candor (beat-195).",
            "After Shaft Nine's rescue and his beat-213 apology to Mina, he leads the Quarry-Senate to a 10-to-2 Accord ratification (beat-210).",
        ],
        partial_criteria="Notes Borin reversed his anti-Accord stance without citing beat-023 skepticism, Renji's beat-195 confession impact, and the 10-2 vote.",
        spans=[
            ("beat-023", "When Senator Borin dismisses"),
            ("beat-195", "formally withdraws Basalt-Terrace's embargo motions"),
            ("beat-210", "QUARRY-SENATOR BORIN CRAGFOOT (55) stands beside the open bronze tally-chest"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q6",
        subcategory="brother_jiro_double_banded_fear_to_occupational_courage",
        temporal_band="full_arc",
        question="How does Brother Jiro Bellkeeper's loyalty shift between Book 1 (beat-006), Book 4 (beat-164, beat-165), and Book 6 (beat-281)?",
        gold_answer="Driven by fear of Cloud-Spire reprisals against Nimbus-Crown, Brother Jiro quietly attaches Warden Yuna's second copper intercept band onto monastery peregrines across Books 1 to 3 (beat-006, beat-053, beat-163). Confronted gently by Taro on 20-21 Doldrum Y113 SA, Jiro abandons secretive appeasement, hands over his band register, and commits wholeheartedly to Taro and Soren's double-ledger secure relay (beat-164, beat-165). Under Kuro's armed occupation in Bellwatch Y114 SA, that renewed conviction steels Jiro to risk discovery smuggling out his mulberry-tissue charcoal rubbing of the Astrolabe's hidden lower gear ring (beat-281).",
        key_facts=[
            "Jiro replaces fearful compliance with Yuna's double-banded intercepts (beat-006, beat-163) with open loyalty after receiving clemency on 21-24 Doldrum Y113 SA (beat-164, beat-165).",
            "During Kuro's occupation, he risks safety to smuggle the Astrolabe gear-ring rubbing to Taro in Bellwatch Y114 SA (beat-281).",
        ],
        partial_criteria="Notes Jiro stopped spying for Yuna and helped Taro in Book 6 without citing his beat-164/165 clemency conversion and beat-281 charcoal rubbing.",
        spans=[
            ("beat-163", "confront my boyhood friend Brother Jiro"),
            ("beat-165", "double-ledger secure relay"),
            ("beat-281", "single-banded winter"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q6",
        subcategory="daria_revises_tariff_bitterness_into_four_craft_solidarity",
        temporal_band="full_arc",
        question="How do Daria Kilnspark's beliefs about River-Canton tariffs and Hearth-Foundry's place in the Four Republics evolve from Doldrum Y112 SA (beat-072) to Durn-Crag and Frostveil Y114 SA (beat-207, beat-262)?",
        gold_answer="In Doldrum Y112 SA, Daria fiercely defends Crucible-Bay's smelters against River-Canton canal tariffs, accusing Renji's republic of starving Foundry workers (beat-072). Witnessing Master Bren's bare-handed harmony on Tea-Atoll (beat-087), surviving Basin Four beside Renji (beat-144), and defending her father's honor alongside Basalt artisans shifts her allegiance from defensive Foundry grievance to four-element solidarity: on 14 Kitebloom Y114 SA she stands before Durn-Crag's Senate calling artisan to artisan beyond border resentments (beat-207), and on 11 Frostveil Y114 SA she unearths the Fifth Bell kneeling shoulder-to-shoulder with Mina (beat-262).",
        key_facts=[
            "Daria moves past bitter tariff hostility toward River-Canton (beat-072) through shared Tea-Atoll and Basin Four trials (beat-087, beat-144).",
            "She appeals to Basalt elders artisan-to-artisan on 14 Kitebloom Y114 SA (beat-207) and unites four earths in the Fifth Bell casting beside Mina (beat-257, beat-262).",
        ],
        partial_criteria="Notes Daria overcame inter-republic bias without citing her beat-072 quarrel with Renji and beat-207 Quarry-Senate speech.",
        spans=[
            ("beat-072", "River-Canton canal tariffs"),
            ("beat-207", "first Hearth-Foundry craft-hand in twenty year"),
            ("beat-262", "Cloud, Basalt, River, and Hearth -- all four earths inside one single casting"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q6",
        subcategory="renji_abandons_evasive_secrecy_for_unarmored_truth",
        temporal_band="full_arc",
        question="What changes Renji Tideweaver's belief that hiding his Y110 Gate Four mistake protects others (beat-028, beat-154) into his public immunity waiver on 19 Snowspire Y113 SA (beat-193)?",
        gold_answer="For nearly four years, Renji conceals his stained Y110 bamboo tally tube believing exposure will ruin both himself and River-Canton's clinic reputation (beat-028). Even when Basalt tightens border chains in Hearthhigh Y113 SA, Renji tries to preserve his companions' mission by offering to surrender privately into Fiona's custody so the others ride north free (beat-154). Mina's blunt reminder of their Tea-Atoll bond stops his solo sacrifice (beat-154), and when Basalt tables Assessor Varrick's genuine Y110 seal at Silt-Pass on 19 Snowspire, Renji realizes half-truths cannot heal borders -- waiving all immunity to testify openly before four republics (beat-193).",
        key_facts=[
            "Renji shifts from hiding his Y110 bamboo tube (beat-028) and offering a solo surrender in Silt-Pass's grain-shed (beat-154).",
            "Confronted by the Tribunal's Y110 deadlock on 19 Snowspire Y113 SA, he waives every legal protection to confess publicly (beat-193).",
        ],
        partial_criteria="Notes Renji stopped hiding his past and confessed at the Tribunal without mentioning his rejected beat-154 solo-surrender offer.",
        spans=[
            ("beat-154", "Renji offers to surrender himself to Magistrate Fiona's custody"),
            ("beat-193", "confesses cleanly under four-republic oath"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q6",
        subcategory="orion_cinderhall_shifts_trust_from_kuro_to_daria_and_nadira",
        temporal_band="late",
        question="What triggers Guild-Director Orion Cinderhall's decisive break from trusting Master Kuro Slagbane (beat-064) to backing Daria Kilnspark and Envoy Nadira Ashveil on 10-18 Siltfall Y114 SA (beat-244, beat-250)?",
        gold_answer="In Book 2, Guild-Director Orion delegates technical oversight to Master Kuro's Furnace-Safety Committee (beat-064) and wonders privately why Cinder-Swift failed to send Raincrest dispatches (beat-141). When Taro enters Orion's cedar study on 10 Siltfall Y114 SA and lays out Nadira's ash-cipher slate, Daria's Pit Three ledger, Durn-Crag's extracted collars, and Garret's tuning-key together (beat-244), Orion immediately abandons Kuro, backs Harbor Marshal Vane's judicial purge (beat-244), marches on Slagbane (beat-245), and stands before Grand Hall on 18 Siltfall pledging Crucible-Bay's Accord vote while honoring Daria and Nadira (beat-250).",
        key_facts=[
            "Orion trusts Kuro's committee in beat-064 until Taro presents converging physical evidence from all four regions on 10 Siltfall Y114 SA (beat-244).",
            "Convinced instantly, Orion purges corrupt magistrates, marches on Slagbane (beat-245), and ratifies the Accord 6-0 on 18 Siltfall (beat-250).",
        ],
        partial_criteria="Notes Orion believed Taro over Kuro in Book 5 without listing the four artifacts laid on Orion's desk in beat-244.",
        spans=[
            ("beat-244", "Nadira's cipher slate, Daria's Pit Three alloy ledger, Durn-Crag's extracted bronze collars"),
            ("beat-250", "stolen bronze without willing Hearth-Foundry tuning yields nothing"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q6",
        subcategory="kuro_revises_thirty_three_year_ash_sovereign_dogma_at_conclave",
        temporal_band="late",
        question="What causes Master Kuro Slagbane to abandon thirty-three years of defiance inside Nimbus-Crown's Scriptorium on 18 Galewake Y115 SA (beat-292, beat-297)?",
        gold_answer="At Zenith Bell on 15 Galewake Y115 SA, Master Kuro proclaims his Ash-Sovereign Circle as the hidden hand that kept four proud republics from tearing one another apart (beat-292). Three days later at the Conclave on 18 Galewake, facing neither wrist-irons nor triumphalism, Kuro hears Nadira remind him he witnessed five blended voices ring cleaner across four valleys than thirty years of silent dampers ever achieved, and sees her place his ash-cipher notebook softly beside his elbow (beat-297). Remembering his youth beside Master Bren Emberpalm, Kuro yields his decades-long dogma and surrenders every buried damper ledger (beat-297).",
        key_facts=[
            "On 15 Galewake, Kuro defends his 33-year Ash-Sovereign Circle as necessary secret stabilization (beat-292).",
            "On 18 Galewake, moved by hearing the five blended bells, Nadira's cipher notebook, and memories of Bren, Kuro surrenders his hidden holdings for restitution (beat-297).",
        ],
        partial_criteria="Notes Kuro confessed at the Conclave without mentioning his beat-292 justification or Nadira's appeal and the memory of young Bren.",
        spans=[
            ("beat-292", "Ash-Sovereign Circle held this continent from tearing apart"),
            ("beat-297", "Don't die carrying buried maps in your head"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q6",
        subcategory="elder_koran_and_tide_assembly_war_fever_to_trust",
        temporal_band="early",
        question="How does Tide-Assembly's stance toward Basalt-Terrace and Taro change across the single Kilnday morning of 28 Raincrest Y112 SA (beat-046, beat-047, beat-048)?",
        gold_answer="At First Bell on 28 Raincrest Y112 SA, Elder Koran and Tide-Assembly's canal-wardens stand poised to vote for immediate trade war against Basalt-Terrace after a rider delivers a mud-splashed ultimatum (beat-046, beat-048). By Second Bell, Taro's feldspar wax comparison and travel-time proof shatter the ultimatum as a forgery (beat-047); by Zenith Bell, because Taro refuses to gloat and invites Elder Koran's security partnership, the Assembly shifts from hostile war-panic to steady backing of Chancellor Meilin's peace investigation (beat-048, beat-050).",
        key_facts=[
            "Elder Koran and the wardens nearly vote for trade war on First Bell of 28 Raincrest Y112 SA (beat-046, beat-048).",
            "Taro's wax-ring and distance proof (beat-047) plus tactful restraint (beat-048) convert them into cooperative allies.",
        ],
        partial_criteria="Notes Taro stopped the war vote with wax evidence without citing Elder Koran's near-vote and Taro's beat-048 face-saving diplomacy.",
        spans=[
            ("beat-046", "bearing a wax-sealed Basa"),
            ("beat-048", "nearly voting for trade war"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q6",
        subcategory="garrick_and_cloud_spire_hawks_raid_to_two_wing_parley",
        temporal_band="late",
        question="What reverses Wing-Captain Garrick and Cloud-Spire's hawkish officers' demand for a midnight glider assault on Nimbus-Crown on 16 Bellwatch Y114 SA (beat-278, beat-279)?",
        gold_answer="Furious over Kuro's seizure of the monastery, Wing-Captain Garrick and hawkish officers push inside High-Pinion's Council of Thermals at Fourth Bell on 16 Bellwatch Y114 SA for an immediate midnight raid (beat-278). Taro neutralizes their stance by letting Envoy Nadira and Daria expose Kuro's rooftop thermal-trap defenses -- proving a blind assault would kill Abbot Soren's hostages and smash the Fifth Bell -- before proposing at Vespers Bell a disciplined two-wing ascent that carries both the Fifth Bell and an enveloping peace cordon (beat-278, beat-279).",
        key_facts=[
            "Garrick demands a midnight glider assault on 16 Bellwatch Y114 SA (beat-278).",
            "Nadira and Daria expose Kuro's rooftop defenses and Taro outlines the split two-wing ascent, winning Garrick's full support (beat-278, beat-279).",
        ],
        partial_criteria="Notes Garrick backed down from attacking Nimbus-Crown without mentioning Daria/Nadira exposing Kuro's rooftop trap and Taro's two-wing plan.",
        spans=[
            ("beat-278", "demand an immediate midnight glider assault"),
            ("beat-279", "complete two-wing strategy"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q6",
        subcategory="pilot_nori_foundry_prejudice_to_cross_border_messenger",
        temporal_band="mid",
        question="How does Cloud-Spire pilot Nori's attitude toward Hearth-Foundry citizens change between 12 Frostveil and 15 Frostveil Y112 SA (beat-113, beat-114, beat-115)?",
        gold_answer="Trained in Cloud-Spire border hostility, pilot Nori wakes on 12 Frostveil expecting imprisonment the instant he sees Daria Kilnspark's Foundry apron (beat-113). Watching Daria kneel beside Taro at Bren's forge on 13 Frostveil to hammer his crushed brass ferrule straight and warm river-stones for his chilled limbs (beat-114) overturns his prejudice completely, turning Nori into a willing messenger carrying Taro's honest account back toward Cloud-Spire from Tern-Spire on 15 Frostveil (beat-115).",
        key_facts=[
            "Nori wakes on 12 Frostveil fearing Foundry imprisonment upon seeing Daria's apron (beat-113).",
            "Daria's kind metalwork on his crushed ferrule and warm river-stones (beat-114) turn him into a trusted messenger from Tern-Spire (beat-115).",
        ],
        partial_criteria="Notes Nori trusted Daria after she fixed his glider without mentioning his beat-113 fear of Foundry capture.",
        spans=[
            ("beat-113", "expects priso"),
            ("beat-114", "press warm r"),
            ("beat-115", "uninhabited Tern-Spire Sea-Stack"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q6",
        subcategory="quarry_senate_suspicion_to_ten_two_accord_vote",
        temporal_band="late",
        question="What sequence of three evidentiary and physical shocks shifts Basalt-Terrace's Quarry-Senate from blocking Taro's mission (beat-174, beat-179) to voting ten-to-two for the Accord on 26 Kitebloom Y114 SA (beat-207, beat-208, beat-210)?",
        gold_answer="Having spurned Taro's sealed writ in beat-174 and nearly jailed Daria in beat-179, the Quarry-Senate shifts under three consecutive shocks: (1) Master Orlo's Open Assay Hall proof matching Tomas's Y104 bolt to Daria's ledger (beat-178); (2) Daria's artisan-to-artisan address and Forewoman Tessa's twelve-month seismograph spool showing Durn-Crag's own aqueducts straining (beat-207, beat-208); and (3) Mina, Borin, Taro, Renji, and Daria rescuing the chamber when a shallow tremor splits the northern gallery arch right before roll-call, sealing a 10-to-2 Accord vote on 26 Kitebloom Y114 SA (beat-209, beat-210).",
        key_facts=[
            "The Quarry-Senate shifts from rejecting Taro (beat-174) after Orlo's cupel assay (beat-178) and Tessa's 12-month spools (beat-208).",
            "A shallow tremor splits the northern gallery arch before roll-call, and the companions' rescue locks in a 10-to-2 vote on 26 Kitebloom Y114 SA (beat-209, beat-210).",
        ],
        partial_criteria="Mentions the Quarry-Senate passing the Accord 10-2 without citing all three catalysts (Orlo's assay, Tessa's spools, and the beat-209 gallery arch tremor).",
        spans=[
            ("beat-208", "how Durn-Crag's own aqueducts are s"),
            ("beat-209", "shallow tremor splits the amphitheater's northern gallery arch"),
            ("beat-210", "each voice citing Tessa's twelve-month spools, Daria's honest forge figures"),
        ],
    ))

    # --- core_192 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q6",
        subcategory="council_of_thermals_blockade_reversal_on_17_doldrum",
        temporal_band="late",
        question="What cumulative evidence converts High-Pinion's nine-seat Council of Thermals from maintaining its six-year sky-lane closure (beat-159, beat-217) to unanimous Accord ratification on 17 Doldrum Y114 SA (beat-225, beat-229)?",
        gold_answer="Cloud-Spire's Council of Thermals enters Y114 SA backing Warden Yuna's six-year sky-lane closure (beat-159). On 06-10 Suncrest Y114 SA, Taro and Kenzo align Soren's smudged Y082 chart beside Kenzo's logs to prove a thirty-year artificial jetstream decay curve (beat-217, beat-218). On 12 Doldrum, Garret Ash-Oar's Slagbane tuning-key and confession prove active Crucible-Bay sabotage on High-Pinion's cables (beat-225). Combined with Basalt's 10-2 vote, River-Canton's Chalice pledge, and Yuna's own reversal after Hina's cliff bolt is found, all nine slate seats ratify the treaty unanimously on 17 Doldrum Y114 SA (beat-229).",
        key_facts=[
            "Kenzo's Y082 jetstream decay proof (beat-217, beat-218) and Garret Ash-Oar's Slagbane tuning-key (beat-225) undermine isolationist premises.",
            "Backed by Basalt and River-Canton seals plus Yuna's reversal, all nine Council seats vote unanimously on 17 Doldrum Y114 SA (beat-229).",
        ],
        partial_criteria="Notes the Council of Thermals ratified unanimously in beat-229 without citing the Y082 decay curve and Garret's tuning-key.",
        spans=[
            ("beat-218", "thirty-year jetstream decay curve straight toward the Y115 Great Convergence"),
            ("beat-225", "captured saboteurs' confession and Slagbane-stamped bronze tuning-key"),
            ("beat-229", "All nine curved slate seats of the Council of Thermals"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q6",
        subcategory="mina_revises_resentment_of_borin_after_tactile_tablet",
        temporal_band="full_arc",
        question="How does Mina Stonehand's judgment of her uncle Senator Borin change from Raincrest Y112 SA (beat-033) and Cinderleaf Y112 SA (beat-108) to Durn-Crag and Nimbus-Crown (beat-213, beat-298)?",
        gold_answer="In Raincrest and Cinderleaf Y112 SA, Mina speaks fiercely of escaping her uncle's shadow and rages against Senator Borin locking away Basalt's Keystone (beat-033, beat-108). Reading Borin's six-year-old tactile confession tablet in Mara's courtyard on 22 Raincrest Y114 SA reveals that Borin acted out of terrified weakness before Gorm's stone-brokers rather than hatred of her blindness (beat-213). Accepting his sincere accountability without false flattery, Mina stands proudly beside Borin to seat Basalt's Keystone at Zenith Bell (beat-294) and reacts with genuine affectionate warmth when Borin surprises her with Durn-Crag's Stone-and-Wind Academy (beat-298).",
        key_facts=[
            "Mina moves from resenting Borin's shadow and Keystone obstruction (beat-033, beat-108) after reading his tactile confession regarding Mara and Gorm on 22 Raincrest Y114 SA (beat-213).",
            "Their healed bond shines as they co-seat Basalt's Keystone (beat-294) and share warm family humor over the academy (beat-298).",
        ],
        partial_criteria="Notes Mina forgave Borin after reading the tablet without mentioning her beat-108 anger or beat-298 family warmth.",
        spans=[
            ("beat-033", "out of my uncle's shadow"),
            ("beat-108", "anger over Senator Borin"),
            ("beat-213", "how to answer her uncle's private confession"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q6",
        subcategory="hideo_and_river_canton_shift_toward_foundry_trust",
        temporal_band="mid",
        question="How does Canal-Warden Hideo and River-Canton's distrust of Crucible-Bay shift across Books 3 and 4 (beat-148, beat-192, beat-193, beat-194)?",
        gold_answer="In Tide-Assembly Hall on 19 Suncrest Y113 SA, Canal-Warden Hideo demands Envoy Nadira denounce Crucible-Bay publicly before River-Canton risks cooperation (beat-148). Months later at Silt-Pass on 19 Snowspire Y113 SA, River-Canton delegates panic when Basalt produces Assessor Varrick's authentic Y110 lock seal (beat-192). Yet Renji's unarmored confession -- paired with Magistrate Fiona confirming Morven absconded with unmarked Foundry silver and Taro reading Clause Seven aloud -- turns River-Canton away from blanket anti-Foundry suspicion toward shared four-border accountability (beat-193, beat-194).",
        key_facts=[
            "Hideo demands public denunciation of Crucible-Bay in beat-148, and River-Canton fears diplomatic ruin over the Y110 seal in beat-192.",
            "Renji's honesty (beat-193) and Morven's verified silver trail (beat-194) rally River-Canton behind Clause Seven.",
        ],
        partial_criteria="Notes River-Canton distrusted Foundry until Silt-Pass without citing Hideo's beat-148 demand and Fiona's Morven corroboration.",
        spans=[
            ("beat-148", "gesturing sharply toward Envoy Nadira"),
            ("beat-194", "Tide-Assembly preserved Clause Seven"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q6",
        subcategory="bramwell_stokers_shift_from_kuro_orders_to_peaceful_surrender",
        temporal_band="late",
        question="What drives Stoker Captain Bramwell's loyalty pivot between holding Nimbus-Crown's courtyard for Master Kuro (beat-291) and surrendering his stove-keys at the Conclave (beat-295, beat-297)?",
        gold_answer="Commanding eleven Crucible-Bay stokers under Master Kuro's orders at Nimbus-Crown (beat-291), Captain Bramwell witnesses two decisive truths at Zenith Bell: first, Warden Yuna's Squadron Two pins his men cleanly without firing a single lethal arrow (beat-291); second, Taro's five-envoy team and the four republics ring the Fifth Bell in daylight harmony without harming Kuro (beat-294, beat-295). Recognizing Kuro's secret Circle relied on false crisis, Bramwell marches his stokers out peacefully (beat-295), voluntarily hands over his stove-keys at dawn on 18 Galewake, and joins Wing-Captain Garrick guarding the Conclave table (beat-297).",
        key_facts=[
            "Pinned bloodlessly by Squadron Two while watching the five-bell Accord succeed (beat-291, beat-294), Bramwell abandons Kuro's occupation.",
            "He withdraws peacefully (beat-295), surrenders his stove-keys at dawn, and serves as Conclave guard on 18 Galewake Y115 SA (beat-297).",
        ],
        partial_criteria="Notes Bramwell surrendered his stove-keys without citing Squadron Two's bloodless containment and the impact of the Zenith Bell success.",
        spans=[
            ("beat-291", "without a single arrow lo"),
            ("beat-297", "Stoker Captain Bramwell, who voluntarily surrendered his own stove-keys at dawn"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q6",
        subcategory="lock_master_goro_skepticism_to_basin_four_partnership",
        temporal_band="mid",
        question="What converts skeptical Lock-Master Goro into one of Taro's fiercest allies in Reedhaven (beat-124, beat-130, beat-138, beat-142)?",
        gold_answer="Lock-Master Goro begins Tide-Assembly's spring investigation guarding Reedhaven's hydraulic schedules alongside skeptical canal-foremen (beat-124). When Taro stages a live demonstration at Gauge Basin Three on 16 Galewake Y113 SA using Factor Corin's seized gear to prove acoustic tampering, Goro becomes an active partner -- guiding night inspections of the Great Tidal Heat-Sink seawall (beat-130), rejecting a fake Basalt courier's demand to drain Basin Two once Mina tests the wax (beat-138), and timing the 18-minute eclipse sandglass alongside Taro's team on 15 Suncrest (beat-142, beat-145).",
        key_facts=[
            "Taro's live Gauge Basin Three demonstration on 16 Galewake Y113 SA convinces skeptical Lock-Master Goro (beat-124).",
            "Goro then co-leads seawall sweeps (beat-130), blocks the fake Basin Two drain order (beat-138), and runs the eclipse warning horns and 18-minute sandglass (beat-142, beat-145).",
        ],
        partial_criteria="Notes Goro worked with Taro at Basin Four without citing the beat-124 Gauge Basin Three live test or beat-138 Basin Two defense.",
        spans=[
            ("beat-124", "skeptical canal-foremen and Lock-Master Goro gather to test our claims"),
            ("beat-138", "demands Lock-Master Goro drain Basin Two"),
            ("beat-142", "Lock-Master Goro sounds warning horns"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q6",
        subcategory="tomas_ridgewing_refines_blame_from_foundry_to_circle",
        temporal_band="full_arc",
        question="How does Scout Tomas Ridgewing's judgment about Hearth-Foundry culpability refine between Pinion Overlook (beat-007) and Durn-Crag's Open Assay Hall (beat-177, beat-178)?",
        gold_answer="At Pinion Overlook on 07 Galewake Y112 SA, veteran rigger Tomas reflects common border opinion blaming Hearth-Foundry smelters broadly for the sheared wing-spars of the past two winters (beat-007). After Mina detects the triple-flute stamp on Tomas's Y104 bolt (beat-018) and Daria Kilnspark places her smuggled Pit Three ledger beside it under Master Orlo's assay fire on 19 Amberwind Y113 SA (beat-177, beat-178), Tomas distinguishes honest Foundry apprentices like Daria from the rogue high-tin faction -- later working happily alongside Daria and Nadira in High-Pinion's hangar (beat-281).",
        key_facts=[
            "In beat-007, Tomas notes border pilots blamed Hearth-Foundry smelters broadly for broken spars.",
            "Testifying beside Daria in Durn-Crag's Open Assay Hall (beat-177, beat-178), he separates rogue high-tin conspirators from honest Foundry craftspeople (beat-281).",
        ],
        partial_criteria="Notes Tomas testified about the Y104 bolt without contrasting his early broad Foundry blame in beat-007 with his beat-178/281 collaboration with Daria.",
        spans=[
            ("beat-007", "blamed Hearth-Foundry smelters for every broken spar"),
            ("beat-178", "match her smuggled Slagbane alloy ledger against Tomas's Y104 bolt"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q6",
        subcategory="haru_cynical_avoidance_to_open_accord_commitment",
        temporal_band="full_arc",
        question="How does Captain Haru Saltwake's attitude toward official republic treaties and inspections change from Reedhaven (beat-032) and Silt-Pass (beat-152) to Crucible-Bay and Snowspire (beat-251, beat-270)?",
        gold_answer="Early in Book 1, Captain Haru distrusts customs officials, steering Starling into Smugglers' Reed-Slip to avoid Tide-Assembly clerks (beat-032). By 06 Hearthhigh Y113 SA below Silt-Pass, even when Haru offers a covert reed-brake landing around Basalt's iron chain-boom, he backs Taro's choice to hail Magistrate Fiona openly (beat-152). By Amberwind-Snowspire Y114 SA, the former smuggler docks openly beside Guild-Director Orion at Pier Four (beat-251), vaults his vessel with a midship cradle for the Fifth Bell (beat-265), and signals Reedhaven's official Watchtower openly to ride Chancellor Meilin's ice-breakers home (beat-270).",
        key_facts=[
            "Haru moves from dodging Tide-Assembly dock-clerks in Smugglers' Reed-Slip (beat-032) and offering covert reed-brake landings (beat-152).",
            "He becomes an accredited official transport docking beside Orion (beat-251) and signaling Reedhaven's Watchtower openly in beat-270.",
        ],
        partial_criteria="Notes Haru stopped smuggling and carried the Fifth Bell openly without citing his beat-152 covert landing offer or beat-270 Watchtower signal.",
        spans=[
            ("beat-152", "decline Captain Haru's offer of a covert reed-brake landing"),
            ("beat-251", "Captain Haru anchors Starling cleanly at Pier Four"),
            ("beat-270", "Signaling Reedhaven's Watchtower cleanly with Abbot Soren's optical lantern-code"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q6",
        subcategory="taro_revises_diagnosis_of_astrolabe_third_detent",
        temporal_band="full_arc",
        question="How does Taro Windward's understanding of Nimbus-Crown's sticking Third Southeast Detent evolve across beats 002, 098, 162, and 282?",
        gold_answer="In beat-002, Taro assumes with Abbot Soren that the Astrolabe's Third Southeast Detent sticks due to mechanical wear or frost on the brass ring. After Master Bren warns in beat-098 that a sticking third detent indicates an engineered coupling, Taro and Daria open the azimuth cradle on 18 Doldrum Y113 SA and realize hidden bevel-gears sit inside Notch Three (beat-162). Finally, aligning Brother Jiro's rubbing beside Bren's Year One blueprint on 19 Bellwatch Y114 SA flips Taro's view completely: Notch Three was never broken -- its 45-27-15 tooth drop-spindle was intentionally built to couple the Fifth Bell's hollow plinth into the Master Astrolabe (beat-282).",
        key_facts=[
            "Taro progresses from assuming routine brass wear (beat-002) to questioning it after Bren's Tea-Atoll hint (beat-098) and finding hidden bevel-gears (beat-162).",
            "On 19 Bellwatch Y114 SA, Jiro's rubbing reveals Notch Three was never broken, but intentionally links the 45-27-15 gear train into the Fifth Bell plinth (beat-282).",
        ],
        partial_criteria="Notes Taro found gears in the Third Detent without tracing the four-stage epistemic shift across beats 002, 098, 162, and 282.",
        spans=[
            ("beat-098", "sticking third southeast brass detent"),
            ("beat-162", "unlock the Master Wind-Astrolabe beside Abbot Soren"),
            ("beat-282", "It was never broken! Every novice in Nimbus-Crown"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q6",
        subcategory="orlo_and_six_senior_bronze_casters_assay_conversion",
        temporal_band="mid",
        question="What shifts Master Assayer Orlo and Durn-Crag's six senior bronze-casters from skeptical neutrality to stunned support in Durn-Crag's Open Assay Hall on 19 Amberwind Y113 SA (beat-175, beat-178)?",
        gold_answer="Meeting Daria in his shop on 04 Amberwind Y113 SA, Master Assayer Orlo keeps strict empirical detachment, testing weight and acid on their merits (beat-175). Fifteen days later inside Durn-Crag's Open Assay Hall, Orlo places Scout Tomas's charred Y104 copper bolt beside Daria's smuggled Slagbane ledger under acid needles, cupel fire, and twin tuning-forks (beat-178). When cupel heat confirms an exact seventy-eight-twenty-two high-tin match forbidden by civic law, six senior bronze-casters gasp in stunned recognition, converting Basalt's guild experts from skeptical observers into decisive allies (beat-178).",
        key_facts=[
            "Master Assayer Orlo maintains neutral skepticism in beat-175 until testing Tomas's Y104 bolt against Daria's ledger on 19 Amberwind Y113 SA (beat-178).",
            "Acid needles, cupel fire, and twin tuning-forks expose illicit 78-22 bronze, startling six senior bronze-casters into backing the truth (beat-178).",
        ],
        partial_criteria="Notes Orlo proved the alloy match without citing the six senior bronze-casters' reaction or the three test methods.",
        spans=[
            ("beat-175", "weigh a tiny scrap of clean Basalt iron"),
            ("beat-178", "sharp hiss of astonishment passes through six senior bronze-casters"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q6",
        subcategory="foundry_apprentices_silence_to_open_vindication_of_joren",
        temporal_band="late",
        question="How does the public attitude of Crucible-Bay's young furnace apprentices toward the Kilnspark name change between beat-077 and beat-250?",
        gold_answer="After Kuro locked Pit Three and drove Daria out of Crucible-Bay in Y112 SA, young Foundry smiths feared Kuro's Furnace-Safety wardens so deeply that twenty apprentices spent two lonely years only whispering Old Joren Kilnspark's name behind closed doors (beat-077, beat-250). When Daria steps forward during the Ash Eclipse to save Pier Nine and Guild-Director Orion convenes the Grand Hall on 18 Siltfall Y114 SA, those twenty young smiths murmur in open relief and pride as Daria is crowned with an envoy sash and Joren's record is cleared (beat-250).",
        key_facts=[
            "For two years under Kuro's intimidation, twenty young smiths dared whisper Old Joren Kilnspark's name only in private (beat-250).",
            "At the 18 Siltfall Y114 SA Grand Hall assembly, they applaud Daria's envoy investiture openly in daylight (beat-250).",
        ],
        partial_criteria="Notes young Foundry apprentices supported Daria at beat-250 without contrasting their two years of whispering Joren's name.",
        spans=[
            ("beat-077", "docked three weeks' stipend in Kitebloom"),
            ("beat-250", "twenty young smiths spent two lonely years whispering her father's name behind clo"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q6",
        subcategory="abbot_soren_revises_doubts_about_youth_and_monastery_history",
        temporal_band="full_arc",
        question="What two deep assumptions does Abbot Soren Ashbell revise across the story regarding sixteen-year-old Taro's mission (beat-003, beat-299) and Nimbus-Crown's Rotunda architecture (beat-162)?",
        gold_answer="First, Abbot Soren reveals in beat-299 that despite keeping calm outward poise when dispatching Taro on 04 Galewake Y112 SA (beat-003), he privately feared sending an unproven sixteen-year-old apprentice across four hostile borders -- a doubt wholly overturned when nineteen-year-old Taro reconciles all four republics (beat-299). Second, after thirty years as Master Chart-Keeper believing Nimbus-Crown's ledgers recorded every mechanism in the Astrolabe Rotunda, Soren revises his certainty in shock when Daria uncovers the unlogged bevel-gears inside Notch Three on 18 Doldrum Y113 SA (beat-162).",
        key_facts=[
            "Soren confesses he secretly doubted whether unproven 16-year-old Taro could survive four hostile borders before Taro united all four republics (beat-299).",
            "He also discards his 30-year assumption that monastery ledgers documented the entire Astrolabe when Daria uncovers Notch Three's bevel-gears (beat-162).",
        ],
        partial_criteria="Names one of Soren's revised beliefs (Taro's readiness or the Astrolabe's gears) without covering both.",
        spans=[
            ("beat-162", "thirty years as Master Chart-Keeper before becoming Abbot"),
            ("beat-299", "feared sending an unproven apprentice across four hostile borders"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q6",
        subcategory="mina_revises_judgment_of_renji_from_ember_strait_to_silt_pass",
        temporal_band="mid",
        question="Trace Mina Stonehand's evolving trust in Renji Tideweaver from their Ember-Strait shackle clash (beat-084, beat-088) to Silt-Pass's grain-shed confrontation (beat-154).",
        gold_answer="When Renji snaps defensively under storm-fatigue aboard Starling on 30 Doldrum Y112 SA (beat-084), Mina refuses to let the rift fester beneath surface politeness, calling him onto solid basalt on Tea-Atoll on 11 Siltfall to demand direct truth (beat-088). Once Renji owns his Y110 mistake honestly beside Bren's forge (beat-089, beat-193), Mina's trust becomes unshakeable: inside Silt-Pass's grain-shed on 10 Hearthhigh Y113 SA, when Renji offers to turn himself in to protect the team, Mina refuses bluntly and reminds him of their Tea-Atoll covenant so nobody walks in irons (beat-154).",
        key_facts=[
            "After their storm quarrel (beat-084), Mina insists on a direct reckoning on solid Tea-Atoll basalt on 11 Siltfall (beat-088).",
            "Reconciled by Renji's honesty (beat-089), she flatly rejects his self-sacrificing surrender offer in Silt-Pass's grain-shed on 10 Hearthhigh Y113 SA (beat-154).",
        ],
        partial_criteria="Notes Mina defended Renji in beat-154 without linking their beat-084 Ember-Strait rupture and beat-088 Tea-Atoll reckoning.",
        spans=[
            ("beat-088", "settle his storm-deck slip face to face on solid stone"),
            ("beat-154", "Mina refuses bluntly and reminds him of Tea-Atoll"),
        ],
    ))
    return items


def build_q7(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q7",
        subcategory="ash_sovereign_circle_secrecy_unmasking_and_dissolution",
        temporal_band="full_arc",
        question="Trace the organizational arc of the Ash-Sovereign Circle: how long did it operate covertly across the Four Republics, when is its name first spoken aloud, and how are its assets dissolved (beat-292, beat-295, beat-297)?",
        gold_answer="Clandestinely led by Chief Bell-Master Kuro Slagbane for thirty-three years (planting high-tin bronze dampers across aquifers, mines, and cliffs while hiding Clause Seven from public rolls), the Ash-Sovereign Circle remains wholly unnamed across Books 1 through 5 and beats 251-291 (beat-292, beat-295). Its name is spoken aloud for the first time at Zenith Bell on 15 Galewake Y115 SA when Taro confronts Kuro inside Nimbus-Crown's Master Belfry Rotunda, causing Kuro to proclaim the Circle before Daria and Renji disarm him (beat-292). On 18 Galewake Y115 SA at the Four-Republic Conclave, Kuro surrenders all private Ash-Sovereign Circle ledgers and holdings for full civic restitution to Reedhaven's orphans, strained divers, and affected borders (beat-297).",
        key_facts=[
            "Led secretly by Master Kuro Slagbane for 33 years, the Ash-Sovereign Circle remains unnamed throughout beats 001-291 until unmasked in beat-292.",
            "On 18 Galewake Y115 SA, Kuro surrenders all Circle coffers and buried damper charts for civic restitution across the four republics (beat-297).",
        ],
        partial_criteria="Identifies the Ash-Sovereign Circle as Kuro's secret conspiracy without noting its 33-year span, beat-292 unmasking, or beat-297 restitution.",
        spans=[
            ("beat-292", "Thirty-three years of secret bronze cylinders buried under honest towns"),
            ("beat-292", "Ash-Sovereign Circle held this continent from tearing apart"),
            ("beat-295", "every harm the Ash-Sovereign Circle wrought"),
            ("beat-297", "surrenders all Ash-Sovereign Circle holdings for civic restitution"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q7",
        subcategory="nimbus_crown_monastery_neutrality_occupation_and_rebirth",
        temporal_band="full_arc",
        question="Trace the institutional fate of Nimbus-Crown Sky-Monastery from pressured neutral shrine (beat-001, beat-167) through Kuro's armed occupation (beat-253, beat-291) to its restored Five-Bell stewardship (beat-294, beat-299).",
        gold_answer="At the start of Book 1, Nimbus-Crown stands as the neutral Four Belfries monastery housing Abbot Soren, Brother Jiro, and novices, struggling under Cloud-Spire pressure and thirty-day tremors that crack its eastern library corbels in Siltfall Y113 SA until Taro's quartet shores them (beat-001, beat-166, beat-167). In Amberwind Y114 SA, Master Kuro and Stoker Captain Bramwell's eleven Crucible-Bay stokers seize the monastery walls, holding Soren and Jiro captive through Bellwatch (beat-253, beat-276). Liberated bloodlessly on 15 Galewake Y115 SA when Squadron Two pins Bramwell's stokers behind the courtyard grate and the Fifth Bell rings in the Rotunda (beat-291, beat-294), Nimbus-Crown enters peacetime renewal under Brother Jiro's new stewardship (beat-299).",
        key_facts=[
            "Neutral Nimbus-Crown survives structural eastern library shaking (beat-166, beat-167) before being occupied by Kuro and Bramwell's 11 stokers in Amberwind Y114 SA (beat-253, beat-291).",
            "Liberated without bloodshed on 15 Galewake Y115 SA, the monastery gains the permanent Fifth Bell and transitions from Abbot Soren to Brother Jiro (beat-294, beat-299).",
        ],
        partial_criteria="Notes Nimbus-Crown was occupied by Kuro and freed at the end without citing the beat-166/167 eastern corbel stabilization or Jiro's beat-299 succession.",
        spans=[
            ("beat-167", "four-element structural stabilization -- bracing cracked limestone lintels"),
            ("beat-253", "Master Kuro's iron-rigged followers have seized Nimbus-Crown"),
            ("beat-291", "pinning Kuro's bewildered twelve furnace guards safely behind stone walls"),
            ("beat-299", "entrust Nimbus-Crown's Falcon Roost and the Fifth"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q7",
        subcategory="cloud_spire_council_of_thermals_closure_to_armada",
        temporal_band="full_arc",
        question="Trace the political transformation of Cloud-Spire's nine-seat Council of Thermals from six years of airspace closure (beat-159, beat-217) to mobilizing the thirty-glider Accord armada (beat-229, beat-277, beat-286).",
        gold_answer="Presided over at High-Pinion Aerie across nine curved slate seats (beat-229), Cloud-Spire's Council of Thermals enforces a six-year airspace blockade under Warden Yuna's border paranoia (beat-159, beat-229). After Taro and Archivist Kenzo prove the Y082 jetstream decay curve (beat-217, beat-218), Garret Ash-Oar confesses Slagbane cable sabotage (beat-225), and Yuna reverses her own decree after discovering Hina's cliff bolt (beat-227), all nine seats vote unanimously for the Accord on 17 Doldrum Y114 SA (beat-229). Thereafter Cloud-Spire rigs a thirty-glider armada to carry the Fifth Bell and senior delegations across winter mountain shear to Nimbus-Crown (beat-277, beat-286).",
        key_facts=[
            "Cloud-Spire's nine-seat Council of Thermals ends a six-year airspace blockade by unanimous vote on 17 Doldrum Y114 SA (beat-229).",
            "It then commits a 30-glider winter armada to escort the Fifth Bell and four-republic envoys to Nimbus-Crown (beat-277, beat-286).",
        ],
        partial_criteria="Notes the Council reversed its closure vote and sent gliders without giving its 9-seat count, 6-year blockade span, or 30-glider armada size.",
        spans=[
            ("beat-159", "warns that Cloud-Spire's Council of"),
            ("beat-229", "All nine curved slate seats of the Council of Thermals"),
            ("beat-277", "rigging the thirty-glider armada with Archivist Kenzo"),
            ("beat-286", "take Wing One's point glider at First Bell"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q7",
        subcategory="basalt_terrace_quarry_senate_division_to_academy",
        temporal_band="full_arc",
        question="Trace the institutional evolution of Basalt-Terrace's twelve-seat Quarry-Senate from stone-broker intimidation and factional deadlock (beat-023, beat-179, beat-213) to its 10-to-2 Accord vote and academy charter (beat-210, beat-298).",
        gold_answer="Six years prior to Y114 SA, hardline stone-brokers under Senator Gorm intimidated Senator Borin into keeping Mina off Basalt-Terrace's Senate roll (beat-213), and in Y112-Y113 SA the twelve-member Quarry-Senate initially rebuffed sky-charts and attempted to detain Daria (beat-023, beat-174, beat-179). Following Orlo's assay proof (beat-178), Daria's and Tessa's Senate testimony (beat-207, beat-208), and the gallery arch rescue (beat-209), ten Quarry-Senators vote Aye against two holdouts on 26 Kitebloom Y114 SA (beat-210, beat-229), culminating in Basalt-Terrace chartering a joint Stone-and-Wind Academy announced at Nimbus-Crown on 20 Galewake Y115 SA (beat-298).",
        key_facts=[
            "Basalt-Terrace's 12-member Quarry-Senate shifts from Gorm and Varrick's hardline obstruction (beat-179, beat-213) to a 10-to-2 Accord ratification on 26 Kitebloom Y114 SA (beat-210, beat-229).",
            "It seals long-term reform by co-founding a Stone-and-Wind Academy alongside its sister republics (beat-298).",
        ],
        partial_criteria="Notes the Quarry-Senate passed the Accord 10-to-2 without citing its 12-seat total, Gorm's historical coercion, or the beat-298 academy.",
        spans=[
            ("beat-210", "QUARRY-SENATOR BORIN CRAGFOOT (55) stands beside the open bronze tally-chest with all eleven fellow Quarry-Senators"),
            ("beat-229", "Basalt-Terrace voted ten-to-two"),
            ("beat-298", "newly chartered academies"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q7",
        subcategory="hearth_foundry_directorate_capture_purge_and_six_zero_vote",
        temporal_band="full_arc",
        question="Trace the political realignment of Hearth-Foundry's seven-member Guild-Directorate from Kuro's Furnace-Safety dominance (beat-064, beat-141) to Marshal Vane's purge (beat-244, beat-245) and the 6-to-0 ratification (beat-250).",
        gold_answer="In Book 2, Master Kuro dominates Crucible-Bay's seven-seat Guild-Directorate from the Furnace-Safety Committee, stalling pier-ledger audits and censoring dispatches to Guild-Director Orion (beat-064, beat-141). Once Taro presents converging four-republic proof inside Orion's cedar study on 10 Siltfall Y114 SA (beat-244), Harbor Marshal Vane moves over the next two days to purge two Slagbane-indebted magistrates off the harbor rolls (beat-245). Following Kuro's theft of the Ingot and flight during the 15 Siltfall Ash Eclipse (beat-249), all six remaining faithful Directorate chairs vote six Ayes to zero on 18 Siltfall Y114 SA to pledge Crucible-Bay to the Accord (beat-250).",
        key_facts=[
            "Kuro manipulates Hearth-Foundry's 7-member Guild-Directorate until 10 Siltfall Y114 SA (beat-064, beat-244), after which Marshal Vane purges two Slagbane-indebted magistrates (beat-245).",
            "After Kuro flees with the Ingot on 15 Siltfall (beat-249), all six faithful Directorate seats vote 6-0 for Accord ratification on 18 Siltfall Y114 SA (beat-250).",
        ],
        partial_criteria="Notes the Directorate turned against Kuro and voted 6-0 without mentioning the 7-seat structure or Marshal Vane's magistrate purge.",
        spans=[
            ("beat-245", "purge two Slagbane-indebted magistrates off the harbor"),
            ("beat-250", "seven-member Guild-Directorate"),
            ("beat-250", "all six faithful voting chairs of Hearth-Foundry's Guild-Directorate cast six Ayes to zero"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q7",
        subcategory="river_canton_tide_assembly_war_brink_to_monsoon_compact",
        temporal_band="full_arc",
        question="Trace River-Canton's Tide-Assembly evolution from near-war panic (beat-046, beat-048) through conditional Chalice pledging (beat-148) to the Monsoon-Relief grain compact and Accord ratification (beat-194, beat-295).",
        gold_answer="In Raincrest Y112 SA, River-Canton's Tide-Assembly nearly erupts into trade war over a forged Basalt ultimatum before Taro and Meilin defuse the chamber (beat-046, beat-048). After saving Lock-Basin Four during the 15 Suncrest Y113 SA Lunar-Tide Eclipse, Chancellor Meilin pledges River-Canton's celadon Chalice conditionally upon clearing Basalt locks and protecting Clause Seven (beat-148). At the Silt-Pass Tribunal on 22 Snowspire Y113 SA, River-Canton ties its Monsoon-Relief grain compact directly to four-republic revival of Clause Seven (beat-194), culminating in Meilin signing the restored Accord in daylight on 15 Galewake Y115 SA (beat-295).",
        key_facts=[
            "Tide-Assembly narrowly avoids trade war in beat-046/048 and pledges its Chalice conditionally on clearing locks after Basin Four's defense (beat-148).",
            "It links its Monsoon-Relief grain compact to Clause Seven's revival at Silt-Pass (beat-194) and signs the final Accord on 15 Galewake Y115 SA (beat-295).",
        ],
        partial_criteria="Notes Tide-Assembly pledged the Chalice and signed the Accord without citing the Monsoon-Relief grain compact condition in beat-194.",
        spans=[
            ("beat-048", "nearly voting for trade war"),
            ("beat-148", "formally pledges River-Canton's sovereign Accord vote"),
            ("beat-194", "full Monsoon-Relief grain compact on one condition: that all four republics revive Clause Se"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q7",
        subcategory="stonehand_family_split_courtyard_reunion_and_academy",
        temporal_band="full_arc",
        question="Trace the Stonehand family fracture and restoration across Senator Borin Cragfoot, late Sister Mara, and Mina Stonehand from Y108 SA through Y115 SA (beat-033, beat-182, beat-212, beat-213, beat-294, beat-298).",
        gold_answer="Six years before Y114 SA, Senator Borin Cragfoot yielded to Gorm's stone-brokers and omitted his blind niece Mina and late sister Mara's craft-house from Basalt-Terrace's Senate ledger, fracturing the family and leaving Borin's silent confession tablet hidden in Shaft Nine (beat-033, beat-182, beat-213). On 22 Raincrest Y114 SA -- Mina's twentieth birthday -- Borin unlocks Mara's Tier Two pine-courtyard chest and places the six-year tablet in Mina's hands before entrusting Basalt's Keystone to her (beat-212, beat-213, beat-214). Uncle and niece stand side by side to seat Basalt's Keystone at Zenith Bell (beat-294) and unite warmly around Basalt's new Stone-and-Wind Academy (beat-298).",
        key_facts=[
            "Borin fractured the Stonehand family six years earlier by excluding blind Mina and late Mara's craft-house under Gorm's threats (beat-213).",
            "Reconciled over the hidden tactile tablet on Mina's 20th birthday (beat-212, beat-213), uncle and niece jointly seat Basalt's Keystone (beat-294) and celebrate Durn-Crag's new academy (beat-298).",
        ],
        partial_criteria="Notes Borin and Mina reconciled on her 20th birthday without citing Sister Mara, Gorm's pressure, or their joint Zenith Bell seating.",
        spans=[
            ("beat-212", "her mother's quiet pine courtyard"),
            ("beat-213", "Sister Mara -- I kept silent inside Tier One"),
            ("beat-294", "MINA STONEHAND (20) and QUARRY-SENATOR BORIN CRAGFOOT (56)"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q7",
        subcategory="slagbane_ashveil_kilnspark_foundry_lineage_reckoning",
        temporal_band="full_arc",
        question="How do the intertwined Foundry families and apprenticeships of Master Bren Emberpalm, Old Joren & Daria Kilnspark, Master Kuro Slagbane, and Envoy Nadira Ashveil realign across Books 2 through 6 (beat-079, beat-249, beat-261, beat-294, beat-297)?",
        gold_answer="Thirty years before Book 1, Master Bren Emberpalm walked out of Crucible-Bay rather than join young Kuro Slagbane's secretive pride (beat-096, beat-297), while Kuro later locked Pit Three over Joren Kilnspark's death and smeared the Kilnspark name (beat-077, beat-079). Meanwhile, Kuro's own niece Envoy Nadira Ashveil breaks with her uncle's Circle after verifying the Y104 bolt (beat-147), rescues Joren's daughter Daria's republic alongside Orion, restores Joren's master-wright seal by 11 Frostveil Y114 SA (beat-261), co-seats Hearth's Ingot with Daria at Zenith Bell (beat-294), and appeals directly to Uncle Kuro's memory of Bren to secure honest restitution at the Conclave (beat-297).",
        key_facts=[
            "Bren left Crucible-Bay 30 years prior over Kuro's pride (beat-096, beat-297), and Kuro later ruined Joren Kilnspark's standing (beat-077, beat-250).",
            "Kuro's niece Nadira joins Joren's daughter Daria to clear Joren's seal (beat-261), co-seat Hearth's Ingot (beat-294), and bring Kuro to Conclave restitution (beat-297).",
        ],
        partial_criteria="Notes Nadira opposed her uncle Kuro and teamed with Daria without tying in Master Bren's 30-year split and Joren Kilnspark's restored seal.",
        spans=[
            ("beat-261", "father's restored master-wright guild seal"),
            ("beat-294", "DARIA KILNSPARK (19) and ENVOY NADIRA ASHVEIL (26)"),
            ("beat-297", "twenty-year-old apprentice standing beside Master Bren Emberpalm"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q7",
        subcategory="four_craft_fellowship_to_clause_seven_youth_exchange",
        temporal_band="full_arc",
        question="Trace the formation and institutionalization of the cross-border youth group from two fugitives at Lark-Ledge (beat-016) to the four-craft Tea-Atoll oath (beat-100), five-envoy pact (beat-280), and Clause Seven Youth Exchange (beat-299, beat-300).",
        gold_answer="Beginning as Taro and Mina fleeing High-Pinion (beat-016), expanding to include River-Canton's Renji at Silt-Pass (beat-030) and Hearth-Foundry's Daria in Crucible-Bay (beat-070), the four youths formalize their four-element bond on Tea-Atoll's western headland on 26 Amberwind Y112 SA (beat-100). Joined formally by Crucible-Bay's Envoy Nadira Ashveil, all five accredited youths ink Clause Seven around the newly cast Fifth Bell in High-Pinion's hangar on 16 Bellwatch Y114 SA (beat-280). After Nimbus-Crown's ratification, Abbot Soren institutionalizes their model as Clause Seven's permanent Youth Cartographer Exchange under Taro's Inaugural Guide Commission on 22-24 Galewake Y115 SA (beat-299, beat-300).",
        key_facts=[
            "Taro, Mina, Renji, and Daria swear their four-element oath on Tea-Atoll on 26 Amberwind Y112 SA (beat-100) and expand into a five-envoy accord team with Nadira (beat-280).",
            "Abbot Soren and the four republics formalize their mission into Clause Seven's Youth Cartographer Exchange on 22 Galewake Y115 SA (beat-299, beat-300).",
        ],
        partial_criteria="Traces the four main heroes coming together without citing the 26 Amberwind Tea-Atoll oath, Nadira joining the five-envoy pact, or the beat-299 Youth Exchange.",
        spans=[
            ("beat-100", "western basalt crown"),
            ("beat-280", "accredited envoys of Cloud-Spire, Basalt-Terrace, River-Canton, and Hearth-Foundry"),
            ("beat-299", "Inaugural Guide Commission of Clause Seven's Youth Cartographer Exchange"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q7",
        subcategory="reedhaven_dockside_orphanage_crisis_to_conclave_endowment",
        temporal_band="full_arc",
        question="Trace the material and organizational fate of Reedhaven's Pilgrim Raft dockside orphanage from border-tariff roof damage (beat-066, beat-271) through Haru's clandestine patronage (beat-032, beat-150) to Y115 restitution (beat-297).",
        gold_answer="When Basalt-River friction doubled canal timber prices two winters before Y114 SA, Pilgrim Raft's dockside orphanage lost half its cedar roof-shingles, soaking sixteen straw pallets (beat-066, beat-271). Captain Haru secretly rescued the orphanage by taking a twenty-bar Pier Nine haul and quietly feeding silver coins into its blue doorpost box in Raincrest Y112 SA and Suncrest Y113 SA (beat-032, beat-066, beat-150). Rebuilt warm and dry by Snowspire Y114 SA (beat-271), the orphanage receives permanent institutional security at the 18 Galewake Y115 SA Conclave when River-Canton secures direct Ash-Sovereign Circle restitution for Haru's harbor orphans (beat-297).",
        key_facts=[
            "Timber price spikes left half the orphanage roof open over 16 straw pallets until Haru funded repairs via Pier Nine silver and the blue coin-box (beat-032, beat-066, beat-271).",
            "The Four-Republic Conclave awards direct Ash-Sovereign Circle restitution to Captain Haru's harbor orphans on 18 Galewake Y115 SA (beat-297).",
        ],
        partial_criteria="Notes Haru paid to fix the orphanage roof without mentioning the border-tariff price spike or the beat-297 Conclave restitution.",
        spans=[
            ("beat-066", "timber prices down on Reedhaven's outer canals doubled overnight"),
            ("beat-271", "roof leaked cold rain onto sixteen straw pallets"),
            ("beat-297", "restitution toward Captain Haru Saltwake's harbor orphans"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q7",
        subcategory="nimbus_crown_falcon_roost_compromised_to_double_ledger",
        temporal_band="full_arc",
        question="Trace the operational transformation of Nimbus-Crown's Falcon Roost from covert Cloud-Spire surveillance post (beat-006, beat-163) to double-ledger secure relay (beat-165) and peacetime four-border hub (beat-296, beat-299).",
        gold_answer="Across Books 1 to 3, Nimbus-Crown's Falcon Roost quietly routes Warden Yuna's double-banded intercept peregrines under Brother Jiro's coerced management (beat-006, beat-053, beat-163). After Jiro confesses and surrenders his band register on 21 Doldrum Y113 SA, Taro and Abbot Soren reorganize the roost by 24 Doldrum into a double-ledger secure relay shielding genuine intelligence from Yuna's interceptors (beat-164, beat-165). Following the Fifth Bell liberation, single-banded peregrines reconnect all four republics on 16 Galewake Y115 SA (beat-296) and Brother Jiro inherits formal stewardship of the restored roost (beat-299).",
        key_facts=[
            "Compromised by double-banded Cloud-Spire intercept birds across Books 1-3 (beat-006, beat-163), the Falcon Roost is rebuilt into a double-ledger secure relay on 24 Doldrum Y113 SA (beat-165).",
            "After liberation, it resumes rapid four-border post under Brother Jiro's permanent stewardship (beat-296, beat-299).",
        ],
        partial_criteria="Notes Jiro confessed about the double-banded birds without tracking the beat-165 double-ledger conversion and beat-296/299 peacetime restoration.",
        spans=[
            ("beat-164", "FALCONRY LOFT"),
            ("beat-165", "reorganize the Falcon Roost into a double-ledger secure relay"),
            ("beat-296", "single-banded northern peregrine carrying Senior Warden Orin's slate-blue courier quill"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q7",
        subcategory="silt_pass_four_border_tribunal_crisis_and_achievements",
        temporal_band="mid",
        question="Trace the Four-Border Tribunal at Silt-Pass from its snowbound opening (beat-191, beat-192) through its breakthroughs on Y110/Clause Seven (beat-193, beat-194) to averting border war on 05-06 Galewake Y114 SA (beat-198, beat-199, beat-200).",
        gold_answer="Convened by Magistrate Fiona Slate on 18 Frostveil Y113 SA with Senator Borin yielding on Y104 while presenting Assessor Varrick's Y110 seal (beat-191), the Four-Border Tribunal stalls four weeks under blizzards until reconvening on 19 Snowspire (beat-192). There, Renji's unarmored confession and Fiona's Morven corroboration clear River-Canton and put Clause Seven onto the docket (beat-193, beat-194), prompting Borin to withdraw Basalt embargoes (beat-195). When a saboteur plants a forged crimson war-ultimatum during spring thaw (beat-196), Mina exposes its tallow wax before all three republics on 05 Galewake Y114 SA, enabling Taro and Yuna to turn back Cloud-Spire's airborne strike wing and restore border stand-down by 10 Galewake (beat-198, beat-199, beat-200).",
        key_facts=[
            "Opened on 18 Frostveil Y113 SA (beat-191) and reconvened after four winter weeks on 19 Snowspire (beat-192), the Tribunal resolves Y110 via Renji's oath and elevates Clause Seven (beat-193, beat-194).",
            "It neutralizes the forged Galewake war-ultimatum on 05-06 Galewake Y114 SA and brings Cloud-Spire and Basalt to open stand-down (beat-198, beat-199, beat-200).",
        ],
        partial_criteria="Mentions the Silt-Pass Tribunal hearing Renji's confession without citing Assessor Varrick's Y110 seal, the 4-week snow delay, or the Galewake war-ultimatum crisis.",
        spans=[
            ("beat-191", "Four-Border Tribunal opens under Magistrate Fiona's gavel"),
            ("beat-192", "four weeks of snow-bound archive audits"),
            ("beat-200", "witness Senator Borin invite Mina home"),
        ],
    ))

    # --- core_192 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q7",
        subcategory="thirty_glider_armada_and_two_wing_squadrons_nimbus_ascent",
        temporal_band="late",
        question="How is High-Pinion's thirty-glider armada organized operationally on 16 Bellwatch Y114 SA (beat-279) through its 12,000-foot ascent (beat-286, beat-287) and Nimbus-Crown containment (beat-291)?",
        gold_answer="Rather than launch an undivided midnight assault, Taro splits Cloud-Spire's expedition into two coordinated wings on 16 Bellwatch Y114 SA: Warden Yuna's thirty-glider armada lifts the 180-pound Fifth Bell and senior four-republic delegations up the sheltered western thermal, while Taro's five-envoy point wing maneuvers ahead to breach Nimbus-Crown's rooftop collar (beat-279). Launching on 06 Galewake Y115 SA (beat-286) and enduring hurricane-force shear above 12,000 feet on 08 Galewake (beat-287), the force arrives intact on 10 Galewake (beat-288) so Squadron Two pins Bramwell's twelve furnace guards cleanly behind Nimbus-Crown's courtyard grate while the five envoys confront Kuro upstairs (beat-291).",
        key_facts=[
            "Taro splits the northern deployment into Yuna's 30-glider armada (carrying the Fifth Bell and senior delegations) and a 5-envoy vanguard wing (beat-279).",
            "After surviving 12,000-foot gale shear (beat-287), Squadron Two pins Kuro's 12 courtyard guards non-lethally during Zenith Bell (beat-291).",
        ],
        partial_criteria="Mentions 30 gliders flying to Nimbus-Crown without describing the two-wing division or Squadron Two's bloodless courtyard containment.",
        spans=[
            ("beat-279", "thirty-glider armada lift the Fifth Bell and senior delegations"),
            ("beat-287", "twelve thousand feet above the Pine-Needle high ridge"),
            ("beat-291", "Warden Yuna Galehelm's Squadron Two hovers silently"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q7",
        subcategory="shaft_nine_mining_crew_and_quarry_guild_stabilization",
        temporal_band="full_arc",
        question="Trace the structural and organizational battles inside Durn-Crag's Shaft Nine and Quarry-Guild from Y112 SA tremors (beat-024, beat-025) through bribed carter sabotage (beat-181, beat-184) to the damper vault extraction (beat-233, beat-234).",
        gold_answer="Beneath Durn-Crag's Senate floor, Forewoman Tessa's Shaft Nine quarry crew suffers premature thirty-day D-flat pulses that snap oak props above apprentices Kel and Nori on 28 Galewake Y112 SA (beat-024, beat-025). By Cinderleaf Y113 SA, Tessa shores the north haulage drift with double oak wedges (beat-181, beat-182), surviving a 10 Cinderleaf collapse triggered by two bribed scree-carters targeting Daria's ledger and clerks Darin and Pell (beat-184). After winning Basalt's Senate vote, Mina locates the concealed damper vault directly beneath twelve tiers of stone on 24 Doldrum Y114 SA, where Tessa, Borin, and quarry-wardens extract and silence the D-flat bronze pillar permanently by 25 Doldrum (beat-233, beat-234).",
        key_facts=[
            "Shaft Nine's crew endures thirty-day D-flat fractures (beat-024, beat-025) and a 10 Cinderleaf Y113 SA collapse caused by two bribed scree-carters (beat-181, beat-184).",
            "On 24-25 Doldrum Y114 SA, Borin, Tessa, and Mina extract the concealed bronze damper vault beneath twelve tiers of the Senate floor (beat-233, beat-234).",
        ],
        partial_criteria="Mentions Shaft Nine collapses without tracking the beat-184 bribed carters and beat-233/234 Senate damper vault removal.",
        spans=[
            ("beat-181", "two assigned scree-carters"),
            ("beat-233", "pry the disguised compass-rose slide-pins"),
            ("beat-234", "Descending into the shored Senate damper vault"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q7",
        subcategory="reedhaven_lock_master_goro_and_basin_houseboat_watch",
        temporal_band="mid",
        question="How do Reedhaven's Lock-Master Goro, Healer Sana, and canal crews organize civilian protection across the Basin Four crisis (beat-135, beat-139, beat-142) and the Snowspire ice thaw (beat-270)?",
        gold_answer="After Diver Korak's capture exposes Kuro's eclipse threat on 28 Kitebloom Y113 SA, Lock-Master Goro seals Basin Four behind heavy oak quarantine bulkheads (beat-135). Ahead of the 15 Suncrest eclipse, Renji and Healer Sana quietly shift vulnerable civilian houseboats out of Basin Two under storm-mooring cover (beat-139), while Goro clears every canal slip with warning horns on 15 Suncrest so zero civilians die when the breakwater surges (beat-142, beat-229). Later on 08 Snowspire Y114 SA, Meilin's harbor crews dispatch iron-shod canal ice-breakers to bring Starling and the Fifth Bell safely into port (beat-270).",
        key_facts=[
            "Goro seals Basin Four with oak bulkheads (beat-135) and clears all canal slips with horns ahead of the 15 Suncrest eclipse (beat-142).",
            "Renji and Healer Sana relocate civilian houseboats under storm-mooring cover (beat-139), and Meilin's ice-breakers clear Starling's entry in Snowspire (beat-270).",
        ],
        partial_criteria="Notes Reedhaven cleared the harbor for the eclipse without citing Goro's oak bulkheads, Sana/Renji's houseboat shift, or the Snowspire ice-breakers.",
        spans=[
            ("beat-135", "heavy oak bulkheads seal Basin Fou"),
            ("beat-139", "shift civilian houseboats away from Basin Two under storm-mooring cover"),
            ("beat-270", "iron-shod canal ice-breakers surge out"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q7",
        subcategory="high_pinion_wind_harp_watch_sabotage_and_unity",
        temporal_band="late",
        question="How does High-Pinion's Wind-Harp Watch respond to Garret Ash-Oar's stay-cable sabotage on 08-09 Doldrum Y114 SA (beat-220, beat-222, beat-223, beat-224)?",
        gold_answer="When High-Pinion's Wind-Harp Chimneys groan in flat dissonance on 18 Suncrest Y114 SA, patrol scouts and Taro's team inspect the bridge cables (beat-220). Three weeks later during Renji's 21st birthday evening on 08 Doldrum, Mina detects rhythmic filing vibrations down the Wind-Harp tower wires, allowing Taro, Warden Yuna, and bridge wardens to set an honest craftsman's trap (beat-222). When saboteur Garret Ash-Oar severs an outer tension strand and hurls flare-sparks at Nightwatch Bell, Taro catches the cable, Daria deflects fire, Renji secures slack, and bridge wardens haul Garret off the hemp safety net-deck without stray arrows or burned planks (beat-223, beat-224).",
        key_facts=[
            "Prompted by Mina sensing rhythmic filing on the Wind-Harp tower wires on 08 Doldrum Y114 SA, Yuna and Taro trap saboteur Garret Ash-Oar (beat-222, beat-223).",
            "Wardens and companions save the bridge without stray arrows or fire damage and arrest Garret unharmed on the net-deck (beat-220, beat-224).",
        ],
        partial_criteria="Notes High-Pinion stopped a cable saboteur without mentioning Mina feeling the filing vibrations or the zero-arrow trap.",
        spans=[
            ("beat-220", "Wind-Harp Chimneys groan suddenly in eerie flat dissonance"),
            ("beat-222", "feels rhythmic filing vibrations down the Wind-Harp tower wires"),
            ("beat-223", "catch the whipping cable while Daria deflects fire"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q7",
        subcategory="crucible_bay_harbor_watch_and_magistracy_cleanup",
        temporal_band="late",
        question="How do Crucible-Bay's Harbor Watch and civil magistracy transform between Doldrum Y112 SA (beat-079, beat-081) and Amberwind Y114 SA (beat-245, beat-246, beat-251)?",
        gold_answer="In Doldrum Y112 SA, Crucible-Bay's harbor wardens under Sergeant Brann enforce Master Kuro's emergency Furnace-Safety dockets and chain the breakwater harbor against fugitives (beat-079, beat-081). After Taro presents proof to Guild-Director Orion on 10 Siltfall Y114 SA (beat-244), Harbor Marshal Vane swiftly purges two Slagbane-indebted magistrates off the harbor rolls across 10-12 Siltfall (beat-245), coordinates full evacuation of Crucible-Bay's Lower Quays ahead of the 15 Siltfall Ash Eclipse (beat-246), and commands winter stone-crews rebuilding Old Brine Gate's granite seawall by 15 Amberwind (beat-251).",
        key_facts=[
            "Crucible-Bay's harbor security shifts from enforcing Kuro's emergency dockets (beat-079) to purging two Slagbane-indebted magistrates under Marshal Vane (beat-245).",
            "The reformed Watch evacuates Lower Quay before the 15 Siltfall Ash Eclipse (beat-246) and rebuilds Old Brine Gate seawall (beat-251).",
        ],
        partial_criteria="Notes Marshal Vane reformed Crucible-Bay's harbor without citing Sergeant Brann's Doldrum sweeps or the Lower Quay evacuation.",
        spans=[
            ("beat-079", "Master Kuro ordered every lower harbor arcade combed"),
            ("beat-245", "purge two Slagbane-indebted magistrates off the harbor"),
            ("beat-246", "completing Lower Quay's evacuation"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q7",
        subcategory="glass_blower_arcade_and_potter_guild_silent_allies",
        temporal_band="full_arc",
        question="What role do Crucible-Bay's ordinary Glass-Blower Arcade and potter artisans (Master Halen Claywheel and Glass-Master Olin) play from Doldrum Y112 SA through Siltfall Y114 SA (beat-076, beat-079, beat-080, beat-250)?",
        gold_answer="When Kuro's wardens hunt Daria and Taro's companions across Crucible-Bay in Doldrum Y112 SA, retired potter Master Halen Claywheel hides all four youths in his back-kiln cellar out of loyalty to Daria's late father (beat-076, beat-079), while Glass-Master Olin's amber lantern crates conceal them in the Glass-Blower Arcade during Nadira's misdirection of Sergeant Brann (beat-080). Halen's cellar again shelters Taro's team upon returning on 08 Siltfall Y114 SA (beat-242), and by 18 Siltfall amber-glass apprentices from Master Olin's roof terrace pack Guild-Directorate Grand Hall cheering Crucible-Bay's Accord vote (beat-250).",
        key_facts=[
            "Master Halen shelters the fugitives in his pottery cellar twice (beat-076, beat-242), and Glass-Master Olin's lantern crates hide them in the arcade (beat-080).",
            "Master Olin's amber-glass apprentices fill Grand Hall galleries cheering Crucible-Bay's 6-0 Accord vote on 18 Siltfall Y114 SA (beat-250).",
        ],
        partial_criteria="Mentions Halen hiding Daria without noting Olin's arcade crates, Halen's beat-242 second refuge, and Olin's apprentices at Grand Hall.",
        spans=[
            ("beat-076", "retired potter's volcanic cellar behind the Glass-Blower Arcade"),
            ("beat-080", "Glass-Master Olin's amber lantern crates"),
            ("beat-250", "amber-glass apprentices from Master Olin's roof terrace"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q7",
        subcategory="neutral_tea_atoll_refuge_to_four_republic_foundry",
        temporal_band="full_arc",
        question="How does Neutral Tea-Atoll's functional role in the continent's politics evolve from Book 2 (beat-085, beat-096) to Book 6 (beat-256, beat-257, beat-265)?",
        gold_answer="Situated 105 leagues west of Crucible-Bay under zero republic flags, Neutral Tea-Atoll first serves as a hurricane-beaten sanctuary where Taro's four-element quartet trains beside Master Bren and uncovers the hidden Fifth Bell Casting-Mold beneath his camellia roastery (beat-085, beat-086, beat-096). In Amberwind-Frostveil Y114 SA, that quiet island refuge transforms into an active neutral Four-Republic Foundry: Envoy Nadira joins Bren and the quartet on 26 Amberwind to pack four regional earths into the headland casting pit and forge, smelt, and tune the 180-pound Fifth Bell free from Kuro's interference (beat-256, beat-257, beat-265).",
        key_facts=[
            "Neutral Tea-Atoll (105 leagues west of Crucible-Bay under zero republic flags) first serves as a Book 2-3 training refuge hiding the Fifth Bell mold (beat-085, beat-096).",
            "In Book 6, it hosts all four regional elements and Envoy Nadira to cast and tune the Fifth Bell safely (beat-256, beat-257, beat-265).",
        ],
        partial_criteria="Notes Tea-Atoll was Bren's island where the Fifth Bell was cast without emphasizing its zero-flag neutrality 105 leagues west and two distinct stays.",
        spans=[
            ("beat-085", "Hundred and five leagues straight west of Crucible-Bay, zero republic flags"),
            ("beat-256", "introduce Envoy Nadira Ashveil to Master Bren Emberpalm"),
            ("beat-257", "coastal casting pit"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q7",
        subcategory="kuro_stoker_garrison_occupation_and_bloodless_dissolution",
        temporal_band="late",
        question="What force does Master Kuro deploy to hold Nimbus-Crown Sky-Monastery in Y114-Y115 SA, and how is that occupation dissolved without casualties on 15-18 Galewake Y115 SA (beat-253, beat-291, beat-295, beat-297)?",
        gold_answer="After fleeing Crucible-Bay across Ash-Gorge (beat-249), Master Kuro occupies Nimbus-Crown Sky-Monastery using Stoker Captain Bramwell and eleven Crucible-Bay furnace stokers -- twelve guards in total -- who lock down the belfries and lower courtyard (beat-253, beat-291, beat-295). At Zenith Bell on 15 Galewake Y115 SA, Warden Yuna's Squadron Two hovers silently over the iron courtyard grate, trapping all twelve stokers peacefully while the five envoys resolve the Rotunda crisis upstairs (beat-291). At Fourth Bell Bramwell's eleven stokers withdraw peacefully (beat-295), and on 18 Galewake Bramwell surrenders his stove-keys at dawn (beat-297).",
        key_facts=[
            "Master Kuro holds Nimbus-Crown with Stoker Captain Bramwell and 11 Crucible-Bay stokers (12 guards total, beat-291, beat-295).",
            "Squadron Two pins them bloodlessly behind the courtyard grate during Zenith Bell (beat-291), after which Bramwell surrenders his stove-keys and withdraws peacefully (beat-295, beat-297).",
        ],
        partial_criteria="Notes Kuro occupied Nimbus-Crown with Foundry stokers without citing Captain Bramwell, the 12-guard headcount, and Squadron Two's bloodless pin.",
        spans=[
            ("beat-291", "Kuro's bewildered twelve furnace guards"),
            ("beat-295", "Captain Bramwell and his eleven Crucible-Bay stokers"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q7",
        subcategory="lark_ledge_outpost_isolated_shed_to_northern_relay",
        temporal_band="full_arc",
        question="How does Lark-Ledge Glider Outpost's role evolve between Book 1 (beat-016, beat-019) and Books 4-6 (beat-159, beat-160, beat-281)?",
        gold_answer="Forty-five leagues south of Nimbus-Crown (beat-160), Scout Tomas Ridgewing's Lark-Ledge Glider Outpost operates in Galewake Y112 SA as an isolated granite repair apron sheltering fugitives from Upper Pinion patrol gliders (beat-016, beat-019). By Doldrum Y113 SA, Tomas maintains freshly patched Silk-Wing gliders there as a critical bypass staging post between Charter Track Seven and Nimbus-Crown (beat-159, beat-160), before Tomas himself brings his thirty-five years of Lark-Ledge rigging skill directly into High-Pinion's hangar to ready the thirty-glider armada in Bellwatch Y114 SA (beat-281).",
        key_facts=[
            "Located 45 leagues south of Nimbus-Crown, Lark-Ledge shifts from a dangerous fugitive refuge in Y112 SA (beat-016, beat-019) to a vital staging base launching Taro and Daria north in Doldrum Y113 SA (beat-159, beat-160).",
            "Its rigger Scout Tomas joins High-Pinion's central hangar to prepare the 30-glider armada in Bellwatch Y114 SA (beat-281).",
        ],
        partial_criteria="Identifies Lark-Ledge as Tomas's repair shed in Book 1 without noting its beat-159/160 staging launch or Tomas joining High-Pinion's armada in beat-281.",
        spans=[
            ("beat-019", "three Upper Pinion patrol gliders crest North Crag"),
            ("beat-160", "ride the morning ridge thermals forty-five leagues to Nimbus-Crown"),
            ("beat-281", "veteran Lark-Ledge glider-rigger SCOUT TOMAS RIDGEWING (35)"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q7",
        subcategory="healer_sana_mist_clinic_inclusive_telemetry_to_fleet_medical",
        temporal_band="full_arc",
        question="Trace how Healer Sana Mistbrook's Floating Mist-Clinic expands its civic impact from a local Lotus-Arch clinic (beat-036, beat-037) to an Accord-wide medical pillar (beat-139, beat-284, beat-287).",
        gold_answer="Moored on Reedhaven's Lotus-Arch Canal, Healer Sana's Floating Mist-Clinic preserves tactile knotted-cord thermal records accessible to blind artisans and brews Salt-Crust Tea (beat-036, beat-037). During the Y113 SA Lunar-Tide Eclipse crisis, Sana mobilizes with Renji to shift civilian houseboats safely away from Basin Two (beat-139). In Snowspire Y114 SA, her clinic bakes and seals sixty-four double-strength Salt-Crust Tea wafers inside two cedar tins (beat-271, beat-284), equipping every tandem glider across Cloud-Spire's thirty-glider armada and saving Taro through 12,000-foot Resonance Strain (beat-284, beat-287).",
        key_facts=[
            "Sana's Floating Mist-Clinic supplies tactile knotted-cord thermal charts (beat-037) and coordinates houseboat storm-moorings during the Basin Four crisis (beat-139).",
            "It provisions all 30 armada gliders with 64 double-strength Salt-Crust Tea wafers for the Y115 mountain crossing (beat-271, beat-284, beat-287).",
        ],
        partial_criteria="Notes Sana ran a Reedhaven clinic and made Salt-Crust Tea without linking her tactile cords, Basin Two houseboat rescue, and 64-wafer fleet supply.",
        spans=[
            ("beat-037", "tactile knotted-cord pulse charts"),
            ("beat-139", "shift civilian houseboats away from Basin Two"),
            ("beat-284", "two cedar tins of sixty-four double-strength Salt-Crust Tea wafers"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q7",
        subcategory="post_accord_four_republic_academies_and_apprenticeships",
        temporal_band="late",
        question="What permanent cross-border institutions and public postings emerge across the Four Republics during the week following the 15 Galewake Y115 SA Accord ratification (beat-296, beat-297, beat-298, beat-299)?",
        gold_answer="Within days of Clause Seven's daylight ratification on 15 Galewake Y115 SA, four coordinated institutions take root: (1) Cloud-Spire posts four clean copies of Clause Seven openly on apprentices' boards with zero tariff asterisks (beat-296); (2) the Four-Republic Conclave establishes Ash-Sovereign Circle restitution funds for Reedhaven's orphans and Resonance Strain survivors (beat-297); (3) Basalt-Terrace and sister delegations charter joint academies including Durn-Crag's Stone-and-Wind Academy (beat-298); and (4) Abbot Soren and the four republics launch Clause Seven's permanent Youth Cartographer Exchange led by Taro (beat-299).",
        key_facts=[
            "Cloud-Spire posts Clause Seven publicly for apprentices (beat-296), and the Conclave orders Circle restitution for orphans and injured divers (beat-297).",
            "The delegations charter joint inter-republic academies including Durn-Crag's Stone-and-Wind body (beat-298) plus Clause Seven's Youth Cartographer Exchange (beat-299).",
        ],
        partial_criteria="Mentions post-war academies or the Youth Exchange without covering all four post-ratification institutions across beats 296-299.",
        spans=[
            ("beat-296", "read Clause Seven posted openly on th"),
            ("beat-297", "restitution toward Captain Haru Saltwake's harbor orphans"),
            ("beat-298", "shake hands joyfully across newly chartered academies"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q7",
        subcategory="kuors_regional_sabotage_cells_dismantled_across_books",
        temporal_band="full_arc",
        question="Trace how Master Kuro's dispersed regional sabotage operatives across Tea-Atoll, Reedhaven, Durn-Crag, Silt-Pass, and High-Pinion are neutralized one by one across Books 2 through 5 (beat-095, beat-135, beat-145, beat-184, beat-199, beat-224).",
        gold_answer="Across four regions, every covert cell tied to Kuro's network is neutralized alive without deadly retaliation: Factor Corin Grate and three agents aboard Saffron-Finch are captured on Tea-Atoll (beat-095); Koji Marshward's dock plot and Diver Korak are apprehended in Reedhaven (beat-125, beat-135) before Mina shears Diver Vesh's submerged Basin Four collar (beat-145); two bribed scree-carters are exposed in Shaft Nine (beat-184); tallow-wax courier Harek is caught on barley-sacks at Silt-Pass (beat-199); and Wind-Harp saboteur Garret Ash-Oar is dropped unharmed into High-Pinion's safety net (beat-224), leaving Kuro isolated by Book 6.",
        key_facts=[
            "Operational agents neutralized non-lethally include Corin's four-man Saffron-Finch crew (beat-095), Koji and Divers Korak and Vesh in Reedhaven (beat-125, beat-135, beat-145).",
            "Inland cells fall via Shaft Nine's bribed carters (beat-184), Silt-Pass courier Harek (beat-199), and High-Pinion saboteur Garret Ash-Oar (beat-224).",
        ],
        partial_criteria="Lists some defeated villains without covering the full cross-regional sequence (Tea-Atoll, Reedhaven, Shaft Nine, Silt-Pass, High-Pinion).",
        spans=[
            ("beat-095", "Factor Corin Grate and his three unharmed couriers"),
            ("beat-135", "questioning Diver Korak"),
            ("beat-184", "two bribed carters trip the lower south cross-cut wedges"),
            ("beat-224", "drag the unharmed saboteur clear"),
        ],
    ))
    return items


def build_q8(um: dict[str, Any], sha: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    # --- core_96 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=1, split="core_96", category="Q8",
        subcategory="sky_accord_calendar_months_hexad_and_bells_rules",
        temporal_band="full_arc",
        question="State the exact structural rules of the Sky-Accord (SA) calendar -- including its twelve months, days per month, six-day Hexad cycle, and daily Bells -- and verify the 49-day countdown from 26 Snowspire Y114 SA to 15 Galewake Y115 SA (beat-001, beat-201, beat-275).",
        gold_answer="The Sky-Accord (SA) calendar comprises twelve 30-day months totaling exactly 360 days per year: Galewake, Kitebloom, Raincrest, Suncrest, Hearthhigh, Doldrum, Siltfall, Amberwind, Cinderleaf, Frostveil, Bellwatch, and Snowspire (confirmed by 18 Galewake Y114 to 15 Galewake Y115 equaling 357 days, beat-201). Days run on a strict six-day Hexad cycle ordered by (day - 1) % 6: Windday (day 1), Stoneday (day 2), Tideday (day 3), Kilnday (day 4), Chimeday (day 5), and Restday (day 6) (beat-001, beat-275). Daily time progresses across six primary watches: First Bell, Second Bell, Zenith Bell, Fourth Bell, Vespers Bell (also referenced as Fifth Bell in ceremonial dispatches), and Nightwatch Bell (beat-001, beat-295). Counting from 26 Snowspire Y114 SA (Stoneday) across 4 remaining Snowspire days plus 30 Bellwatch days plus 15 Galewake days yields exactly 49 days to Zenith Bell on 15 Galewake Y115 SA (Tideday) (beat-275).",
        key_facts=[
            "Every SA year has 12 months of 30 days (360 days total: Galewake through Snowspire), validated by 357 days from 18 Galewake Y114 to 15 Galewake Y115 (beat-201).",
            "The 6-day Hexad cycles deterministically via (day-1)%6 through Windday, Stoneday, Tideday, Kilnday, Chimeday, Restday, alongside First, Second, Zenith, Fourth, Vespers, and Nightwatch Bells.",
            "From 26 Snowspire Y114 SA to 15 Galewake Y115 SA spans 4 + 30 + 15 = 49 days (beat-275).",
        ],
        partial_criteria="Names some SA months or the 6-day Hexad without giving all 12 months, the 30-day/360-day rule, and the 49-day beat-275 calculation.",
        spans=[
            ("beat-001", "Kilnday morning, the fourth of Galewake"),
            ("beat-201", "confirm the immovable Y115 Great Convergence date"),
            ("beat-275", "Twenty-Sixth Snowspire -- exactly forty-nine"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=2, split="core_96", category="Q8",
        subcategory="year_one_accord_five_bell_law_and_clause_seven_override",
        temporal_band="full_arc",
        question="Explain the two foundational governance and acoustic rules of the Year One SA Sky-Monastery Accord uncovered in beat-051, beat-097, beat-128, and beat-194 -- and how Crucible-Bay's Charter omitted one of them.",
        gold_answer="First, Master Bren demonstrates in beat-097 that the Year One Accord relies on an acoustic Five-Bell Law: four separate Keystones (Air, Earth, Water, Fire) produce clashing intervals when sounded alone and require a central Fifth Bell cast from all four regional earths to unite them without destructive harmonic surge (beat-097, beat-257, beat-294). Second, Article/Clause Seven of the Year One Charter mandates that each Sovereign Republic exchange two junior cartographers, stone-tuners, hydro-keepers, and furnace-hands across borders to prevent concealed tampering or famine (beat-194). Thirty years prior to Y115 SA, Crucible-Bay's public rolls illegally excised Clause Seven (beat-051, beat-128, beat-295), while Cloud-Spire dropped it from Council reading after a Year Sixty fire (beat-194) -- leaving only River-Canton and Abbot Soren holding intact copies until its restoration (beat-194, beat-295).",
        key_facts=[
            "The Five-Bell acoustic law dictates that four Keystones clash destructively unless unified by a fifth bronze bell forged of all four earths (beat-097, beat-257).",
            "Clause Seven mandates cross-border youth artisan exchanges (two per republic) to audit against tampering (beat-194).",
            "Crucible-Bay unlawfully excised Clause Seven 30 years earlier and Cloud-Spire dropped it after a Year 60 fire, whereas River-Canton and Nimbus-Crown preserved it (beat-051, beat-128, beat-194, beat-295).",
        ],
        partial_criteria="Identifies either the Fifth Bell necessity or Clause Seven's youth exchange without detailing the Year 60 fire, 30-year Foundry omission, and beat-194 statutory wording.",
        spans=[
            ("beat-097", "four sharp, separate, slightly clashing clicks"),
            ("beat-128", "Hearth-Foundry's incomplete Accord charter"),
            ("beat-194", "each Sovereign Republic pledges two junior cartographers, stone-tuners, hydro-keepers"),
            ("beat-295", "excised unlawfully from Crucible-Bay's public rolls three decades prior"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=3, split="core_96", category="Q8",
        subcategory="resonance_strain_threshold_and_salt_crust_tea_rule",
        temporal_band="full_arc",
        question="Define the physiological mechanism of Resonance Strain, the exertion limit demonstrated on Tea-Atoll (beat-103), and the exact therapeutic rule for Healer Sana's Salt-Crust Tea and double-strength wafers (beat-075, beat-284, beat-287).",
        gold_answer="Resonance Strain occurs when practitioners channel heavy elemental output against unnatural D-flat interference or violent pressure shear, producing inner-ear ringing, jaw-hinge pressure, vertigo, and blinding temple hum (beat-004, beat-031, beat-075, beat-287). On Tea-Atoll, Taro discovers pushing past seven rapid shifts into an eighth consecutive pressure inversion triggers acute dizziness requiring four quiet rest days (beat-103, beat-104). Mild strain settles with ginger water and breath (beat-004, beat-005), whereas acute strain is rapidly cleared by Healer Sana's kelp-and-ginger Salt-Crust Tea (beat-075) or half a double-strength Salt-Crust Tea wafer dissolved in lukewarm flask water -- clearing ring-ear within ten breaths (beat-284, beat-287).",
        key_facts=[
            "Heavy channeling against D-flat shear triggers Resonance Strain (inner-ear hum, vertigo, jaw-hinge pressure), peaking on Taro's eighth rapid shift in beat-103.",
            "Sana's kelp-and-ginger Salt-Crust Tea (beat-075) and half a double-strength wafer dissolved in lukewarm water clear acute ring-ear within ten breaths (beat-284, beat-287).",
        ],
        partial_criteria="Defines Resonance Strain and names Salt-Crust Tea without citing the 8-shift threshold (beat-103) or the half-wafer ten-breath rule (beat-284).",
        spans=[
            ("beat-103", "pushing through an eighth rapid pressure shift"),
            ("beat-075", "kelp-and-g"),
            ("beat-284", "half a wafer dissolved in lukewarm flask water cleared Taro's ring-ear inside ten breaths"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=4, split="core_96", category="Q8",
        subcategory="seventy_eight_twenty_two_high_tin_bronze_d_flat_law",
        temporal_band="full_arc",
        question="Explain the metallurgical composition and thirty-day acoustic sabotage rule of Master Kuro's illicit castings across all four republics (beat-024, beat-078, beat-110, beat-124, beat-178).",
        gold_answer="Master Kuro's secret workshops smelt an illegal seventy-eight-part copper to twenty-two-part tin (78-22) high-tin bronze alloy stamped with a triple-flute mark (beat-070, beat-078, beat-124, beat-178) -- an alloy prohibited in civilian aqueduct or mine rings (beat-178). When brought up to operating warmth inside stone shafts, sea-breakwaters, or canyon walls, these 78-22 castings lock onto an artificial D-flat resonant frequency that propagates destructive thirty-day pressure drops and structural shear across aquifers, jetstreams, and fault lines -- driving the exact thirty-day tremor pulses recorded in Shaft Nine, Tea-Atoll barometers, and Year Eighty-Two charts (beat-024, beat-110, beat-124, beat-179).",
        key_facts=[
            "Kuro's covert rings use an illicit 78-22 copper-tin high-tin bronze formula forbidden in civilian engineering (beat-070, beat-124, beat-178).",
            "Warmed in place, they emit D-flat resonance that drives synchronized 30-day pressure dips and seismic/wind-shear spikes (beat-024, beat-110, beat-124).",
        ],
        partial_criteria="Identifies 78-22 high-tin bronze or D-flat 30-day cycles without linking the alloy composition, warming activation, and cross-border tremor/barometer timing.",
        spans=[
            ("beat-070", "seventy-eight part"),
            ("beat-124", "brings seventy-eight-twenty-two high-tin bronze up to operating warmth"),
            ("beat-110", "exact thirty-day tremor mark in Frostveil"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=5, split="core_96", category="Q8",
        subcategory="third_detent_mechanical_gearing_and_spring_catch_override",
        temporal_band="late",
        question="State the exact gear ratios and mechanical override rule governing Nimbus-Crown's Master Wind-Astrolabe Third Southeast Detent (beat-162, beat-282, beat-293, beat-294).",
        gold_answer="Hidden beneath the third southeast notch of Nimbus-Crown's Master Wind-Astrolabe sits an unlogged brass bevel-gear train (beat-162) comprising a forty-five-tooth main wind-wheel driving a twenty-seven-tooth brass idler, which drives a fifteen-tooth vertical drop-spindle descending straight into the hollow limestone plinth beneath the Fifth Bell (beat-282). Unlike Notches One and Two, Notch Three houses a raised brass detent dog braced against a stiff forty-five-degree tempered bronze leaf-spring catch (beat-282, beat-293). During harmonic overload, an operator must force the bronze wheel southeast past that forty-five-degree spring catch to lock Notch Three home, then ease it gently back into alignment as all four Keystones seat (beat-293, beat-294).",
        key_facts=[
            "Notch Three couples a 45-tooth main wheel -> 27-tooth idler -> 15-tooth vertical drop-spindle into the Fifth Bell's hollow plinth (beat-282).",
            "Unlocking it requires forcing the wheel southeast past a 45-degree tempered bronze leaf-spring catch before easing it into harmonic lock alongside four Keystones (beat-293, beat-294).",
        ],
        partial_criteria="Notes Notch Three connects to the Fifth Bell without specifying the 45-27-15 tooth gear train and the 45-degree leaf-spring override.",
        spans=[
            ("beat-282", "forty-five teeth on the main wind-wheel driving twenty-seven teeth on the brass idler, driving fifteen teeth"),
            ("beat-282", "Trace this raised brass detent dog right under my thumb"),
            ("beat-293", "past the tempered bronze leaf-spring -- locking the detent dog dead home onto Notch Three"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=6, split="core_96", category="Q8",
        subcategory="minor_lunar_tide_eclipse_fire_dimming_and_five_breath_rule",
        temporal_band="mid",
        question="What elemental constraint occurs during the eighteen-minute Y113 SA Minor Lunar-Tide Eclipse (15 Suncrest), and why does Master Bren's five-breath rule override Daria's impulse to dump charcoal (beat-143, beat-144, beat-145)?",
        gold_answer="When Earth's shadow swallows the moon on 15 Suncrest Y113 SA for an eighteen-minute full eclipse timed on Lock-Master Goro's sandglass, Fire-Craft dims sharply across Reedhaven (beat-143, beat-144, beat-145). Facing Diver Vesh's vortex at Lock-Basin Four, Daria offers to dump all three charcoal flasks at once onto her tripod brazier to force raw heat (beat-144). Remembering Master Bren's five-breath pacing rule, Taro overrides that surge -- preventing wasted fuel burnout or uncontrolled thermal flash -- and coordinates rhythmic five-breath ember pulses while venting air upward so Mina can drive her chisel into the central bronze collar with two minutes left on the glass (beat-144, beat-145).",
        key_facts=[
            "The 18-minute Minor Lunar-Tide Eclipse on 15 Suncrest Y113 SA dims Fire-Craft sharply (beat-143, beat-144).",
            "Applying Bren's five-breath pacing overrides Daria's three-flask dump, preserving controlled thermal output until Mina shears the collar with two minutes remaining (beat-144, beat-145).",
        ],
        partial_criteria="Notes Fire-Craft weakened during the 18-minute eclipse without mentioning Daria's 3-flask offer and Bren's 5-breath override rule.",
        spans=[
            ("beat-143", "eighteen-minute eclipse"),
            ("beat-144", "Daria offers to dump all three charcoal flasks at once"),
            ("beat-144", "Master Bren's five-"),
            ("beat-145", "two minutes left on Goro's eighteen-minute sand-glass"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=7, split="core_96", category="Q8",
        subcategory="solar_annular_ash_eclipse_four_minute_fire_blackout",
        temporal_band="late",
        question="What extreme elemental suppression rule governs the Y114 SA Solar-Annular Ash Eclipse (15 Siltfall), and what non-Fire workaround solves it on Pier Nine (beat-202, beat-246, beat-247, beat-248)?",
        gold_answer="Unlike the partial dimming of the Y113 Lunar-Tide Eclipse, the eleven-minute Solar-Annular Ash Eclipse on 15 Siltfall Y114 SA extinguishes ambient Fire-Craft completely across Crucible-Bay for four critical minutes (beat-202, beat-246, beat-247). Unable to conjure spark or feel thermal seams directly -- leaving Orion's six furnace-fitters helpless -- Daria relies on pure optics: raising her father's cracked obsidian lens against the blazing solar-ring twilight so its three-degree fracture plane refracts the invisible superheated steam seam beneath Pier Nine, guiding Taro's Air-Craft wind-funnels, Mina's stone wedges, and Renji's cold mist-curtains to save Old Brine Gate (beat-247, beat-248).",
        key_facts=[
            "On 15 Siltfall Y114 SA, the 11-minute Solar-Annular Ash Eclipse kills all ambient Fire-Craft completely for four minutes (beat-246, beat-247).",
            "Daria bypasses Fire-Craft loss optically via her obsidian lens's 3-degree fracture plane, directing Air, Earth, and Water defenses along Pier Nine (beat-247, beat-248).",
        ],
        partial_criteria="Notes Fire-Craft died for 4 minutes during the 15 Siltfall eclipse without citing the 11-minute total window or Daria's 3-degree optical refraction workaround.",
        spans=[
            ("beat-246", "eleven-minute So"),
            ("beat-247", "ambient Fire-Craft dies completely across Crucible-Bay for four critical minutes"),
            ("beat-247", "jagged three-degree fracture plane inside Daria's father's ancient lens"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=8, split="core_96", category="Q8",
        subcategory="great_convergence_syzygy_twenty_four_minute_law",
        temporal_band="late",
        question="What timing window and four-part operational law govern the Y115 SA Great Convergence at Zenith Bell on 15 Galewake Y115 SA (beat-290, beat-291, beat-293, beat-294)?",
        gold_answer="Opening at Zenith Bell on 15 Galewake Y115 SA under Triple-Moon Syzygy, the Great Convergence provides a strict twenty-four-minute acoustic alignment window timed on Zenith Bell's brass sandglass (beat-291, beat-293, beat-294). Under Accord law, forcing a single stolen Keystone solo into the Astrolabe collar triggers catastrophic harmonic cascade threatening to split Nimbus-Crown's plinth inward (beat-291, beat-293). Resolving the cascade requires: (1) disarming Kuro's solo surge (beat-292), (2) forcing and easing the Third Detent into Notch Three alignment (beat-293, beat-294), and (3) four accredited native craft-teams seating all four Keystones simultaneously on their cardinal plinths (North Cloud Vane, West Basalt Shard, East River Chalice, South Hearth Ingot) while the Fifth Bell rings out inside the final six minutes (beat-294).",
        key_facts=[
            "Triple-Moon Syzygy on 15 Galewake Y115 SA opens a strict 24-minute window timed on Zenith Bell's brass sandglass (beat-291, beat-293).",
            "Solo Ingot insertion triggers lethal cascade overload; safety requires locking Notch Three and four native teams simultaneously seating their four cardinal Keystones with the Fifth Bell (beat-293, beat-294).",
        ],
        partial_criteria="Mentions the 24-minute Zenith Bell Convergence without giving the Triple-Moon Syzygy, Notch Three lock, and exact cardinal Keystone pairings.",
        spans=[
            ("beat-291", "Triple-Moon Syzygy opening the twenty-four-minute Great Convergence window"),
            ("beat-294", "Six minutes remaining on Zenith Bell's brass sandglass"),
            ("beat-294", "four accredited native craft-teams step simultaneously toward the four cardinal stone plinths"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=9, split="core_96", category="Q8",
        subcategory="feldspar_wax_vs_charcoal_and_tallow_acoustic_test",
        temporal_band="full_arc",
        question="State the acoustic wax-verification rule Mina Stonehand and Taro apply to detect forged diplomatic seals in Reedhaven (beat-047), Tea-Atoll (beat-093), and Silt-Pass (beat-198).",
        gold_answer="Authentic Basalt-Terrace state seals are pressed from mineral-tempered feldspar quarry wax, which yields a crisp, bright resonant ring when tapped lightly with a bronze tuning-chisel and bears unbroken official die impressions (beat-030, beat-047, beat-093, beat-198). By contrast, forged dispatches use adulterated dark wax, charcoal-wax (as in Factor Corin's Saffron-Finch charter, beat-093), or greasy tallow-wax (as in Silt-Pass courier Harek's crimson war-ultimatum, beat-198, beat-199), which emit a flat, dull dead thud under Mina's chisel tap directly beside Magistrate Fiona's genuine seal (beat-047, beat-093, beat-198).",
        key_facts=[
            "Authentic Basalt feldspar wax rings crisply when tapped with Mina's bronze tuning-chisel (beat-030, beat-093, beat-198).",
            "Forged seals made of adulterated charcoal-wax (beat-093) or tallow-wax (beat-198, beat-199) produce a dead thud when tested beside genuine Basalt writs.",
        ],
        partial_criteria="Notes Mina tested fake wax with her chisel without specifying authentic feldspar ring vs forged charcoal-wax and tallow-wax thuds.",
        spans=[
            ("beat-093", "let Mina tap their seal with her bronze nail right across"),
            ("beat-198", "taps the forged ultimatum's crimson seal beside Fiona's authentic Basalt seal"),
            ("beat-199", "Harek's tallow-wax forgery"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=10, split="core_96", category="Q8",
        subcategory="envoy_sanctuary_override_and_tribunal_immunity_waiver",
        temporal_band="mid",
        question="Contrast how diplomatic immunity operates in two legal confrontations: Taro invoking Nimbus-Crown Envoy sanctuary for Daria in Durn-Crag (beat-179) versus Renji waiving immunity at Silt-Pass (beat-193).",
        gold_answer="On 20 Amberwind Y113 SA, when hardline Basalt senators Gorm and Varrick demand Daria Kilnspark's immediate arrest as a Hearth-Foundry spy, Taro overrides their summary motion by invoking his accredited Nimbus-Crown Envoy sanctuary (granted in beat-170), legally shielding his entire envoy retinue from arrest while challenging the Senate to verify Shaft Nine's pillars (beat-179). Conversely, on 19 Snowspire Y113 SA at Silt-Pass's Four-Border Tribunal, Renji Tideweaver explicitly waives both Accord diplomatic immunity and every age-statute loophole on record so his sworn confession regarding Y110 Gate Four carries full legal and moral weight before all four republics (beat-193).",
        key_facts=[
            "In beat-179, Taro invokes Nimbus-Crown Envoy sanctuary to block Gorm and Varrick from arresting Daria inside Durn-Crag's Senate.",
            "In beat-193, Renji waives both Accord immunity and age-statute loopholes at Silt-Pass so his Y110 confession stands unconditionally.",
        ],
        partial_criteria="Mentions either Taro protecting Daria or Renji waiving immunity without contrasting the sanctuary shield with the Tribunal waiver.",
        spans=[
            ("beat-179", "invoking Nimbus-Crown Envoy sanctuary"),
            ("beat-193", "waives all legal immunity and confesses cleanly under four-republic oath"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=11, split="core_96", category="Q8",
        subcategory="four_earth_fifth_bell_casting_and_three_degree_lip_tuning",
        temporal_band="late",
        question="State the exact four-earth casting recipe (beat-257) and thermal-chisel tuning procedure (beat-263, beat-264) used to craft the 180-pound Fifth Bell on Neutral Tea-Atoll.",
        gold_answer="To embody all four Sovereign Republics in one resonant vessel on 05 Cinderleaf Y114 SA, the five companions combine four regional materials into Master Bren's mold: pure Cloud-Spire quartz ground into the crown mortar, Basalt-Terrace clay/stone for the cope, washed River-Canton silt-clay for the inner core, and Hearth-Foundry bronze smelted via twin oiled-silk wind-bellows (beat-257, beat-258, beat-260). After unearthing the 180-pound bell on 11 Frostveil (beat-262) and finding a microscopic lip-burr sharpening the high overtone on 12 Frostveil (beat-263), Daria builds a calm mist-baffled thermal shield on 13 Frostveil to heat-soften the exact southeast lip-grain so Mina can shave it cleanly at an exact three-degree tangent with her honed bronze chisel (beat-264).",
        key_facts=[
            "The Fifth Bell blends Cloud-Spire quartz crown mortar, Basalt cope, River-Canton silt-clay, and Hearth-Foundry bronze (beat-257, beat-262).",
            "To remove a microscopic lip-burr detected by Mina (beat-263), Daria heat-softens the southeast grain inside a mist-baffle while Mina shaves it at a 3-degree tangent (beat-264).",
        ],
        partial_criteria="Notes the Fifth Bell used materials from all four republics and was tuned by Daria and Mina without naming the specific materials or the 3-degree tangent shave.",
        spans=[
            ("beat-257", "grind pure Cloud-Spire quartz into the crown mortar"),
            ("beat-263", "microscopic lip-burr sharpening the high"),
            ("beat-264", "exact three-degree tange"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=12, split="core_96", category="Q8",
        subcategory="recognition_phrases_and_falcon_band_security_protocol",
        temporal_band="full_arc",
        question="What authentication protocols govern courier recognition and falcon band security across Nimbus-Crown, High-Pinion, and Silt-Pass (beat-010, beat-011, beat-027, beat-053, beat-165, beat-275)?",
        gold_answer="Abbot Soren arms Taro with two independent authentication layers in case physical wax seals break in transit: Abbot Soren's Year Eighty-Two verbal sign-phrase for Archivist Kenzo Plume at High-Pinion (beat-005, beat-010), and a memorized verbal counter-sign paired with Kenzo's slate-blue compass-and-harp wax packet for Magistrate Fiona Slate at Silt-Pass (beat-011, beat-027). Meanwhile, legitimate monastery peregrines carry a single dull brass monastery band (beat-006, beat-275, beat-296); spotting a second narrow copper ring exposes Warden Yuna's covert intercept birds (beat-006, beat-053, beat-062), prompting Soren's double-ledger secure relay (beat-165) and Taro's clean single-banded winter dispatch in Snowspire (beat-275).",
        key_facts=[
            "Soren supplies verbal authentication backups -- the Year Eighty-Two sign-phrase for Kenzo (beat-010) and counter-sign for Fiona (beat-011, beat-027) -- in case wax seals fail.",
            "Authentic monastery peregrines wear one brass band, whereas a second copper ring flags Yuna's intercept channel (beat-006, beat-053), countered by double-ledger routing (beat-165) and single-banded winter ciphers (beat-275).",
        ],
        partial_criteria="Mentions either the verbal passwords or the double-banded falcon warning without connecting both authentication protocols.",
        spans=[
            ("beat-010", "Abbot Soren's Year Eighty-Two sign-phrase"),
            ("beat-011", "memorize the verbal counter-sign for Magistrate Fiona Slate in case the wax break"),
            ("beat-053", "double-banded intercept b"),
        ],
    ))

    # --- core_192 (12 items) ---
    items.append(make_item(
        um, sha, qa_num=13, split="core_192", category="Q8",
        subcategory="cast_birthday_calendar_registry_across_four_years",
        temporal_band="full_arc",
        question="List the exact Sky-Accord calendar birthdays documented in Clean-Gold for at least ten named cast members across Y112-Y115 SA, including how age-progression checks across year boundaries (beat-033, beat-036, beat-053, beat-066, beat-092, beat-111, beat-129, beat-133, beat-141, beat-192, beat-221, beat-236, beat-260, beat-281, beat-289).",
        gold_answer="Clean-Gold establishes consistent annual birthdays across Y112-Y115 SA: Tide-Chancellor Meilin Reed on 12 Galewake (54 in Y115, beat-289); Magistrate Fiona Slate on 02 Kitebloom (43 in Y113, 44 in Y114, beat-129, beat-205); Warden Yuna Galehelm on 14 Kitebloom (41 in Y113, 42 in Y114, beat-133, beat-207); Healer Sana Mistbrook on 21 Raincrest (60 in Y112, 62 in Y114, beat-036, beat-212); Mina Stonehand on 22 Raincrest (18 in Y112, 20 in Y114, beat-033, beat-212); Brother Jiro on 05 Suncrest (18 in Y112, 20 in Y114, beat-053, beat-217); Guild-Director Orion on 09 Suncrest (58 in Y113, beat-141); Forewoman Tessa Marl on 06 Hearthhigh (37 in Y114, beat-221); Renji Tideweaver on 08 Doldrum (19 in Y112, 21 in Y114, beat-066, beat-221); Master Bren Emberpalm on 30 Doldrum (65 in Y114, beat-236); Taro Windward on 19 Amberwind (17 in Y112, 19 in Y114, beat-092, beat-252); Captain Haru on 25 Cinderleaf (40 in Y114, beat-260); Daria Kilnspark on 11 Frostveil (17 in Y112, 19 in Y114, beat-111, beat-261); Scout Tomas Ridgewing on 18 Bellwatch (35 in Y114, beat-281); and Senator Borin Cragfoot on 19 Snowspire (55 in Y113, beat-192).",
        key_facts=[
            "Spring-summer birthdays include Meilin (12 Galewake), Fiona (02 Kitebloom), Yuna (14 Kitebloom), Sana (21 Raincrest), Mina (22 Raincrest), Jiro (05 Suncrest), Orion (09 Suncrest), and Tessa (06 Hearthhigh).",
            "Autumn-winter birthdays include Renji (08 Doldrum), Bren (30 Doldrum), Taro (19 Amberwind), Haru (25 Cinderleaf), Daria (11 Frostveil), Tomas (18 Bellwatch), and Borin (19 Snowspire).",
        ],
        partial_criteria="Lists at least five cast members' exact SA birthday dates without covering ten or more across all seasons.",
        spans=[
            ("beat-129", "Magistrate Fiona Slate's forty-third birthday"),
            ("beat-133", "Warden Yuna Galehelm's forty-first birthday"),
            ("beat-141", "Brother Jiro's nineteenth birthday on Fifth Suncrest and Guild-Director Orion's fifty-eighth on Ninth Suncrest"),
            ("beat-192", "Nineteenth Snowspire -- Senator Borin's fifty-fifth birthday"),
            ("beat-221", "thirty-seven calmly two days ago on Sixth Hearthhigh"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=14, split="core_192", category="Q8",
        subcategory="non_lethal_elemental_tangential_deflection_doctrine",
        temporal_band="early",
        question="What core physical and tactical rule governs Taro's non-lethal elemental combat and rescue style, as demonstrated at Lock-Gate Two (beat-029), High-Pinion's bridge (beat-009, beat-013), and Lantern Piers (beat-034)?",
        gold_answer="Across every combat or hazard encounter, Taro refuses lethal strikes or brute force collisions against mass: on High-Pinion's apron and South Basalt Abutment he uses misdirection, non-lethal sleeve-drafts, and stepping into the calm center of Yuna's snare rather than knocking guards off parapets (beat-009, beat-013); at Lock-Gate Two on 07 Kitebloom Y112 SA, rather than smashing the falling oak lock-boom head-on, he catches its downward swing tangentially along a rising spiral of canyon wind so Renji and Mina can rescue Barley-Wren bloodlessly (beat-029); and at Lantern Piers he pairs non-lethal air-drafts with Renji's wrist-locking water-ribbons (beat-034).",
        key_facts=[
            "Taro refuses lethal escalation against guards on High-Pinion (beat-009, beat-013) and dock-ruffians in Reedhaven (beat-034).",
            "At Lock-Gate Two (beat-029), he obeys tangential momentum -- curving rising canyon wind under the swinging oak boom rather than meeting heavy mass head-on.",
        ],
        partial_criteria="Notes Taro fights non-lethally without citing his beat-029 tangential wind-spiral deflection against the swinging oak boom.",
        spans=[
            ("beat-009", "refuse to hurt any apron guard"),
            ("beat-029", "catches its downward swing tangentially along a rising spiral of canyon wind"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=15, split="core_192", category="Q8",
        subcategory="master_bren_heat_spine_folding_fire_technique",
        temporal_band="early",
        question="How does Master Bren Emberpalm's bare-handed Fire-Craft technique on Tea-Atoll (beat-087) differ mechanistically from conventional Furnace-Guild oxygen starvation or outward draft-pushing?",
        gold_answer="When extinguishing a roaring camellia-oil grease-flare bare-handed on 09 Siltfall Y112 SA, Master Bren neither wears thick forge-leather gauntlets nor pushes the flame outward with wind nor starves it of oxygen; instead, as stunned Daria observes, he folds the live flame's own heat-spine cleanly inward back down into cool ember without wasted breath (beat-087). Daria later applies that exact inward heat-drawing discipline to disarm Kuro's thermal whips without burning either combatant at Zenith Bell (beat-292).",
        key_facts=[
            "Master Bren extinguishes live grease-flares bare-handed by folding the flame's own heat-spine straight back inward rather than starving oxygen or pushing draft (beat-087).",
            "Daria later adapts that inward heat-drawing principle to neutralize Kuro's thermal whips non-lethally in beat-292.",
        ],
        partial_criteria="Notes Bren controls fire bare-handed without stating the inward heat-spine folding contrast vs oxygen starvation or Daria's beat-292 application.",
        spans=[
            ("beat-087", "folded the live flame's own heat-spine straight back down"),
            ("beat-292", "Master Bren taught me how to quiet it without burning anyone's hands"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=16, split="core_192", category="Q8",
        subcategory="blind_flight_and_maritime_sensory_substitution_rules",
        temporal_band="late",
        question="What specific non-visual telemetry rules enable blind Mina Stonehand to navigate aboard Starling (beat-054, beat-151) and through airborne Ash-Gorge flight (beat-237)?",
        gold_answer="Because Mina relies on tactile resonance rather than sight, she uses structured sensory substitution whenever separated from solid bedrock: aboard wooden hulls like Starling, she maps every seasoned oak foot-cleat barefoot beforehand (beat-054) and reads subtle river currents and wake pressures vibrating up through the cedar deck cleats (beat-151). During prolonged tandem flight above Ash-Gorge's chasm on 02 Siltfall Y114 SA -- where zero ground contact exists -- Taro coaches Mina to read altitude shifts and lateral wind-shear through barometric cheek-pressure and subtle tonal changes in wing-spar hum (beat-237).",
        key_facts=[
            "Aboard Starling, Mina maps oak foot-cleats barefoot (beat-054) and interprets river currents through deck-cleat vibrations (beat-151).",
            "During prolonged airborne crossings over Ash-Gorge, Taro guides her via barometric cheek-pressure and wing-spar hum cues (beat-237).",
        ],
        partial_criteria="Notes Mina uses sound and touch on boats and gliders without specifying deck-cleat current reading (beat-151) and cheek-pressure/wing-spar hum (beat-237).",
        spans=[
            ("beat-151", "Mina reads hull currents through the deck cleats"),
            ("beat-237", "talk her steadily through barometric cheek-pressure and wing-spar hum cues"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=17, split="core_192", category="Q8",
        subcategory="two_wing_nimbus_crown_containment_and_extraction_protocol",
        temporal_band="late",
        question="Explain the tactical rules of Taro's two-wing strategy finalized on 16 Bellwatch Y114 SA (beat-279) and executed at Nimbus-Crown on 15 Galewake Y115 SA (beat-291).",
        gold_answer="Rejecting Wing-Captain Garrick's blind midnight raid proposal, Taro establishes a strict two-wing containment protocol at Vespers Bell on 16 Bellwatch Y114 SA: Wing One (Taro's fast five-envoy squad) penetrates Nimbus-Crown's upper belfry ahead to confront Kuro and guard the Astrolabe collar, while Warden Yuna's thirty-glider armada carries the Fifth Bell and four senior delegations up the sheltered western thermal (beat-279). At Zenith Bell on 15 Galewake Y115 SA, Squadron Two seals the lower iron courtyard grate from the air without loosing a single arrow, trapping Kuro's twelve furnace guards cleanly while the senior envoys converge onto the four cardinal plinths (beat-291, beat-294).",
        key_facts=[
            "Taro divides the expedition into a 5-envoy vanguard wing targeting the upper belfry and Yuna's 30-glider western thermal wing guarding the Fifth Bell and senior envoys (beat-279).",
            "At Zenith Bell, Squadron Two locks the courtyard grate from aloft with zero arrows loosed, neutralizing all 12 guards bloodlessly (beat-291).",
        ],
        partial_criteria="Notes Taro split the gliders into two wings without specifying the 5-envoy vs 30-glider division and Squadron Two's zero-arrow courtyard lock.",
        spans=[
            ("beat-279", "two-wing strategy"),
            ("beat-291", "pinning Kuro's bewildered twelve furnace guards safely behind stone walls without a single arrow"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=18, split="core_192", category="Q8",
        subcategory="four_republic_sovereign_ratification_rules_and_tallies",
        temporal_band="mid",
        question="State the exact sovereign ratification conditions and formal vote tallies required across all four republics before the Keystones could unite at Nimbus-Crown (beat-148, beat-210, beat-229, beat-250).",
        gold_answer="Each of the Four Republics enforces its own constitutional ratification rule: (1) River-Canton's Tide-Assembly pledges its celadon Chalice conditionally on clearing Basalt lock-holds and reviving Clause Seven with its Monsoon-Relief grain compact (beat-148, beat-194); (2) Basalt-Terrace's twelve-seat Quarry-Senate ratifies by a formal 10-to-2 roll-call vote on 26 Kitebloom Y114 SA and delegates Keystone custody under statutory witnesses (beat-210, beat-214, beat-229); (3) Cloud-Spire's nine-seat Council of Thermals reverses its six-year closure unanimously (9-0) on 17 Doldrum Y114 SA (beat-229); and (4) Hearth-Foundry's seven-member Guild-Directorate casts a 6-to-0 vote of all six faithful seats on 18 Siltfall Y114 SA after Kuro's flight (beat-250).",
        key_facts=[
            "River-Canton conditions its Chalice on lock clearance and Clause Seven (beat-148, beat-194); Basalt's 12-seat Quarry-Senate votes 10-to-2 (beat-210, beat-229).",
            "Cloud-Spire's 9-seat Council of Thermals votes unanimously (beat-229), and Hearth-Foundry's 6 faithful Directorate chairs vote 6-to-0 (beat-250).",
        ],
        partial_criteria="Lists the four republics joining the Accord without giving the specific vote tallies (10-2, 9-seat unanimous, 6-0) and River-Canton's condition.",
        spans=[
            ("beat-148", "one solemn condition under Accord Law"),
            ("beat-229", "Basalt-Terrace voted ten-to-two"),
            ("beat-250", "cast six Ayes to zero"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=19, split="core_192", category="Q8",
        subcategory="tomas_six_inch_heart_cedar_scarf_joinery_rule",
        temporal_band="early",
        question="What structural glider-repair rule does Scout Tomas Ridgewing teach Taro at Lark-Ledge (beat-017, beat-019), and where is that exact method later reapplied (beat-114)?",
        gold_answer="Rather than flying south immediately on a crooked splinted spar, Scout Tomas teaches Taro that safe load-bearing wing repair requires a six-inch heart-cedar scarf-joint cured undisturbed inside iron glue clamps for a full day before loading flight thermals (beat-017, beat-019). After rescuing Cloud-Spire scout Nori from freezing surf on Tea-Atoll in Frostveil Y112 SA, Taro applies Scout Tomas's exact scarf-joinery method on 13 Frostveil to splice Nori's snapped port bamboo wing-spar cleanly enough for Nori's Tern-Spire flight north (beat-114, beat-115).",
        key_facts=[
            "Tomas's structural repair rule requires curing a six-inch heart-cedar scarf-joint in iron glue clamps before flying (beat-017, beat-019).",
            "Taro reuses Tomas's scarf-joinery method on Tea-Atoll on 13 Frostveil Y112 SA to repair Pilot Nori's snapped port wing-spar (beat-114).",
        ],
        partial_criteria="Notes Tomas fixed Taro's wing and Taro fixed Nori's wing without naming the six-inch heart-cedar scarf-joint and glue-clamp curing rule.",
        spans=[
            ("beat-017", "Finish the scarf-joint properly and cure the glue right"),
            ("beat-019", "six-inch heart-cedar scarf"),
            ("beat-114", "splice Nori's snapped bamboo wing-spar using Scout Tomas Ridgewing's scarf-joinery method"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=20, split="core_192", category="Q8",
        subcategory="optical_lantern_code_and_freezing_fog_blockade_evasion",
        temporal_band="late",
        question="What tactical rules govern how Starling evades Crucible-Bay's three blockade cutters off Gull-Spit Shoal and enters frozen Reedhaven on 25 Frostveil - 08 Snowspire Y114 SA (beat-267, beat-268, beat-269, beat-270)?",
        gold_answer="Ambushed by three rogue foundry cutters off Gull-Spit Shoal on 25 Frostveil Y114 SA while carrying the Fifth Bell (beat-267), Starling's crew executes a three-stage non-lethal evasion: (1) slipping into shallow Oyster-Back Channel as Renji raises a freezing coastal fog-bank and Taro drives localized jib gusts while Nadira deploys decoy lanterns (beat-268); (2) creeping past Pelican Shoal's outer sandbar under shuttered storm-lanterns on 07 Snowspire (beat-269); and (3) flashing Abbot Soren's prearranged optical lantern-code to Reedhaven's Watchtower at dawn on 08 Snowspire so Chancellor Meilin's iron-shod ice-breakers carve open the frozen channel (beat-270).",
        key_facts=[
            "Off Gull-Spit Shoal on 25 Frostveil, Renji's freezing fog, Taro's jib gusts, and Nadira's decoy lanterns hide Starling inside Oyster-Back Channel (beat-267, beat-268).",
            "Using shuttered storm-lanterns past Pelican Shoal (beat-269) and Abbot Soren's optical lantern-code at Watchtower (beat-270), they summon Meilin's ice-breakers.",
        ],
        partial_criteria="Notes Starling dodged enemy cutters in fog and reached Reedhaven without citing Nadira's decoy lanterns, Pelican Shoal, and Abbot Soren's optical lantern-code.",
        spans=[
            ("beat-268", "raises a freezing coastal fog-bank"),
            ("beat-269", "Pelican Shoal's outer sandbar under midnight fog"),
            ("beat-270", "Abbot Soren's optical lantern-code"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=21, split="core_192", category="Q8",
        subcategory="durn_crag_open_assay_hall_three_part_metallurgical_rule",
        temporal_band="mid",
        question="What three empirical forensic tests does Master Assayer Orlo apply in Durn-Crag's Open Assay Hall on 19 Amberwind Y113 SA to establish legal proof against Kuro's alloy (beat-178)?",
        gold_answer="Inside Durn-Crag's Open Assay Hall before forty working quarry-masters, Master Assayer Orlo verifies Daria's smuggled Slagbane ledger against Scout Tomas's charred Y104 Silt-Pass bolt using three open guild tests: (1) acid needles to gauge alloy purity, (2) cupel fire to verify exact copper-tin proportions, and (3) twin matching tuning-forks/magnifiers to demonstrate identical acoustic D-flat resonance -- proving beyond guild dispute that the Y104 bolt shares the exact forbidden seventy-eight-twenty-two composition (beat-178).",
        key_facts=[
            "Master Orlo tests Tomas's Y104 bolt against Daria's ledger using acid needles, cupel fire, and twin acoustic checks before 40 quarry-masters (beat-178).",
            "All three tests confirm identical forbidden 78-22 high-tin bronze provenance (beat-178).",
        ],
        partial_criteria="Mentions Orlo tested the Y104 bolt in Durn-Crag without naming the acid needles, cupel fire, and twin comparison.",
        spans=[
            ("beat-177", "forty working quarry-masters"),
            ("beat-178", "under Master Orlo's acid needles, cupel fire"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=22, split="core_192", category="Q8",
        subcategory="pier_nine_harbor_evacuation_and_four_craft_seawall_defense",
        temporal_band="late",
        question="Explain the civil-defense sequence and four-element mechanical coupling used to save Crucible-Bay's Old Brine Gate seawall during the 15 Siltfall Y114 SA Ash Eclipse (beat-246, beat-247, beat-248).",
        gold_answer="Ahead of Zenith Bell on 15 Siltfall Y114 SA, Taro's coalition and Harbor Marshal Vane evacuate Crucible-Bay's entire Lower Quay completely onto Upper Quarry Ridge and pre-rig paving relief levers along Pier Nine (beat-246, beat-248). When the four-minute Fire-Craft blackout hides the erupting steam fracture, Daria locates it optically with her cracked obsidian lens (beat-247). Rather than flee, Taro channels high-velocity Air-Craft wind-funnels to bleed upward pressure while Mina drives stone-vent wedges into the seawall, Renji sprays cold mist-curtains to condense superheated steam, and Daria directs optical targeting -- preserving Lower Harbor dry with zero civilian casualties (beat-248).",
        key_facts=[
            "Marshal Vane evacuates Lower Quay to Upper Quarry Ridge and pre-rigs Pier Nine paving levers before Zenith Bell (beat-246, beat-248).",
            "During the 4-minute Fire blackout, Daria's lens guides Taro's Air wind-funnels, Mina's stone-vent wedges, and Renji's cold mist-curtains to stabilize Old Brine Gate (beat-247, beat-248).",
        ],
        partial_criteria="Mentions saving Pier Nine during the Ash Eclipse without citing Lower Quay's evacuation, pre-rigged paving levers, and each partner's elemental role.",
        spans=[
            ("beat-246", "pre-rigged paving levers at Zenith Bell on Fifteenth Siltfall after completing Lower Quay's evacuation"),
            ("beat-248", "channel high-velocity Air-Craft wind-funnels alongside Mina's stone-vent wedges, Renji's cold mist-curtains"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=23, split="core_192", category="Q8",
        subcategory="durn_crag_to_reedhaven_geography_and_courier_disproof_rule",
        temporal_band="early",
        question="What exact geographic distances and travel-time rules allow Taro Windward to disprove the forged Basalt ultimatum in Tide-Assembly Hall on 28 Raincrest Y112 SA (beat-026, beat-030, beat-047)?",
        gold_answer="Travelling the route firsthand in Galewake-Kitebloom Y112 SA, Taro knows that descending from Durn-Crag Citadel to Silt-Pass Gorge covers seventy-five leagues of stepped volcanic mule-roads requiring six and a half days at eleven leagues per day (beat-026), followed by an eighty-five-league canal voyage from Silt-Pass down to Reedhaven -- over six additional days aboard Willow-Poler (beat-030, beat-031). Therefore, when the mud-splashed courier's forged ultimatum claims a rider carried Senator Borin's sealed decree all the way from Durn-Crag to Reedhaven in four days, Taro exposes the impossible four-day timeline instantly alongside his feldspar wax test (beat-047).",
        key_facts=[
            "Durn-Crag to Silt-Pass spans 75 leagues of stepped mule-roads (6.5 days, beat-026), plus 85 leagues down-canal to Reedhaven (over 6 days, beat-030, beat-031).",
            "Taro uses those exact road-facts in beat-047 to prove the forged ultimatum's four-day transit claim physically impossible.",
        ],
        partial_criteria="Notes Taro proved the rider could not arrive in four days without citing the 75-league/6.5-day mule descent and 85-league canal leg.",
        spans=[
            ("beat-026", "seventy-five leagues of stepped basalt mule-roads from Durn-Crag"),
            ("beat-030", "eighty-five-league"),
            ("beat-047", "check two plain road-facts every canal-factor in this room knows by heart"),
        ],
    ))
    items.append(make_item(
        um, sha, qa_num=24, split="core_192", category="Q8",
        subcategory="pre_industrial_artisan_tech_and_conclave_restitution_rule",
        temporal_band="full_arc",
        question="Summarize the pre-industrial instrumentation ceiling maintained across all six books and the restorative legal principle applied by the Four-Republic Conclave on 18 Galewake Y115 SA (beat-001, beat-145, beat-282, beat-297).",
        gold_answer="Throughout Y112-Y115 SA, every craft and measurement relies strictly on pre-industrial elemental-artisan technology -- brass pocket anemometers, cedar wind-gliders, wax-etched seismographs, sandglasses (18-minute and 24-minute brass hourglasses), mechanical 45-27-15 bevel-gears, optical obsidian lenses, water-ribbons, and falcon relays, with zero electrical transmitters, steam-railguns, or mechanical timepieces (beat-001, beat-145, beat-282, beat-293). Matching that non-lethal discipline in jurisprudence, the Four-Republic Conclave on 18 Galewake Y115 SA rejects blood-feud executions (even as Warden Yuna cites Hina's loss), sentencing Master Kuro without wrist-irons to surrender all Ash-Sovereign Circle coffers for civic restitution and return under dignified joint custody (beat-297).",
        key_facts=[
            "All measurement and defense strictly uses pre-industrial tools -- anemometers, sandglasses, bevel-gears, obsidian lenses, wax seismographs, and falcons (beat-001, beat-145, beat-282).",
            "At the Conclave on 18 Galewake Y115 SA, the four delegations reject blood vengeance and require full Ash-Sovereign Circle financial restitution and joint custody (beat-297).",
        ],
        partial_criteria="Describes either the pre-industrial toolset or the Conclave's non-lethal restitution judgment without uniting both governance rules.",
        spans=[
            ("beat-001", "brass pocket anemometer"),
            ("beat-145", "eighteen-minute sand-glass"),
            ("beat-297", "If Cloud-Spire judged by blood alone, you would never walk down off this spire alive"),
        ],
    ))
    return items


def main() -> None:
    story = load_story(STORY_ID)
    um = story.unit_map()
    sha = story.sha256

    items: list[dict[str, Any]] = []
    items.extend(build_q1(um, sha))
    items.extend(build_q2(um, sha))
    items.extend(build_q3(um, sha))
    items.extend(build_q4(um, sha))
    items.extend(build_q5(um, sha))
    items.extend(build_q6(um, sha))
    items.extend(build_q7(um, sha))
    items.extend(build_q8(um, sha))

    # Hygiene and integrity assertions
    seen_questions: set[str] = set()
    seen_subcats: set[str] = set()
    for it in items:
        q = it["question"].strip()
        sc = it["subcategory"].strip()
        assert q not in seen_questions, f"Duplicate question stem: {q}"
        assert sc not in seen_subcats, f"Duplicate subcategory: {sc}"
        seen_questions.add(q)
        seen_subcats.add(sc)

        blob = json.dumps(it, ensure_ascii=False)
        non_ascii = [ch for ch in blob if ord(ch) >= 128]
        assert not non_ascii, f"{it['qa_id']}: non-ASCII chars found: {non_ascii[:5]}"
        greg_hits = GREGORIAN_RX.findall(blob)
        assert not greg_hits, f"{it['qa_id']}: Gregorian hit(s) found: {greg_hits}"
        values_blob = "\n".join([
            it["subcategory"],
            it["question"],
            it["gold_answer"],
            *it["key_facts_for_2_points"],
            it["partial_criteria_for_1_point"],
            *(sp["quote"] for sp in it["evidence_spans"]),
        ])
        leak_hits = extended_leakage_scan(values_blob)
        assert not leak_hits, f"{it['qa_id']}: leakage hit(s): {leak_hits}"

    report = validate_qa_catalog(
        items,
        story=story,
        strict_core_quotas=True,
        quota_multiplier=2,
    )
    assert report["ok"] and not report["errors"] and not report["warnings"], f"Validation failed: {report}"

    # Verify core_96 subset alone also satisfies 1x quotas
    core96_items = [it for it in items if it["split"] == "core_96"]
    report_96 = validate_qa_catalog(
        core96_items,
        story=story,
        strict_core_quotas=True,
        quota_multiplier=1,
    )
    assert report_96["ok"] and not report_96["errors"] and not report_96["warnings"], f"core_96 failed: {report_96}"

    bench_dir = Path(__file__).resolve().parent
    track_a_dir = bench_dir / "track_a_qa"
    track_a_dir.mkdir(parents=True, exist_ok=True)

    jsonl_text = "\n".join(json.dumps(it, ensure_ascii=True) for it in items) + "\n"
    report_text = json.dumps(report, indent=2) + "\n"

    (bench_dir / "clean_gold_qa.jsonl").write_text(jsonl_text, encoding="utf-8")
    (bench_dir / "qa_validation_report.json").write_text(report_text, encoding="utf-8")
    (track_a_dir / "clean_gold_qa.jsonl").write_text(jsonl_text, encoding="utf-8")
    (track_a_dir / "qa_validation_report.json").write_text(report_text, encoding="utf-8")

    # Beat and season coverage summary
    cited_beats = sorted({sp["unit_id"] for it in items for sp in it["evidence_spans"]})
    seasons: dict[int, int] = {s: 0 for s in range(1, 7)}
    for it in items:
        for sp in it["evidence_spans"]:
            s_num = int(um[sp["unit_id"]].metadata["season"])
            seasons[s_num] += 1

    print(json.dumps({
        "validation_report": report,
        "unique_beats_cited": len(cited_beats),
        "season_span_counts": seasons,
        "core_96_1x_ok": report_96["ok"],
    }, indent=2))


if __name__ == "__main__":
    main()
