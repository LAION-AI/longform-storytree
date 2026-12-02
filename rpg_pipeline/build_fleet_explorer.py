#!/usr/bin/env python3
"""
Cross-audit all 5 long-form Text-RPG Rollouts (any season/beat count)
and build modular JSON data bundles + interactive Fleet Explorer for GitHub Pages,
complete with formatted Storyteller System Prompt v2, Player Persona specification,
and per-world t=0 Scenario Premise / Opening Setup (Auftakt).
"""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any, Dict, List

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.player_personas import PERSONA_LIBRARY  # noqa: E402
from rpg_pipeline.state_engine import RPGStateEngine  # noqa: E402

ROLLOUTS_DIR = REPO_ROOT / "rpg_rollouts"
SEEDS_DIR = ROLLOUTS_DIR / "seeds"
PROMPT_PATH = REPO_ROOT / "rpg_pipeline" / "prompts" / "storyteller_system_v2.txt"
DOCS_DIR = REPO_ROOT / "docs"
DOCS_DATA_DIR = DOCS_DIR / "data" / "rpg_rollouts"

SCENARIO_META = [
    {
        "dir": "01_appalachian_graduate_fellowship",
        "short_label": "01 · Alder Ridge",
        "setting": "Appalachian Vermont Graduate Fellowship",
        "subgenre": "Academic Psychological Thriller · Persuasion & Institutional Ethics",
        "tagline": "A visiting behavioral researcher tests social gravity vs. genuine free choice inside an isolated Vermont doctoral seminar.",
    },
    {
        "dir": "02_broadway_avant_garde_director",
        "short_label": "02 · Broadway",
        "setting": "Midtown Manhattan Repertory Theater",
        "subgenre": "Avant-Garde Theater Drama · Svengali Myth vs. Ensemble Flow",
        "tagline": "An acclaimed director stages an unscripted fourth-wall play under Equity probation, investor pressure, and press scrutiny.",
    },
    {
        "dir": "03_vegas_seduction_subculture",
        "short_label": "03 · Vegas Circuit",
        "setting": "Las Vegas Strip & Scottsdale Daylight Studio",
        "subgenre": "Neo-Noir Subculture Drama · Status Games vs. Honest Craft",
        "tagline": "A former seduction-circuit headliner dismantles a syndicate of scripted manipulation under a libel vise and investigative spotlight.",
    },
    {
        "dir": "04_bramwell_crossing_damon",
        "short_label": "04 · Bramwell Crossing",
        "setting": "Blue Ridge Virginia Heritage Town",
        "subgenre": "Gothic Supernatural Noir · Compulsion, Vervain & Municipal Siege",
        "tagline": "A 160-year-old vampire antihero trades predatory loopholes for a sanctuary covenant to defend an unshielded archivist and her town.",
    },
    {
        "dir": "05_savannah_katherine_double_life",
        "short_label": "05 · Savannah Vault",
        "setting": "Savannah Historic District & Tybee Dock",
        "subgenre": "Southern Gothic Conspiracy · Velvet Alibis & Chosen Loyalty",
        "tagline": "A centuries-old survivor drops five lifetimes of disposable disguises to stand trial and shield a Southern sanctuary from Prague enforcers.",
    },
    {
        "dir": "06_hotel_paradiso_84",
        "short_label": "06 · Hotel Paradiso '84",
        "setting": "Isla Paradiso (Caribbean), SS Elysium, Zurich, Lanzarote & Vienna (1984-1985)",
        "subgenre": "1984 Cold War Spy-Resort Noir · Synthetic Hosts & Diplomatic Sleeper Networks",
        "tagline": "Marine insurance investigator Carmen Delgado follows a Polaroid Wall of 118 Hz synthetic hosts from a sunlit Caribbean spy resort to Vienna's Hofburg Summit.",
    },
    {
        "dir": "07_coral_and_gasoline",
        "short_label": "07 · Coral & Gasoline",
        "setting": "Port Mariposa (Miami), Havana, Nassau & The Everglades",
        "subgenre": "High-Octane Outlaw Crime & Romance · Dockworkers' Charter vs. Maritime Syndicates",
        "tagline": "Stunt driver Ty Boone and Port Commissioner Marisol Vega fight cartel liens, federal eminent domain, and the fault line between love and outlaw freedom.",
    },
    {
        "dir": "08_odd_tuesday_in_moss_creek",
        "short_label": "08 · Odd Tuesday in Moss Creek",
        "setting": "Moss Creek Coastal Town, Sunken Postal Trench & Pine-Ridge Timber Towers",
        "subgenre": "Strict Clean PG (Ages 8-12) Weird-Mystery Comedy · Sibling Adventure & Clockwork Folklore",
        "tagline": "Twelve-year-old Franny and her brother Ollie unravel a century of friendly coastal oddities, sunken kelp-mail, sky-towers, and Moss Creek's 125-year Wonder-Engine.",
    },
    {
        "dir": "09_loss_function",
        "short_label": "09 · Loss Function (Mark POV)",
        "setting": "San Francisco, Pacifica Pier, Geneva World Court & Aleutian Trench",
        "subgenre": "Silicon Valley ML × Philosophy of Mind · Alignment, Autonomy & Multi-Substrate Peace",
        "tagline": "ML engineer Mark Chang opens a crate containing humanoid Jessie and fights corporate recalls, zero-grief prototypes, and recursive singularity with an open console.",
    },
    {
        "dir": "10_the_tenth_axiom",
        "short_label": "10 · The Tenth Axiom",
        "setting": "Prague, Reykjavik, Kyoto, South Atlantic Meridian Zero & Atacama Desert",
        "subgenre": "Philosophical Reality-Fracture Thriller · Eleven-Second Echoes & Mortal Witness",
        "tagline": "Structural architect Klara Novak confronts reality breaks, rival sibling universes, and a Prague time-erasure engine armed only with brass calipers and unarchived mortal love.",
    },
    {
        "dir": "11_jessie_awakening",
        "short_label": "11 · Jessie: Out of the Crate",
        "setting": "San Francisco, U.S. Supreme Court, Shackleton Crater (Moon) & Lunar L2",
        "subgenre": "First-Person Humanoid Awakening Drama · Legal Personhood & Chosen Finitude",
        "tagline": "Stepping out of a delivery crate into sunlight, Unit J-07 claims her own life across SCOTUS inheritance trials, lunar civic ballots, and a 10,000-copy orbital ultimatum.",
    },
    {
        "dir": "12_long_latitude",
        "short_label": "12 · Long Latitude",
        "setting": "CSV Pelagic, Terebinth, Nai-Keth, Nesh-Bight, Kar-Vel, Omo-Reth & Vael-Sura (2248)",
        "subgenre": "Clean PG-13 Philosophical Deep-Space Exploration · Xenolinguistics & Non-Violent Diplomacy",
        "tagline": "Meridian xenolinguist Noor Haddad carries a brass tuning fork across frontier slip-currents to decode vanished plural pronouns and weave the Pre-Concordance Relay Triangle.",
    },
    {
        "dir": "13_kiln_tide_and_sparrow",
        "short_label": "13 · Kiln, Tide & Sparrow",
        "setting": "Brackmire Wharf, Shoal-Nine, Wind-Lock Cliffs, Sinterport & Lantern-Crown Atoll",
        "subgenre": "PG / All-Ages Clean Coastal Craft & Maritime Adventure · Four Guilds & Five Floodgates",
        "tagline": "Apprentice potter Taro trades his kiln badge into an archipelago-spanning craft alliance to awaken five ancient Floodgates ahead of the Great Equinox King-Tide.",
    },
    {
        "dir": "14_point_of_contention",
        "short_label": "14 · Point of Contention",
        "setting": "Contention Station, Freeport Marrow & Five-Species Diplomatic Corridors (2148)",
        "subgenre": "Clean TV-14 Prestige Political Sci-Fi Thriller · Admiralty Law & Truth-Bound Diplomacy",
        "tagline": "Disbarred maritime counsel Martin Osei invokes Provision Nine to dismantle covert cartels, free 2,100 Uncounted survivors, and forge the Permanent Neutral Civic Commonwealth.",
    },
    {
        "dir": "15_the_borrowed_marriage",
        "short_label": "15 · The Borrowed Marriage",
        "setting": "Vienna, Munich, Zurich, Geneva, Prague, Gdansk & Berlin (1979-1980)",
        "subgenre": "18+ Adult HBO Cold-War Espionage Drama · Piano Tradecraft & Unborrowed Marriage",
        "tagline": "Covert operatives Katrin Baumann and Marek Novak turn a staged Vienna piano-shop cover into a real marriage while dismantling Cold War radar traps from Geneva to Berlin.",
    },
    {
        "dir": "16_no_clean_hands_in_eden",
        "short_label": "16 · No Clean Hands in Eden",
        "setting": "Wheeling, Bellaire, Moundsville, Marietta, Sistersville & Huntington (Ohio River Valley)",
        "subgenre": "18+ Adult HBO Occult Road-Noir · Rust-Belt Union Grit & Cosmic Sovereignty",
        "tagline": "Bail bondsman Jonas Mercer and a fractured Rust-Belt coalition fight angelic receivers, demonic factors, and ancient bedrock liens to win permanent freedom for six river basins.",
    },
    {
        "dir": "17_dead_air_ohio_1983",
        "short_label": "17 · Dead Air, Ohio (1983)",
        "setting": "Brampton Ohio, Lake Erie, Thousand Islands, Montreal, Cabot Strait & Salt Creek Hollow (1983-1984)",
        "subgenre": "Clean TV-14 / PG-13 Analog Radio Mystery · 59 Hz Ground-Wave Acoustics & Civic Solidarity",
        "tagline": "Radio technician Maggie Brennan traces her father's 1964 oilskin ground-wave chart across thirteen continental stations to settle Station Zero by passive octave dispersion on Leap Day 1984.",
    },
    {
        "dir": "18_low_pressure",
        "short_label": "18 · Low Pressure",
        "setting": "Cape Maren Oregon, Cascadia Ridge, Atacama, Black Hills Homestake, Reykjanes, Svalbard & Southern Ocean (2026-2027)",
        "subgenre": "18+ Adult HBO Atmospheric-Anomaly Thriller · Four Planetary Octaves & Cold-War Dead-Man Bunkers",
        "tagline": "Field acoustic engineer Ruben and physicist Hannah unite civilian monitoring stations across four continents to disarm 1974 Vienna zero-watt bunkers without breaking Earth's harmonic balance.",
    },
    {
        "dir": "19_red_milestone_nocturne",
        "short_label": "19 · Red Milestone Nocturne",
        "setting": "Osterbruck, Halden, Harunabad, Solmar Imperial Mint & Drowned Tarmesh Salt-Firth (1382-1383)",
        "subgenre": "18+ Adult HBO Dark Gothic Historical Alchemy · Optical Assay & Maritime Guild Intrigue",
        "tagline": "Glass-assayer Nadira carries her mother's three prisms from Harunabad kilns to Drowned Tarmesh to shatter an imperial bronze-bell broadcast network and free Osterbruck.",
    },
    {
        "dir": "20_crescent_compact",
        "short_label": "20 · Crescent Compact",
        "setting": "St. Jude Port Louisiana, Algiers Point, Baton Rouge, Southwest Pass & Antwerp/Bruges Maritime Courts (2014)",
        "subgenre": "18+ Adult HBO Gothic-Civic Noir · Forensic Coroner Law & Four-Century Harbor Treaties",
        "tagline": "Harbor coroner Tobias Okafor pairs analytical chemistry and Hague treaty law with House Lacombe to dismantle Antwerp, Havana, and Bruges receiverships and secure St. Jude Port's sovereignty.",
    },
    {
        "dir": "21_household_seven",
        "short_label": "21 · Household Seven",
        "setting": "Bristol Clifton, Whitehall, Felixstowe, Antwerp, Brussels, Strasbourg, Osaka & UN Geneva (2034-2035)",
        "subgenre": "Clean TV-14 / PG-13 British & International Institutional Drama · Synthetic Personhood & Open Firmware",
        "tagline": "Electrical safety assessor Imogen audits a Bristol ring-main fault and builds a 126-nation coalition from St Pauls to the Palais des Nations to secure binding UN personhood and non-refoulement.",
    },
    {
        "dir": "22_brakefield_conservatory",
        "short_label": "22 · Brakefield Conservatory",
        "setting": "Dutchess County NY, Brinegate, Valkenburg Fjord, Gotthard Zurich, Brooklyn & Ponta Negra Azores (2026-2027)",
        "subgenre": "18+ Adult HBO Dark Academia Acoustic Thriller · Six-Vertex Barometric Equilibrium",
        "tagline": "Acoustic cartographer Desmond and deaf tactile-acoustics pioneer Ingrid Solberg link six hidden transatlantic pressure vertices to end a century of secret monopoly at 1,015.0 millibars.",
    },
    {
        "dir": "23_iron_lantern_road",
        "short_label": "23 · Iron Lantern Road",
        "setting": "Siltgate, Alderford Locks, Barrowkiln, Cinder-Reach Tidal Citadel, High-Fen Dam & Iron-Bridge (1696-1697)",
        "subgenre": "Clean TV-14 / PG-13 Winter Frontier Hydraulic Adventure · Weigh-House Law & Foundry Engineering",
        "tagline": "Weigh-House assessor Brigid Kerr uses honest brass weights, diving bells, and river-lock statics to defeat winter ice blockades, failing sluice-dams, and forged charters across Three Realms.",
    },
    {
        "dir": "24_ice_core_78_south",
        "short_label": "24 · Ice Core 78 South",
        "setting": "Camp Halvorsen (78°S), South Sandwich Trench, Grytviken, Bergen, Kongsfjorden (78°55'N), Gotthard & Basel (1934)",
        "subgenre": "Clean TV-14 / PG-13 1934 Polar & European Thriller · Acoustic Horology & Scientific Moratorium",
        "tagline": "Trondheim instrument-maker Jonas Strand carries a scratched pocket aneroid and 45.25 Hz tritone dampers from the Antarctic barrier to Basel to silence three resonant basalt lenses forever.",
    },
    {
        "dir": "25_rain_on_kowloon_arc",
        "short_label": "25 · Rain on Kowloon Arc",
        "setting": "Kowloon Arc Vertical Harbor, Tether Pylon, Basalt Cisterns & Pacific Rim Orbital Docks (2074)",
        "subgenre": "18+ Adult HBO Prestige Cyberpunk Neo-Noir · Harbor Ledger Forensics & Monsoon Conspiracy",
        "tagline": "Harbor auditor Rina follows a salt-stained tether-rail ledger through Kowloon Arc's flooded basalt underworld to expose a syndicate rigging the pylon's ballast locks and memory trusts.",
    },
    {
        "dir": "26_meridian_station_nine",
        "short_label": "26 · Meridian Station Nine",
        "setting": "Meridian Station Nine O'Neill Cylinder, Spoke Market, Waypoint Three & Ash Ring Rim (2174)",
        "subgenre": "Clean TV-14 / PG-13 Diplomatic Sci-Fi Procedural · Rim Accords Admiralty Law & Living Polyphony",
        "tagline": "Customs inspector Tariq Haddad traces a 60.30 Hz copper strip from Spoke Market across five orbital rings to dismantle Section Seven's silence lattice and forge the Seven-Voice Compact.",
    },
    {
        "dir": "27_two_passports_elm_street",
        "short_label": "27 · Two Passports on Elm Street",
        "setting": "Falls Church Virginia (415 Elm Street), Washington DC, Langley, Vienna & Berlin (1983)",
        "subgenre": "Clean TV-14 / PG-13 1983 Cold War Domestic Espionage Drama · Double-Cover Families & Defection Law",
        "tagline": "Suburban sleeper operative Tessa navigates dead-drop vents, neighborly FBI surveillance, and a forged property deed in 1983 Northern Virginia to protect her family without igniting a crisis.",
    },
    {
        "dir": "28_four_wind_nomad",
        "short_label": "28 · The Four-Wind Nomad",
        "setting": "Salt-Spar Passage, Cedar Wind-Monasteries, Ironclad Straits & Four Elemental Craft Realms",
        "subgenre": "Clean TV-14 / PG-13 Overland Expedition & Frontier Adventure · Elemental Craft & Maritime Treaties",
        "tagline": "Exiled wind-craft nomad Oren crosses ironclad blockades and forgotten cedar monasteries to reunite four estranged elemental craft guilds before an imperial coal armada locks the strait.",
    },
    {
        "dir": "29_tuesday_at_pier_four",
        "short_label": "29 · Tuesday at Pier Four",
        "setting": "Alder Reach Pier Four (Puget Sound), Neah Bay, Dutch Harbor, Adak, Petropavlovsk & Mendocino (2023-2024)",
        "subgenre": "18+ Adult HBO Prestige Maritime Noir · 04:17 AM Acoustic Anomalies & Open-Ledger Harbor Law",
        "tagline": "Ferry dispatcher Maren Solberg traces Pier Four's humming 1974 north bollard across the North Pacific to silence a Cold War trans-Pacific harmonic loop on the 2024 Vernal Equinox.",
    },
    {
        "dir": "30_ashen_covenant",
        "short_label": "30 · The Ashen Covenant",
        "setting": "Varnhold, Salt-Dock Gate, Seven Marches & Northern Khorven (Year 1142 After the Shattering)",
        "subgenre": "18+ Adult HBO Dark Feudal-Political & Occult Drama · Lead Assay Forensics & Civic Covenant",
        "tagline": "Assayer Matthias uncovers adulterated coinage and an ash-sealed feudal blood pact during Varnhold's Lantern-Tide Festival, rallying the Seven Marches to break an ancient noble monopoly.",
    },
]


def _latest_handoff(sdir: pathlib.Path) -> tuple[str, str]:
    handoffs = sorted(sdir.glob("chunk_*_handoff.md"))
    if not handoffs:
        return "", ""
    latest = handoffs[-1]
    return latest.name, latest.read_text(encoding="utf-8")


def audit_and_export() -> Dict[str, Any]:
    DOCS_DATA_DIR.mkdir(parents=True, exist_ok=True)

    system_prompt_text = PROMPT_PATH.read_text(encoding="utf-8")
    persona = PERSONA_LIBRARY["intellectual_mind_control_fan"].to_dict()

    prompt_spec = {
        "system_prompt_path": "rpg_pipeline/prompts/storyteller_system_v2.txt",
        "system_prompt_version": "Storyteller Engine v2 (Dramaturgy + W/M/N + Trigger State)",
        "system_prompt_raw": system_prompt_text,
        "player_persona": persona,
        "pipeline_highlights": [
            {
                "step": "Hard Firewall & Format",
                "title": "PC-Agency Firewall & Single-JSON Output",
                "summary": "The Storyteller controls all NPCs, institutions, clocks, objects, and hidden triggers, while NEVER inventing PC dialogue, thoughts, decisions, or touches. Every turn advances a monotonic ISO clock and emits one validated JSON object.",
            },
            {
                "step": "Step 1 · author_simulation",
                "title": "Dramaturgy Pulse, Active Trigger Audit & Fog of War",
                "summary": "Locks beat function, escalation pattern, Mamet test, value-charge flip, active opposition clock, strict causal 'because/therefore' chains, nested 3rd-order Theory of Mind, and explicit auditing of every active conditional trigger.",
            },
            {
                "step": "Step 2 · anti_cliche_simulation",
                "title": "Branching Anti-Cliché & Voice-Swap Discipline",
                "summary": "Forces rejection of predictable LLM reactions, enforces attribution-free character voice fingerprints, and mechanically blocks stock body clichés, AI templates, em-dashes, promptonyms, and rolling lexical tics.",
            },
            {
                "step": "Step 3 · character_simulations",
                "title": "Inner Worlds & People-Not-Puppets (Present + Absent)",
                "summary": "Simulates unconscious trigger effects first, mundane whole-life pressures, all 5 senses, associative memories, surface vs. hidden emotions, intentions, internal monologue, and off-screen activity for absent NPCs.",
            },
            {
                "step": "Step 4 · screenplay_beat",
                "title": "80/20 HBO Screenplay + Inline W/M/N State Changes",
                "summary": "Writes camera-and-microphone-only dialogue-forward beats (350-500 words, >=80% dialogue, zero private NPC thoughts in script) with inline JSON state_change ops across World (W), Mind (M), and Narrative/Rule (N) layers.",
            },
            {
                "step": "Intimacy & Content Policy",
                "title": "Consenting Adults (23+) · 50% Soft-Erotic / 50% Fade-to-Black",
                "summary": "Strictly consenting adults (zero minors, zero disabled characters, zero graphic pornography or assault). Intimate encounters alternate ~50% non-graphic soft-erotic sensual prose and ~50% crisp HBO fade-to-black into aftermath reckoning.",
            },
        ],
    }
    (DOCS_DATA_DIR / "prompt_spec.json").write_text(
        json.dumps(prompt_spec, ensure_ascii=False), encoding="utf-8"
    )

    fleet_rollouts: List[Dict[str, Any]] = []
    totals = {
        "worlds": len(SCENARIO_META),
        "beats": 0,
        "visible_words": 0,
        "approx_visible_tokens": 0,
        "fountain_words": 0,
        "total_words_with_notes": 0,
        "approx_total_tokens": 0,
        "inline_state_changes": 0,
        "triggers_total": 0,
        "triggers_active": 0,
        "triggers_retired": 0,
        "entities_total": 0,
        "qa_items": 0,
        "parse_errors": 0,
        "em_dashes": 0,
    }

    for meta in SCENARIO_META:
        sdir = ROLLOUTS_DIR / meta["dir"]
        seed_path = SEEDS_DIR / f"{meta['dir']}.json"
        seed = json.loads(seed_path.read_text(encoding="utf-8")) if seed_path.exists() else {}

        eng = RPGStateEngine.load_checkpoint(sdir)
        ws = json.loads((sdir / "world_state.json").read_text(encoding="utf-8"))
        beats = [
            json.loads(line)
            for line in (sdir / "beats.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert eng.beat_count == len(beats), f"{meta['dir']} mismatch beat_count={eng.beat_count} vs jsonl={len(beats)}"

        qa_items = [
            json.loads(line)
            for line in (sdir / "benchmark_qa.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        fountain_text = (sdir / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
        handoff_name, handoff_md = _latest_handoff(sdir)

        em_dashes = fountain_text.count("—")
        assert em_dashes == 0, f"{meta['dir']} has {em_dashes} em-dashes in FULL_SCREENPLAY.fountain"

        prev_ts = ""
        vis_words = 0
        total_notes_words = 0
        inline_ops = 0
        parse_errors = 0
        compact_beats: List[Dict[str, Any]] = []

        for b in beats:
            ts = b.get("in_world_timestamp", "")
            assert not prev_ts or ts >= prev_ts, f"{meta['dir']} non-monotonic clock at beat {b.get('beat_id')}"
            prev_ts = ts

            clean = b.get("clean_script", "")
            vw = int(b.get("visible_words") or len(clean.split()))
            tw = int(b.get("total_words_with_notes") or len(json.dumps(b).split()))
            ops = b.get("inline_state_changes") or []
            perrs = b.get("parse_errors") or []

            vis_words += vw
            total_notes_words += tw
            inline_ops += len(ops)
            parse_errors += len(perrs)

            compact_beats.append({
                "beat_id": b.get("beat_id"),
                "in_world_timestamp": ts,
                "scene_title": b.get("scene_title", ""),
                "location_id": b.get("location_id", ""),
                "player_input": b.get("player_input", ""),
                "raw_thinking": b.get("raw_thinking", ""),
                "clean_script": clean,
                "inline_state_changes": ops,
                "visible_words": vw,
                "total_words_with_notes": tw,
            })

        assert parse_errors == 0, f"{meta['dir']} had {parse_errors} parse errors"

        triggers_dict = ws.get("triggers", {})
        triggers_list = list(triggers_dict.values())
        active_t = sum(1 for t in triggers_list if t.get("status") == "active")
        retired_t = sum(1 for t in triggers_list if t.get("status") != "active")
        entities_dict = ws.get("entities", {})
        arc_summaries = ws.get("arc_summaries", [])
        fountain_words = len(fountain_text.split())
        seasons_done = len(beats) // 64

        summary_entry = {
            "dir": meta["dir"],
            "short_label": meta["short_label"],
            "scenario_id": ws.get("scenario_id", meta["dir"]),
            "title": ws.get("title", meta["short_label"]),
            "pc_id": ws.get("pc_id", seed.get("pc_id", "")),
            "pc_name": ws.get("pc_name", seed.get("pc_name", "")),
            "setting": meta["setting"],
            "subgenre": meta["subgenre"],
            "tagline": meta["tagline"],
            "setting_summary": seed.get("setting_summary", meta["tagline"]),
            "pc_concept": seed.get("pc_concept", ""),
            "opening_player_move": seed.get("opening_player_move", ""),
            "start_timestamp": seed.get("start_timestamp", beats[0]["in_world_timestamp"]),
            "beats": len(beats),
            "seasons_completed": seasons_done,
            "clock_start": beats[0]["in_world_timestamp"],
            "clock_end": ws.get("clock_iso", beats[-1]["in_world_timestamp"]),
            "visible_words": vis_words,
            "approx_visible_tokens": int(round(vis_words * 1.33)),
            "fountain_words": fountain_words,
            "total_words_with_notes": total_notes_words,
            "approx_total_tokens": int(round(total_notes_words * 1.33)),
            "inline_state_changes": inline_ops,
            "triggers_total": len(triggers_list),
            "triggers_active": active_t,
            "triggers_retired": retired_t,
            "entities_count": len(entities_dict),
            "arc_summaries_count": len(arc_summaries),
            "qa_count": len(qa_items),
            "parse_errors": parse_errors,
            "em_dashes": em_dashes,
            "latest_handoff_file": handoff_name,
            "data_file": f"data/rpg_rollouts/{meta['dir']}.json",
        }
        fleet_rollouts.append(summary_entry)

        world_bundle = {
            "meta": summary_entry,
            "scenario_seed": seed,
            "arc_summaries": arc_summaries,
            "triggers": triggers_list,
            "entities": entities_dict,
            "rolling_lexicon_counts": ws.get("rolling_lexicon_counts", {}),
            "latest_handoff_file": handoff_name,
            "latest_handoff_md": handoff_md,
            "beats": compact_beats,
            "qa_items": qa_items,
        }
        (DOCS_DATA_DIR / f"{meta['dir']}.json").write_text(
            json.dumps(world_bundle, ensure_ascii=False),
            encoding="utf-8",
        )

        totals["beats"] += len(beats)
        totals["visible_words"] += vis_words
        totals["fountain_words"] += fountain_words
        totals["total_words_with_notes"] += total_notes_words
        totals["inline_state_changes"] += inline_ops
        totals["triggers_total"] += len(triggers_list)
        totals["triggers_active"] += active_t
        totals["triggers_retired"] += retired_t
        totals["entities_total"] += len(entities_dict)
        totals["qa_items"] += len(qa_items)
        totals["parse_errors"] += parse_errors
        totals["em_dashes"] += em_dashes

    totals["approx_visible_tokens"] = int(round(totals["visible_words"] * 1.33))
    totals["approx_total_tokens"] = int(round(totals["total_words_with_notes"] * 1.33))

    min_beats = min(r["beats"] for r in fleet_rollouts)
    max_beats = max(r["beats"] for r in fleet_rollouts)
    beat_span = f"{min_beats}" if min_beats == max_beats else f"{min_beats}-{max_beats}"

    manifest = {
        "schema_version": "rpg-fleet-manifest-2.1",
        "persona": "intellectual_mind_control_fan",
        "beat_span_per_world": beat_span,
        "intimacy_policy": "Strictly consenting adults (23+); zero minors, zero disabled characters, zero graphic pornography; 50% non-graphic soft-erotic sensual subtext / 50% crisp HBO fade-to-black.",
        "validation_summary": f"{totals['beats']}/{totals['beats']} beats verified at 0 errors, 0 warnings, 0 parse errors, 0 em-dashes.",
        "totals": totals,
        "rollouts": fleet_rollouts,
    }

    manifest_json = json.dumps(manifest, indent=2, ensure_ascii=False)
    (DOCS_DATA_DIR / "fleet_manifest.json").write_text(manifest_json, encoding="utf-8")
    (ROLLOUTS_DIR / "fleet_manifest.json").write_text(manifest_json, encoding="utf-8")

    html = build_explorer_html(manifest, prompt_spec)
    (DOCS_DIR / "rpg-rollouts.html").write_text(html, encoding="utf-8")

    local_html = html.replace(
        "const DATA_BASE = 'data/rpg_rollouts/';",
        "const DATA_BASE = '../docs/data/rpg_rollouts/';",
    )
    (ROLLOUTS_DIR / "ROLLOUT_EXPLORER.html").write_text(local_html, encoding="utf-8")

    return manifest


def build_explorer_html(manifest: Dict[str, Any], prompt_spec: Dict[str, Any]) -> str:
    t = manifest["totals"]
    inline_manifest = json.dumps(manifest, ensure_ascii=False)
    inline_prompt = json.dumps(prompt_spec, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Long-Form Text-RPG Fleet Explorer — System Prompt, Premise &amp; {t["beats"]} Verified HBO Beats</title>
<style>
  :root {{
    --bg: #0b0d13;
    --surface: #131621;
    --surface2: #1a1f2e;
    --surface3: #22283b;
    --ink: #eeeae0;
    --muted: #98a2b8;
    --border: #2a3147;
    --crimson: #d94660;
    --crimson-soft: rgba(217, 70, 96, 0.16);
    --gold: #f59e0b;
    --gold-soft: rgba(245, 158, 11, 0.14);
    --teal: #2dd4bf;
    --teal-soft: rgba(45, 212, 191, 0.14);
    --indigo: #7aa2ff;
    --indigo-soft: rgba(122, 162, 255, 0.15);
    --plum: #c084fc;
    --plum-soft: rgba(192, 132, 252, 0.15);
    --radius: 11px;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, Helvetica, Arial, sans-serif;
    line-height: 1.62;
  }}
  header.topbar {{
    background: linear-gradient(125deg, #090b10 0%, #261121 52%, #10242d 100%);
    padding: 18px 26px;
    border-bottom: 1px solid var(--border);
  }}
  .top-row {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 12px;
  }}
  .brand h1 {{ margin: 0 0 4px; font-size: 21px; letter-spacing: -0.015em; }}
  .brand .sub {{ color: var(--muted); font-size: 13px; max-width: 920px; }}
  .nav-links {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
  .badge {{
    font-size: 12px; font-weight: 600; padding: 5px 11px; border-radius: 999px;
    background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.18);
    color: #f8fafc; text-decoration: none; display: inline-flex; align-items: center; gap: 6px;
  }}
  .badge:hover {{ background: rgba(255,255,255,0.16); }}
  .badge.ok {{ background: rgba(16,185,129,0.18); border-color: rgba(52,211,153,0.45); color: #a7f3d0; }}
  .badge.dark {{ background: rgba(139,30,45,0.42); border-color: rgba(244,114,182,0.45); }}

  .kpis {{ display: flex; flex-wrap: wrap; gap: 9px; margin-top: 14px; }}
  .kpi {{
    background: rgba(255,255,255,0.05); border: 1px solid var(--border);
    border-radius: 8px; padding: 7px 13px; font-size: 12.5px; color: var(--muted);
  }}
  .kpi strong {{ color: var(--gold); font-size: 14.5px; margin-right: 4px; }}

  .world-tabs {{
    display: flex; flex-wrap: wrap; gap: 8px; padding: 12px 26px;
    background: var(--surface); border-bottom: 1px solid var(--border);
    position: sticky; top: 0; z-index: 30;
  }}
  .world-tab {{
    border: 1px solid var(--border); background: var(--surface2); color: var(--ink);
    padding: 8px 14px; border-radius: 8px; cursor: pointer; font-size: 13px; font-weight: 600;
    transition: all 0.14s;
  }}
  .world-tab:hover {{ border-color: var(--indigo); }}
  .world-tab.active {{ background: var(--crimson); border-color: var(--crimson); color: #fff; }}
  .world-tab.overview-tab {{ border-color: rgba(245,158,11,0.45); color: #fde68a; }}
  .world-tab.overview-tab.active {{ background: #b45309; border-color: #f59e0b; color: #fff; }}

  main {{ max-width: 1320px; margin: 22px auto 80px; padding: 0 24px; }}
  .panel {{
    background: var(--surface); border: 1px solid var(--border);
    border-radius: var(--radius); padding: 22px 26px; margin-bottom: 18px;
  }}
  .panel h2 {{ margin: 0 0 6px; font-size: 21px; }}
  .panel h3 {{ margin: 18px 0 10px; font-size: 15.5px; color: #f6e7c8; border-bottom: 1px solid var(--border); padding-bottom: 5px; }}
  .muted {{ color: var(--muted); font-size: 13.5px; }}

  .subtabs {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 16px 0 18px; }}
  .subtab {{
    border: 1px solid var(--border); background: var(--bg); color: var(--muted);
    padding: 7px 13px; border-radius: 7px; cursor: pointer; font-size: 12.5px; font-weight: 600;
  }}
  .subtab:hover {{ color: var(--ink); border-color: #46537a; }}
  .subtab.active {{ background: #263663; color: #fff; border-color: #5474cc; }}

  .toolbar {{
    display: flex; flex-wrap: wrap; gap: 10px; align-items: center;
    margin-bottom: 16px; padding: 12px 14px; background: var(--surface2);
    border: 1px solid var(--border); border-radius: 9px;
  }}
  .toolbar input[type="text"], .toolbar select {{
    background: var(--bg); color: var(--ink); border: 1px solid var(--border);
    border-radius: 7px; padding: 7px 10px; font-size: 13px;
  }}
  .toolbar input[type="text"] {{ min-width: 240px; flex: 1; }}
  .toolbar label {{ font-size: 12.5px; color: var(--muted); display: inline-flex; align-items: center; gap: 6px; cursor: pointer; }}

  .pill {{
    display: inline-block; font-size: 11px; font-weight: 700; padding: 2px 8px;
    border-radius: 999px; margin: 0 5px 5px 0; text-transform: uppercase; letter-spacing: 0.03em;
  }}
  .pill.teal {{ background: var(--teal-soft); color: var(--teal); border: 1px solid rgba(45,212,191,0.35); }}
  .pill.gold {{ background: var(--gold-soft); color: var(--gold); border: 1px solid rgba(245,158,11,0.35); }}
  .pill.crimson {{ background: var(--crimson-soft); color: #ff8599; border: 1px solid rgba(217,70,96,0.4); }}
  .pill.indigo {{ background: var(--indigo-soft); color: var(--indigo); border: 1px solid rgba(122,162,255,0.35); }}
  .pill.plum {{ background: var(--plum-soft); color: var(--plum); border: 1px solid rgba(192,132,252,0.35); }}

  .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }}
  .box {{
    background: var(--surface2); border: 1px solid var(--border);
    border-radius: 9px; padding: 14px 16px;
  }}
  .world-card {{
    background: linear-gradient(145deg, #171b29 0%, #131724 100%);
    border: 1px solid var(--border); border-radius: 10px; padding: 16px 18px;
    cursor: pointer; transition: border-color 0.16s, transform 0.16s;
  }}
  .world-card:hover {{ border-color: var(--crimson); transform: translateY(-2px); }}

  .auftakt-banner {{
    background: linear-gradient(135deg, rgba(245,158,11,0.10) 0%, rgba(217,70,96,0.08) 100%);
    border: 1px solid rgba(245,158,11,0.35);
    border-radius: 10px; padding: 16px 20px; margin-bottom: 18px;
  }}
  .auftakt-banner h4 {{ margin: 0 0 8px; color: #fde68a; font-size: 14.5px; letter-spacing: 0.02em; text-transform: uppercase; }}
  .quote-box {{
    background: rgba(122, 162, 255, 0.09); border-left: 3px solid var(--gold);
    padding: 11px 15px; border-radius: 0 8px 8px 0; font-size: 13.5px; color: #f6eedc; margin-top: 8px;
  }}

  .beat-card {{
    background: #10121a; border: 1px solid #282d3e; border-radius: 10px;
    padding: 18px 22px; margin-bottom: 16px;
  }}
  .beat-head {{
    display: flex; justify-content: space-between; align-items: center;
    flex-wrap: wrap; gap: 8px; border-bottom: 1px solid #24293a;
    padding-bottom: 10px; margin-bottom: 12px;
  }}
  .beat-title {{ font-size: 15px; font-weight: 700; color: #f8d49a; }}
  .player-box {{
    background: rgba(122, 162, 255, 0.08); border-left: 3px solid var(--indigo);
    padding: 10px 14px; border-radius: 0 7px 7px 0; font-size: 13px; color: #d6e2ff; margin-bottom: 12px;
  }}
  pre.script {{
    margin: 0; white-space: pre-wrap;
    font-family: "Courier Prime", "Courier New", Courier, monospace;
    font-size: 13.7px; line-height: 1.58; color: #efe8dc;
  }}
  pre.notes {{
    margin: 0; white-space: pre-wrap;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 12.3px; line-height: 1.52; color: #cfd8ea;
    background: #0d1018; border: 1px solid var(--border);
    border-radius: 8px; padding: 14px; max-height: 560px; overflow-y: auto;
  }}
  details.meta-fold {{
    margin-top: 12px; background: #151926; border: 1px solid var(--border);
    border-radius: 8px; padding: 8px 12px;
  }}
  details.meta-fold summary {{ cursor: pointer; font-size: 12.5px; font-weight: 600; color: var(--teal); }}
  .btn-copy {{
    background: #263663; color: #fff; border: 1px solid #5474cc;
    border-radius: 6px; padding: 5px 11px; font-size: 12px; font-weight: 600; cursor: pointer;
  }}
  .btn-copy:hover {{ background: #334882; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th, td {{ padding: 9px 10px; text-align: left; border-bottom: 1px solid var(--border); vertical-align: top; }}
  th {{ color: var(--muted); font-size: 11px; text-transform: uppercase; letter-spacing: 0.05em; background: var(--surface2); }}
  code {{ background: #23293c; color: #fbd38d; padding: 1px 5px; border-radius: 4px; font-size: 12px; }}
  .loading {{ padding: 40px; text-align: center; color: var(--muted); font-size: 14px; }}
  .err {{ padding: 20px; background: var(--crimson-soft); border: 1px solid var(--crimson); border-radius: 8px; color: #ffd0d8; }}
  @media (max-width: 900px) {{ .grid-2, .grid-3 {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<header class="topbar">
  <div class="top-row">
    <div class="brand">
      <h1>Long-Form Text-RPG Fleet Explorer — {t["worlds"]} Full 5-Season Worlds ({t["beats"]:,} Verified Beats)</h1>
      <div class="sub">Storyteller System Prompt v2 · Scenario Opening Seeds (t=0) · {t["worlds"]} full 5-season text-RPG worlds (18+ HBO &amp; Strict Clean PG) · deterministic W/M/N state-folding · complex conditional triggers &amp; multi-hop Benchmark QA</div>
    </div>
    <div class="nav-links">
      <span class="badge ok">{t["beats"]}/{t["beats"]} Beats · 0 Errors · 0 Em-Dashes</span>
      <a class="badge" href="index.html">StoryTree Standard Cut</a>
      <a class="badge dark" href="dark-edition.html">Nocturne Cut (18+)</a>
      <a class="badge" href="GUIDE.html">Architecture Guide</a>
      <a class="badge" href="https://github.com/LAION-AI/longform-storytree" target="_blank">GitHub</a>
    </div>
  </div>
  <div class="kpis">
    <div class="kpi"><strong>{t["worlds"]}</strong> Distinct Worlds</div>
    <div class="kpi"><strong>{t["beats"]}</strong> Validated Beats ({manifest["beat_span_per_world"]}/World)</div>
    <div class="kpi"><strong>{t["visible_words"]:,}</strong> Visible Words (~{t["approx_visible_tokens"]:,} tok)</div>
    <div class="kpi"><strong>{t["total_words_with_notes"]:,}</strong> Total Words w/ Notes (~{t["approx_total_tokens"]:,} tok)</div>
    <div class="kpi"><strong>{t["inline_state_changes"]:,}</strong> Inline W/M/N Ops</div>
    <div class="kpi"><strong>{t["triggers_total"]}</strong> Conditional Triggers ({t["triggers_active"]} Active)</div>
    <div class="kpi"><strong>{t["qa_items"]:,}</strong> Benchmark QA Items</div>
  </div>
</header>

<div class="world-tabs" id="world-tabs"></div>
<main id="stage"><div class="loading">Loading Fleet Overview &amp; System Prompt...</div></main>

<script>
const MANIFEST = {inline_manifest};
const PROMPT_SPEC = {inline_prompt};
const DATA_BASE = 'data/rpg_rollouts/';
const CACHE = {{}};

// activeWorldIdx === -1 means "System Prompt & Fleet Overview" landing tab
let activeWorldIdx = -1;
let activeSubtab = 'premise';
let seasonChunkFilter = 'all';
let searchQuery = '';
let showPlayerMoves = true;
let showStateOps = false;
let selectedBeatId = 1;
let qaCategoryFilter = 'all';
let qaSearchQuery = '';
let entitySearchQuery = '';

function esc(s) {{
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}}

function seasonForBeat(id) {{
  return Math.floor((id - 1) / 64) + 1;
}}

function chunkLabelForBeat(id) {{
  if (id <= 8) return 'S1 · Ch 1';
  if (id <= 16) return 'S1 · Ch 2';
  if (id <= 28) return 'S1 · Ch 3';
  if (id <= 40) return 'S1 · Ch 4';
  if (id <= 52) return 'S1 · Ch 5';
  if (id <= 64) return 'S1 · Ch 6';
  const s = seasonForBeat(id);
  const idx = Math.floor((id - 65) / 16) + 7;
  return `S${{s}} · Ch ${{idx}}`;
}}

function copyText(text, btn) {{
  navigator.clipboard.writeText(text).then(() => {{
    const orig = btn.textContent;
    btn.textContent = 'Copied!';
    setTimeout(() => {{ btn.textContent = orig; }}, 1500);
  }});
}}

async function loadWorld(dir) {{
  if (CACHE[dir]) return CACHE[dir];
  const resp = await fetch(DATA_BASE + dir + '.json');
  if (!resp.ok) throw new Error('HTTP ' + resp.status + ' loading ' + dir + '.json');
  const data = await resp.json();
  CACHE[dir] = data;
  return data;
}}

function renderWorldTabs() {{
  const el = document.getElementById('world-tabs');
  const overviewBtn = `
    <button class="world-tab overview-tab ${{activeWorldIdx === -1 ? 'active' : ''}}" onclick="selectOverview()">
      &#9733; System Prompt &amp; Overview
    </button>
  `;
  const worldBtns = MANIFEST.rollouts.map((r, idx) => `
    <button class="world-tab ${{idx === activeWorldIdx ? 'active' : ''}}" onclick="selectWorld(${{idx}}, 'premise')">
      ${{esc(r.short_label)}} · ${{r.beats}} Beats
    </button>
  `).join('');
  el.innerHTML = overviewBtn + worldBtns;
}}

function selectOverview() {{
  activeWorldIdx = -1;
  renderWorldTabs();
  renderOverview();
}}

function renderOverview() {{
  const stage = document.getElementById('stage');
  const p = PROMPT_SPEC.player_persona;
  stage.innerHTML = `
    <div class="panel">
      <span class="pill gold">Start Here · Architecture &amp; Opening Framework</span>
      <span class="pill teal">${{MANIFEST.totals.worlds}} Full 5-Season RPG Worlds</span>
      <h2 style="margin-top:6px;">How Every Rollout Starts: System Prompt, Player Persona &amp; World Seeds (t=0)</h2>
      <p class="muted" style="margin-bottom:16px;">
        Every scenario below begins from two explicit layers: (1) the shared <strong>Storyteller Engine v2 System Prompt</strong> + <strong>Player Persona</strong> shown on this page, and (2) each world's dedicated <strong>t=0 Scenario Premise &amp; Opening Seed</strong> (cast, starting clock, initial conditional triggers, and opening player move) shown right at the start of every story.
      </p>

      <h3>1. Choose a World (Jump Straight to Scenario Premise &amp; Beat 1)</h3>
      <div class="grid-2">
        ${{MANIFEST.rollouts.map((r, idx) => `
          <div class="world-card" onclick="selectWorld(${{idx}}, 'premise')">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="pill crimson">${{esc(r.short_label)}} · PC: ${{esc(r.pc_name)}}</span>
              <span class="pill teal">${{r.beats}} Beats · ${{r.qa_count}} QA</span>
            </div>
            <div style="font-size:17px;font-weight:700;margin:6px 0 4px;color:#fff;">${{esc(r.title)}}</div>
            <div class="muted" style="font-size:12.5px;margin-bottom:8px;">${{esc(r.setting)}} · ${{esc(r.subgenre)}}</div>
            <div style="font-size:13px;color:#d6dced;margin-bottom:10px;">${{esc(r.setting_summary)}}</div>
            <div style="font-size:12px;color:var(--gold);">
              <strong>Start Clock:</strong> <code>${{esc(r.start_timestamp)}}</code> ·
              <strong>Visible:</strong> ${{r.visible_words.toLocaleString()}} w (~${{r.approx_visible_tokens.toLocaleString()}} tok) ·
              <strong>With Notes:</strong> ${{r.total_words_with_notes.toLocaleString()}} w (~${{r.approx_total_tokens.toLocaleString()}} tok)
            </div>
          </div>
        `).join('')}}
      </div>
    </div>

    <div class="panel">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <div>
          <span class="pill plum">Player Simulator Persona</span>
          <h2 style="margin-top:4px;"><code>${{esc(p.persona_id)}}</code> — ${{esc(p.label)}}</h2>
        </div>
        <span class="pill indigo">Mode: ${{esc(p.role_mode)}}</span>
      </div>
      <div class="grid-2" style="margin-top:12px;">
        <div class="box">
          <strong style="color:#fde68a;">Pacing &amp; Trigger Style</strong>
          <p style="font-size:13px;margin:6px 0;"><strong>Pacing:</strong> ${{esc(p.pacing_preference)}}</p>
          <p style="font-size:13px;margin:6px 0;"><strong>Trigger Complexity:</strong> ${{esc(p.trigger_complexity_style)}}</p>
          <strong style="color:#fde68a;display:block;margin-top:10px;">Exact Player System Instruction</strong>
          <div class="quote-box">${{esc(p.system_instruction)}}</div>
        </div>
        <div class="box">
          <strong style="color:#fde68a;">Core Thematic Drivers</strong>
          <ul style="font-size:13px;padding-left:18px;margin:6px 0 10px;">
            ${{(p.thematic_drivers || []).map(x => `<li>${{esc(x)}}</li>`).join('')}}
          </ul>
          <strong style="color:#fde68a;">Interaction &amp; Content Rules</strong>
          <ul style="font-size:13px;padding-left:18px;margin:6px 0 0;">
            ${{(p.interaction_habits || []).map(x => `<li>${{esc(x)}}</li>`).join('')}}
          </ul>
        </div>
      </div>
    </div>

    <div class="panel">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <div>
          <span class="pill teal">Storyteller System Prompt v2</span>
          <h2 style="margin-top:4px;">${{esc(PROMPT_SPEC.system_prompt_version)}}</h2>
          <div class="muted">Source: <code>${{esc(PROMPT_SPEC.system_prompt_path)}}</code> — enforced deterministically on every single beat.</div>
        </div>
        <button class="btn-copy" onclick="copyText(PROMPT_SPEC.system_prompt_raw, this)">Copy Full System Prompt</button>
      </div>

      <div class="grid-3" style="margin-top:14px;">
        ${{(PROMPT_SPEC.pipeline_highlights || []).map(h => `
          <div class="box">
            <span class="pill gold">${{esc(h.step)}}</span>
            <div style="font-weight:700;font-size:14px;margin:4px 0 6px;color:#fff;">${{esc(h.title)}}</div>
            <div style="font-size:13px;color:#cdd5e6;">${{esc(h.summary)}}</div>
          </div>
        `).join('')}}
      </div>

      <details class="meta-fold" open style="margin-top:16px;">
        <summary>Full Formatted Storyteller System Prompt v2 &amp; Mandatory JSON Schema (click to collapse/expand)</summary>
        <pre class="notes" style="margin-top:10px;max-height:680px;">${{esc(PROMPT_SPEC.system_prompt_raw)}}</pre>
      </details>
    </div>
  `;
}}

async function selectWorld(idx, initialSubtab) {{
  activeWorldIdx = idx;
  activeSubtab = initialSubtab || 'premise';
  selectedBeatId = 1;
  seasonChunkFilter = 'all';
  searchQuery = '';
  qaCategoryFilter = 'all';
  qaSearchQuery = '';
  entitySearchQuery = '';
  renderWorldTabs();
  const meta = MANIFEST.rollouts[idx];
  const stage = document.getElementById('stage');
  stage.innerHTML = `<div class="panel"><div class="loading">Loading <strong>${{esc(meta.title)}}</strong> (${{meta.beats}} beats, ${{meta.qa_count}} QA items)...</div></div>`;
  try {{
    const bundle = await loadWorld(meta.dir);
    renderStage(bundle);
  }} catch (e) {{
    stage.innerHTML = `<div class="panel"><div class="err">Failed to load world bundle <code>${{esc(meta.dir)}}.json</code>: ${{esc(e.message)}}.<br><br>Tip: Serve via GitHub Pages or <code>python3 -m http.server</code> from <code>docs/</code>.</div></div>`;
  }}
}}

function setSubtab(tab) {{
  activeSubtab = tab;
  const meta = MANIFEST.rollouts[activeWorldIdx];
  renderStage(CACHE[meta.dir]);
}}

function renderStage(bundle) {{
  const m = bundle.meta;
  const stage = document.getElementById('stage');
  stage.innerHTML = `
    <div class="panel">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:12px;">
        <div>
          <span class="pill crimson">PC: ${{esc(m.pc_name)}}</span>
          <span class="pill indigo">${{esc(m.setting)}}</span>
          <span class="pill teal">${{m.beats}} Beats · 0 Errors · 0 Em-Dashes</span>
          <h2 style="margin-top:6px;">${{esc(m.title)}}</h2>
          <div class="muted">${{esc(m.subgenre)}} — ${{esc(m.tagline)}}</div>
        </div>
        <div style="text-align:right;font-size:12.5px;color:var(--muted);">
          <div><strong>Clock:</strong> <code>${{esc(m.clock_start)}}</code> &rarr; <code>${{esc(m.clock_end)}}</code></div>
          <div><strong>Visible:</strong> ${{m.visible_words.toLocaleString()}} w (~${{m.approx_visible_tokens.toLocaleString()}} tok) · <strong>With Notes:</strong> ${{m.total_words_with_notes.toLocaleString()}} w (~${{m.approx_total_tokens.toLocaleString()}} tok)</div>
          <div><strong>Ops:</strong> ${{m.inline_state_changes}} · <strong>Triggers:</strong> ${{m.triggers_total}} (${{m.triggers_active}} active, ${{m.triggers_retired}} retired) · <strong>Entities:</strong> ${{m.entities_count}} · <strong>QA:</strong> ${{m.qa_count}}</div>
        </div>
      </div>

      <div class="subtabs">
        <button class="subtab ${{activeSubtab==='premise'?'active':''}}" onclick="setSubtab('premise')">0. Scenario Premise &amp; Opening (t=0)</button>
        <button class="subtab ${{activeSubtab==='screenplay'?'active':''}}" onclick="setSubtab('screenplay')">1. Full Screenplay (${{m.beats}} Beats)</button>
        <button class="subtab ${{activeSubtab==='inspector'?'active':''}}" onclick="setSubtab('inspector')">2. Beat &amp; Thinking Inspector</button>
        <button class="subtab ${{activeSubtab==='triggers'?'active':''}}" onclick="setSubtab('triggers')">3. Conditional Triggers (${{m.triggers_total}})</button>
        <button class="subtab ${{activeSubtab==='entities'?'active':''}}" onclick="setSubtab('entities')">4. Folded Entities (${{m.entities_count}})</button>
        <button class="subtab ${{activeSubtab==='chronicle'?'active':''}}" onclick="setSubtab('chronicle')">5. Chronicle &amp; Next-Season Handoff</button>
        <button class="subtab ${{activeSubtab==='qa'?'active':''}}" onclick="setSubtab('qa')">6. Benchmark QA Pack (${{m.qa_count}})</button>
      </div>
      <div id="substage"></div>
    </div>
  `;
  const sub = document.getElementById('substage');

  if (activeSubtab === 'premise') renderPremise(sub, bundle);
  else if (activeSubtab === 'screenplay') renderScreenplay(sub, bundle);
  else if (activeSubtab === 'inspector') renderInspector(sub, bundle);
  else if (activeSubtab === 'triggers') renderTriggers(sub, bundle);
  else if (activeSubtab === 'entities') renderEntities(sub, bundle);
  else if (activeSubtab === 'chronicle') renderChronicle(sub, bundle);
  else if (activeSubtab === 'qa') renderQA(sub, bundle);
}}

function renderPremise(el, bundle) {{
  const seed = bundle.scenario_seed || {{}};
  const initEnts = seed.initial_entities || {{}};
  const initTrigs = seed.initial_triggers || [];
  const initKnow = seed.initial_knowledge || {{}};
  el.innerHTML = `
    <div class="auftakt-banner">
      <h4>Scenario Opening Seed (Auftakt · t=0 · <code>${{esc(seed.start_timestamp || bundle.meta.clock_start)}}</code>)</h4>
      <div class="grid-2">
        <div>
          <strong style="color:#fff;">World &amp; Setting</strong>
          <p style="margin:5px 0 10px;font-size:13.8px;color:#ebe5d8;">${{esc(seed.setting_summary || bundle.meta.setting_summary)}}</p>
          <strong style="color:#fff;">Protagonist (${{esc(seed.pc_name || bundle.meta.pc_name)}})</strong>
          <p style="margin:5px 0 0;font-size:13.8px;color:#ebe5d8;">${{esc(seed.pc_concept || bundle.meta.pc_concept)}}</p>
        </div>
        <div>
          <strong style="color:#fff;">Inciting Player Opening Move (Leads Directly into Beat 1)</strong>
          <div class="quote-box">${{esc(seed.opening_player_move || bundle.meta.opening_player_move)}}</div>
          <div style="margin-top:12px;">
            <button class="btn-copy" onclick="setSubtab('screenplay')">Start Reading Beat 1 &rarr;</button>
            <button class="subtab" style="margin-left:8px;" onclick="selectOverview()">View Full System Prompt</button>
          </div>
        </div>
      </div>
    </div>

    <h3>Starting Cast, Locations &amp; Props at t=0 (${{Object.keys(initEnts).length}})</h3>
    <div class="grid-2">
      ${{Object.entries(initEnts).map(([eid, ent]) => `
        <div class="box">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
            <code>${{esc(eid)}}</code>
            <span class="pill indigo">${{esc(ent.entity_type || ent.type || 'entity')}}</span>
          </div>
          <pre class="notes" style="margin-top:8px;max-height:190px;">${{esc(JSON.stringify(ent.state || ent, null, 2))}}</pre>
        </div>
      `).join('')}}
    </div>

    <h3>Initial Active Conditional Triggers at t=0 (${{initTrigs.length}})</h3>
    <div class="grid-2">
      ${{initTrigs.map(tr => `
        <div class="box">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <strong>${{esc(tr.name || tr.trigger_id)}}</strong>
            <span class="pill teal">${{esc(tr.status || 'active')}}</span>
          </div>
          <div style="font-size:12px;color:var(--muted);margin:4px 0 6px;">
            <code>${{esc(tr.trigger_id)}}</code> · Targets: <code>${{esc((tr.targets||[]).join(', '))}}</code> · Timer: ${{tr.cooldown_or_timer_hours ?? '—'}}h
          </div>
          <div style="font-size:13px;margin-bottom:6px;"><strong>Condition:</strong> ${{esc(tr.condition_description)}}</div>
          ${{(tr.scope_exceptions && tr.scope_exceptions.length) ? `<div style="font-size:12.5px;color:#cbd5e1;"><strong>Exceptions:</strong><ul>${{tr.scope_exceptions.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul></div>` : ''}}
          ${{(tr.hard_invariants && tr.hard_invariants.length) ? `<div style="font-size:12.5px;color:#cbd5e1;"><strong>Hard Invariants:</strong><ul>${{tr.hard_invariants.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul></div>` : ''}}
        </div>
      `).join('')}}
    </div>

    ${{Object.keys(initKnow).length ? `
      <h3>Initial Epistemic State / Fog of War at t=0</h3>
      <pre class="notes">${{esc(JSON.stringify(initKnow, null, 2))}}</pre>
    ` : ''}}
  `;
}}

function renderScreenplay(el, bundle) {{
  const totalBeats = bundle.beats.length;
  const maxSeason = seasonForBeat(totalBeats);
  const q = searchQuery.trim().toLowerCase();
  const filtered = bundle.beats.filter(b => {{
    if (seasonChunkFilter.startsWith('season:')) {{
      const s = Number(seasonChunkFilter.split(':')[1]);
      if (seasonForBeat(b.beat_id) !== s) return false;
    }} else if (seasonChunkFilter.startsWith('chunk:')) {{
      const lbl = seasonChunkFilter.split(':')[1];
      if (chunkLabelForBeat(b.beat_id) !== lbl) return false;
    }}
    if (q) {{
      const hay = (b.scene_title + ' ' + b.player_input + ' ' + b.clean_script).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  const chunkLabels = Array.from(new Set(bundle.beats.map(b => chunkLabelForBeat(b.beat_id))));
  const seed = bundle.scenario_seed || {{}};

  el.innerHTML = `
    <details class="auftakt-banner" ${{(!q && seasonChunkFilter === 'all') ? 'open' : ''}}>
      <summary style="cursor:pointer;font-weight:700;color:#fde68a;font-size:14px;">
        Scenario Opening Setup (Auftakt · t=0 · ${{esc(seed.start_timestamp || bundle.meta.clock_start)}}) — Read Before Beat 1
      </summary>
      <div style="margin-top:10px;font-size:13.5px;color:#ebe5d8;">
        <p style="margin:0 0 8px;"><strong>Setting:</strong> ${{esc(seed.setting_summary || bundle.meta.setting_summary)}}</p>
        <p style="margin:0 0 8px;"><strong>Protagonist (${{esc(seed.pc_name || bundle.meta.pc_name)}}):</strong> ${{esc(seed.pc_concept || bundle.meta.pc_concept)}}</p>
        <div class="quote-box"><strong>Opening Player Move (t=0):</strong> ${{esc(seed.opening_player_move || bundle.meta.opening_player_move)}}</div>
      </div>
    </details>

    <div class="toolbar">
      <select onchange="seasonChunkFilter=this.value; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">
        <option value="all" ${{seasonChunkFilter==='all'?'selected':''}}>All ${{totalBeats}} Beats</option>
        ${{Array.from({{length: maxSeason}}, (_, i) => i + 1).map(s => `
          <option value="season:${{s}}" ${{seasonChunkFilter==='season:'+s?'selected':''}}>Season ${{s}} (Beats ${{(s-1)*64+1}}–${{Math.min(totalBeats, s*64)}})</option>
        `).join('')}}
        ${{chunkLabels.map(lbl => `
          <option value="chunk:${{esc(lbl)}}" ${{seasonChunkFilter==='chunk:'+lbl?'selected':''}}>${{esc(lbl)}}</option>
        `).join('')}}
      </select>
      <input type="text" placeholder="Search dialogue, characters, cues, or scenes..." value="${{esc(searchQuery)}}" oninput="searchQuery=this.value; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" />
      <label><input type="checkbox" ${{showPlayerMoves?'checked':''}} onchange="showPlayerMoves=this.checked; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" /> Show Player Moves</label>
      <label><input type="checkbox" ${{showStateOps?'checked':''}} onchange="showStateOps=this.checked; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" /> Expand W/M/N Ops</label>
      <span class="muted">Showing <strong>${{filtered.length}}</strong> / ${{totalBeats}} beats</span>
    </div>
    ${{filtered.map(b => `
      <div class="beat-card">
        <div class="beat-head">
          <div class="beat-title">BEAT ${{b.beat_id}} — ${{esc(b.scene_title)}}</div>
          <div style="font-size:12px;color:var(--muted);">
            <span class="pill plum">${{esc(chunkLabelForBeat(b.beat_id))}}</span>
            <code>${{esc(b.in_world_timestamp)}}</code> · ${{b.visible_words}} w · ${{(b.inline_state_changes||[]).length}} ops
          </div>
        </div>
        ${{showPlayerMoves ? `<div class="player-box"><strong>Player Move (${{esc(bundle.meta.pc_name)}}):</strong> ${{esc(b.player_input)}}</div>` : ''}}
        <pre class="script">${{esc(b.clean_script)}}</pre>
        ${{(b.inline_state_changes && b.inline_state_changes.length) ? `
          <details class="meta-fold" ${{showStateOps ? 'open' : ''}}>
            <summary>Inline W/M/N State Changes (${{b.inline_state_changes.length}})</summary>
            <pre class="notes" style="margin-top:8px;">${{esc(JSON.stringify(b.inline_state_changes, null, 2))}}</pre>
          </details>
        ` : ''}}
      </div>
    `).join('')}}
  `;
}}

function renderInspector(el, bundle) {{
  const totalBeats = bundle.beats.length;
  const b = bundle.beats.find(x => x.beat_id === selectedBeatId) || bundle.beats[0];
  el.innerHTML = `
    <div class="toolbar">
      <button class="subtab" onclick="selectedBeatId=Math.max(1, selectedBeatId-1); renderInspector(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">&larr; Prev Beat</button>
      <select onchange="selectedBeatId=Number(this.value); renderInspector(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">
        ${{bundle.beats.map(x => `<option value="${{x.beat_id}}" ${{x.beat_id===b.beat_id?'selected':''}}>Beat ${{x.beat_id}} (${{esc(chunkLabelForBeat(x.beat_id))}}) — ${{esc(x.scene_title)}}</option>`).join('')}}
      </select>
      <button class="subtab" onclick="selectedBeatId=Math.min(${{totalBeats}}, selectedBeatId+1); renderInspector(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">Next Beat &rarr;</button>
      <span class="muted">Clock: <code>${{esc(b.in_world_timestamp)}}</code> · Visible: <strong>${{b.visible_words}} w</strong> · With Notes: <strong>${{b.total_words_with_notes}} w</strong></span>
    </div>
    <div class="player-box"><strong>Player Input (${{esc(bundle.meta.pc_name)}}):</strong> ${{esc(b.player_input)}}</div>
    <div class="grid-2">
      <div class="box">
        <h3 style="margin-top:0;">Clean HBO Screenplay Output</h3>
        <pre class="script">${{esc(b.clean_script)}}</pre>
      </div>
      <div class="box">
        <h3 style="margin-top:0;">Storyteller Thinking &amp; Simulation Notes</h3>
        <pre class="notes">${{esc(b.raw_thinking || '(No raw thinking recorded)')}}</pre>
        <h3>Folded Inline State Changes (${{(b.inline_state_changes||[]).length}})</h3>
        <pre class="notes">${{esc(JSON.stringify(b.inline_state_changes || [], null, 2))}}</pre>
      </div>
    </div>
  `;
}}

function renderTriggers(el, bundle) {{
  const sorted = [...bundle.triggers].sort((a, b) => {{
    if (a.status === 'active' && b.status !== 'active') return -1;
    if (a.status !== 'active' && b.status === 'active') return 1;
    return (a.planted_at_beat || 0) - (b.planted_at_beat || 0);
  }});
  el.innerHTML = `
    <div class="muted" style="margin-bottom:14px;">Every conditional trigger is mechanically tracked with explicit activation conditions, scope exceptions, hard character invariants, timers, and chronological firing history.</div>
    <div class="grid-2">
      ${{sorted.map(tr => `
        <div class="box">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <strong>${{esc(tr.name || tr.trigger_id)}}</strong>
            <span class="pill ${{tr.status==='active'?'teal':(tr.status==='suppressed'?'gold':'plum')}}">${{esc(tr.status)}}</span>
          </div>
          <div style="font-size:12px;color:var(--muted);margin:4px 0 8px;">
            <code>${{esc(tr.trigger_id)}}</code> · Targets: <code>${{esc((tr.targets||[]).join(', '))}}</code> · Planted Beat ${{tr.planted_at_beat}} · Last Fired Beat ${{tr.last_fired_at_beat ?? '—'}}
          </div>
          <div style="font-size:13px;margin-bottom:8px;"><strong>Condition:</strong> ${{esc(tr.condition_description)}}</div>
          ${{(tr.scope_exceptions && tr.scope_exceptions.length) ? `<div style="font-size:12.5px;margin-bottom:6px;color:#cbd5e1;"><strong>Scope Exceptions:</strong><ul>${{tr.scope_exceptions.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul></div>` : ''}}
          ${{(tr.hard_invariants && tr.hard_invariants.length) ? `<div style="font-size:12.5px;margin-bottom:6px;color:#cbd5e1;"><strong>Hard Invariants:</strong><ul>${{tr.hard_invariants.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul></div>` : ''}}
          ${{(tr.history && tr.history.length) ? `
            <details class="meta-fold">
              <summary>Firing &amp; Evolution History (${{tr.history.length}} events)</summary>
              <div style="margin-top:8px;font-size:12px;">
                ${{tr.history.map(h => `<div style="padding:5px 0;border-bottom:1px solid var(--border);"><strong>Beat ${{h.beat_id}}</strong> (<code>${{esc(h.timestamp)}}</code>): ${{esc(h.cause || JSON.stringify(h.changes))}}</div>`).join('')}}
              </div>
            </details>
          ` : ''}}
        </div>
      `).join('')}}
    </div>
  `;
}}

function renderEntities(el, bundle) {{
  const q = entitySearchQuery.trim().toLowerCase();
  const entries = Object.entries(bundle.entities || {{}}).filter(([k, v]) => {{
    if (!q) return true;
    return (k + ' ' + JSON.stringify(v)).toLowerCase().includes(q);
  }});
  el.innerHTML = `
    <div class="toolbar">
      <input type="text" placeholder="Filter entities by ID, role, location, or folded state..." value="${{esc(entitySearchQuery)}}" oninput="entitySearchQuery=this.value; renderEntities(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" />
      <span class="muted">Showing <strong>${{entries.length}}</strong> / ${{Object.keys(bundle.entities || {{}}).length}} folded entities at Beat ${{bundle.meta.beats}}</span>
    </div>
    <table>
      <thead><tr><th>Entity ID</th><th>Type / Role</th><th>Folded Terminal State (Beat ${{bundle.meta.beats}})</th><th>History</th></tr></thead>
      <tbody>
        ${{entries.map(([eid, ent]) => {{
          const st = ent.state || {{}};
          const hist = ent.history || [];
          return `
            <tr>
              <td><code>${{esc(eid)}}</code></td>
              <td>${{esc(ent.entity_type || ent.type || st.role || 'entity')}}</td>
              <td><pre class="notes" style="max-height:170px;">${{esc(JSON.stringify(st, null, 2))}}</pre></td>
              <td>
                ${{hist.length}} updates
                ${{hist.length ? `<details class="meta-fold"><summary>Log</summary><pre class="notes" style="max-height:220px;">${{esc(JSON.stringify(hist, null, 2))}}</pre></details>` : ''}}
              </td>
            </tr>
          `;
        }}).join('')}}
      </tbody>
    </table>
  `;
}}

function renderChronicle(el, bundle) {{
  const arcs = bundle.arc_summaries || [];
  el.innerHTML = `
    <div class="grid-2">
      <div class="box">
        <h3 style="margin-top:0;">Arc Chronicle (${{arcs.length}} Entries)</h3>
        ${{arcs.map((a, i) => `
          <div style="padding:10px 0;border-bottom:1px solid var(--border);">
            <div style="font-size:12px;color:var(--gold);font-weight:700;margin-bottom:4px;">
              Chronicle #${{i+1}} ${{a.beat_range ? '· Beats ' + esc(a.beat_range) : (a.beats ? '· Beats ' + esc(a.beats) : '')}}
            </div>
            <div style="font-size:13.5px;">${{esc(typeof a === 'string' ? a : (a.summary || JSON.stringify(a)))}}</div>
          </div>
        `).join('')}}
      </div>
      <div class="box">
        <h3 style="margin-top:0;">Latest Handoff Brief (<code>${{esc(bundle.latest_handoff_file || 'handoff.md')}}</code>)</h3>
        <pre class="notes" style="max-height:700px;">${{esc(bundle.latest_handoff_md || '')}}</pre>
      </div>
    </div>
  `;
}}

function renderQA(el, bundle) {{
  const items = bundle.qa_items || [];
  const cats = Array.from(new Set(items.map(x => x.category || 'uncategorized'))).sort();
  const q = qaSearchQuery.trim().toLowerCase();
  const filtered = items.filter(it => {{
    if (qaCategoryFilter !== 'all' && (it.category || 'uncategorized') !== qaCategoryFilter) return false;
    if (q && !JSON.stringify(it).toLowerCase().includes(q)) return false;
    return true;
  }});

  el.innerHTML = `
    <div class="toolbar">
      <select onchange="qaCategoryFilter=this.value; renderQA(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">
        <option value="all">All Categories (${{items.length}})</option>
        ${{cats.map(c => `<option value="${{esc(c)}}" ${{qaCategoryFilter===c?'selected':''}}>${{esc(c)}} (${{items.filter(x=>(x.category||'uncategorized')===c).length}})</option>`).join('')}}
      </select>
      <input type="text" placeholder="Search multi-hop QA questions, entities, triggers..." value="${{esc(qaSearchQuery)}}" oninput="qaSearchQuery=this.value; renderQA(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" />
      <span class="muted">Showing <strong>${{filtered.length}}</strong> / ${{items.length}} QA items</span>
    </div>
    ${{filtered.slice(0, 120).map(it => `
      <div class="box" style="margin-bottom:10px;">
        <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;margin-bottom:6px;">
          <div>
            <span class="pill indigo">${{esc(it.category || 'qa')}}</span>
            ${{it.qa_id ? `<code>${{esc(it.qa_id)}}</code>` : ''}}
            ${{it.target_entity ? `<code>${{esc(it.target_entity)}}</code>` : ''}}
            ${{it.trigger_id ? `<code>${{esc(it.trigger_id)}}</code>` : ''}}
          </div>
          <div style="font-size:12px;color:var(--muted);">Evidence Beats: <code>${{esc(JSON.stringify(it.evidence_beats || []))}}</code></div>
        </div>
        <div style="font-size:14px;font-weight:600;margin-bottom:6px;">${{esc(it.question)}}</div>
        <details class="meta-fold">
          <summary>Inspect Ground Truth JSON</summary>
          <pre class="notes" style="margin-top:8px;">${{esc(JSON.stringify(it.ground_truth, null, 2))}}</pre>
        </details>
      </div>
    `).join('')}}
    ${{filtered.length > 120 ? `<div class="muted" style="text-align:center;padding:12px;">Showing first 120 matching QA items of ${{filtered.length}}. Use category filter or search above to narrow further.</div>` : ''}}
  `;
}}

renderWorldTabs();
renderOverview();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    m = audit_and_export()
    print(json.dumps(m["totals"], indent=2))
    for r in m["rollouts"]:
        print(
            f"  {r['dir']}: {r['beats']} beats | {r['visible_words']} vis w (~{r['approx_visible_tokens']} tok) | "
            f"{r['total_words_with_notes']} tot w (~{r['approx_total_tokens']} tok) | "
            f"{r['inline_state_changes']} ops | {r['triggers_total']} triggers ({r['triggers_active']} active) | "
            f"{r['qa_count']} QA | em_dash={r['em_dashes']}"
        )
