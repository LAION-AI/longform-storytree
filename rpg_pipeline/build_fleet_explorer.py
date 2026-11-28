#!/usr/bin/env python3
"""
Cross-audit all 5 long-form Text-RPG Rollouts (Season 1, 64 beats each = 320 beats)
and build modular JSON data bundles + interactive Fleet Explorer for GitHub Pages.
"""

from __future__ import annotations

import json
import pathlib
import sys
from typing import Any, Dict, List

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.state_engine import RPGStateEngine  # noqa: E402

ROLLOUTS_DIR = REPO_ROOT / "rpg_rollouts"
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
]


def audit_and_export() -> Dict[str, Any]:
    DOCS_DATA_DIR.mkdir(parents=True, exist_ok=True)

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
        "triggers_active_s2": 0,
        "triggers_expired_s1": 0,
        "entities_total": 0,
        "qa_items": 0,
        "parse_errors": 0,
        "em_dashes": 0,
    }

    for meta in SCENARIO_META:
        sdir = ROLLOUTS_DIR / meta["dir"]
        eng = RPGStateEngine.load_checkpoint(sdir)
        assert eng.beat_count == 64, f"{meta['dir']} expected 64 beats, got {eng.beat_count}"

        ws = json.loads((sdir / "world_state.json").read_text(encoding="utf-8"))
        beats = [
            json.loads(line)
            for line in (sdir / "beats.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(beats) == 64, f"{meta['dir']} beats.jsonl count={len(beats)}"

        qa_items = [
            json.loads(line)
            for line in (sdir / "benchmark_qa.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        fountain_text = (sdir / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
        handoff_md = (sdir / "chunk_07_handoff.md").read_text(encoding="utf-8")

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
        expired_t = sum(1 for t in triggers_list if t.get("status") != "active")
        entities_dict = ws.get("entities", {})
        arc_summaries = ws.get("arc_summaries", [])
        fountain_words = len(fountain_text.split())

        summary_entry = {
            "dir": meta["dir"],
            "short_label": meta["short_label"],
            "scenario_id": ws.get("scenario_id", meta["dir"]),
            "title": ws.get("title", meta["short_label"]),
            "pc_id": ws.get("pc_id", ""),
            "pc_name": ws.get("pc_name", ""),
            "setting": meta["setting"],
            "subgenre": meta["subgenre"],
            "tagline": meta["tagline"],
            "beats": len(beats),
            "clock_start": beats[0]["in_world_timestamp"],
            "clock_end": ws.get("clock_iso", beats[-1]["in_world_timestamp"]),
            "visible_words": vis_words,
            "approx_visible_tokens": int(round(vis_words * 1.33)),
            "fountain_words": fountain_words,
            "total_words_with_notes": total_notes_words,
            "approx_total_tokens": int(round(total_notes_words * 1.33)),
            "inline_state_changes": inline_ops,
            "triggers_total": len(triggers_list),
            "triggers_active_s2": active_t,
            "triggers_expired_s1": expired_t,
            "entities_count": len(entities_dict),
            "arc_summaries_count": len(arc_summaries),
            "qa_count": len(qa_items),
            "parse_errors": parse_errors,
            "em_dashes": em_dashes,
            "data_file": f"data/rpg_rollouts/{meta['dir']}.json",
        }
        fleet_rollouts.append(summary_entry)

        # Write per-world modular JSON bundle for instant on-demand loading
        world_bundle = {
            "meta": summary_entry,
            "arc_summaries": arc_summaries,
            "triggers": triggers_list,
            "entities": entities_dict,
            "rolling_lexicon_counts": ws.get("rolling_lexicon_counts", {}),
            "chunk_07_handoff_md": handoff_md,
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
        totals["triggers_active_s2"] += active_t
        totals["triggers_expired_s1"] += expired_t
        totals["entities_total"] += len(entities_dict)
        totals["qa_items"] += len(qa_items)
        totals["parse_errors"] += parse_errors
        totals["em_dashes"] += em_dashes

    totals["approx_visible_tokens"] = int(round(totals["visible_words"] * 1.33))
    totals["approx_total_tokens"] = int(round(totals["total_words_with_notes"] * 1.33))

    manifest = {
        "schema_version": "rpg-fleet-manifest-2.0",
        "persona": "intellectual_mind_control_fan",
        "season": "Season 1 Complete (Chunks 1-6 · 64 Beats/World)",
        "intimacy_policy": "Strictly consenting adults (23+); zero minors, zero disabled characters, zero graphic pornography; 50% non-graphic soft-erotic sensual subtext / 50% crisp HBO fade-to-black.",
        "validation_summary": "320/320 beats verified at 0 errors, 0 warnings, 0 parse errors, 0 em-dashes.",
        "totals": totals,
        "rollouts": fleet_rollouts,
    }

    manifest_json = json.dumps(manifest, indent=2, ensure_ascii=False)
    (DOCS_DATA_DIR / "fleet_manifest.json").write_text(manifest_json, encoding="utf-8")
    (ROLLOUTS_DIR / "fleet_manifest.json").write_text(manifest_json, encoding="utf-8")

    # Write interactive HTML explorer to docs/rpg-rollouts.html and rpg_rollouts/ROLLOUT_EXPLORER.html
    html = build_explorer_html(manifest)
    (DOCS_DIR / "rpg-rollouts.html").write_text(html, encoding="utf-8")

    local_html = html.replace(
        "const DATA_BASE = 'data/rpg_rollouts/';",
        "const DATA_BASE = '../docs/data/rpg_rollouts/';",
    )
    (ROLLOUTS_DIR / "ROLLOUT_EXPLORER.html").write_text(local_html, encoding="utf-8")

    return manifest


def build_explorer_html(manifest: Dict[str, Any]) -> str:
    t = manifest["totals"]
    inline_manifest = json.dumps(manifest, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Long-Form Text-RPG Fleet Explorer — 5 Season-1 Worlds · 320 Verified HBO Beats</title>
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
    line-height: 1.6;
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
  .brand h1 {{
    margin: 0 0 4px;
    font-size: 21px;
    letter-spacing: -0.015em;
  }}
  .brand .sub {{
    color: var(--muted);
    font-size: 13px;
    max-width: 900px;
  }}
  .nav-links {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
  }}
  .badge {{
    font-size: 12px;
    font-weight: 600;
    padding: 5px 11px;
    border-radius: 999px;
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.18);
    color: #f8fafc;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }}
  .badge:hover {{ background: rgba(255,255,255,0.16); }}
  .badge.ok {{ background: rgba(16,185,129,0.18); border-color: rgba(52,211,153,0.45); color: #a7f3d0; }}
  .badge.dark {{ background: rgba(139,30,45,0.42); border-color: rgba(244,114,182,0.45); }}

  .kpis {{
    display: flex;
    flex-wrap: wrap;
    gap: 9px;
    margin-top: 14px;
  }}
  .kpi {{
    background: rgba(255,255,255,0.05);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 7px 13px;
    font-size: 12.5px;
    color: var(--muted);
  }}
  .kpi strong {{ color: var(--gold); font-size: 14.5px; margin-right: 4px; }}

  .world-tabs {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    padding: 12px 26px;
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 30;
  }}
  .world-tab {{
    border: 1px solid var(--border);
    background: var(--surface2);
    color: var(--ink);
    padding: 8px 14px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 13px;
    font-weight: 600;
    transition: all 0.14s;
  }}
  .world-tab:hover {{ border-color: var(--indigo); }}
  .world-tab.active {{
    background: var(--crimson);
    border-color: var(--crimson);
    color: #fff;
  }}

  main {{
    max-width: 1320px;
    margin: 22px auto 80px;
    padding: 0 24px;
  }}
  .panel {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 22px 26px;
    margin-bottom: 18px;
  }}
  .panel h2 {{ margin: 0 0 6px; font-size: 21px; }}
  .panel h3 {{ margin: 18px 0 10px; font-size: 15.5px; color: #f6e7c8; border-bottom: 1px solid var(--border); padding-bottom: 5px; }}
  .muted {{ color: var(--muted); font-size: 13.5px; }}

  .subtabs {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 16px 0 18px;
  }}
  .subtab {{
    border: 1px solid var(--border);
    background: var(--bg);
    color: var(--muted);
    padding: 7px 13px;
    border-radius: 7px;
    cursor: pointer;
    font-size: 12.5px;
    font-weight: 600;
  }}
  .subtab:hover {{ color: var(--ink); border-color: #46537a; }}
  .subtab.active {{ background: #263663; color: #fff; border-color: #5474cc; }}

  .toolbar {{
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
    margin-bottom: 16px;
    padding: 12px 14px;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 9px;
  }}
  .toolbar input[type="text"], .toolbar select {{
    background: var(--bg);
    color: var(--ink);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 7px 10px;
    font-size: 13px;
  }}
  .toolbar input[type="text"] {{ min-width: 240px; flex: 1; }}
  .toolbar label {{ font-size: 12.5px; color: var(--muted); display: inline-flex; align-items: center; gap: 6px; cursor: pointer; }}

  .pill {{
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 999px;
    margin: 0 5px 5px 0;
    text-transform: uppercase;
    letter-spacing: 0.03em;
  }}
  .pill.teal {{ background: var(--teal-soft); color: var(--teal); border: 1px solid rgba(45,212,191,0.35); }}
  .pill.gold {{ background: var(--gold-soft); color: var(--gold); border: 1px solid rgba(245,158,11,0.35); }}
  .pill.crimson {{ background: var(--crimson-soft); color: #ff8599; border: 1px solid rgba(217,70,96,0.4); }}
  .pill.indigo {{ background: var(--indigo-soft); color: var(--indigo); border: 1px solid rgba(122,162,255,0.35); }}
  .pill.plum {{ background: var(--plum-soft); color: var(--plum); border: 1px solid rgba(192,132,252,0.35); }}

  .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }}
  .box {{
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 14px 16px;
  }}

  .beat-card {{
    background: #10121a;
    border: 1px solid #282d3e;
    border-radius: 10px;
    padding: 18px 22px;
    margin-bottom: 16px;
  }}
  .beat-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    border-bottom: 1px solid #24293a;
    padding-bottom: 10px;
    margin-bottom: 12px;
  }}
  .beat-title {{ font-size: 15px; font-weight: 700; color: #f8d49a; }}
  .player-box {{
    background: rgba(122, 162, 255, 0.08);
    border-left: 3px solid var(--indigo);
    padding: 10px 14px;
    border-radius: 0 7px 7px 0;
    font-size: 13px;
    color: #d6e2ff;
    margin-bottom: 12px;
  }}
  pre.script {{
    margin: 0;
    white-space: pre-wrap;
    font-family: "Courier Prime", "Courier New", Courier, monospace;
    font-size: 13.7px;
    line-height: 1.58;
    color: #efe8dc;
  }}
  pre.notes {{
    margin: 0;
    white-space: pre-wrap;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 12.3px;
    line-height: 1.5;
    color: #cfd8ea;
    background: #0d1018;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px;
    max-height: 540px;
    overflow-y: auto;
  }}
  details.meta-fold {{
    margin-top: 12px;
    background: #151926;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 12px;
  }}
  details.meta-fold summary {{
    cursor: pointer;
    font-size: 12.5px;
    font-weight: 600;
    color: var(--teal);
  }}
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
      <h1>Long-Form Text-RPG Fleet Explorer — <code>intellectual_mind_control_fan</code> (Season 1 · 320 Beats)</h1>
      <div class="sub">5 parallel HBO-grade adult text-RPG worlds · deterministic W/M/N state-folding · complex conditional triggers &amp; multi-hop QA · 50% non-graphic soft-erotic subtext / 50% crisp fade-to-black · Season 2 launchpads ready</div>
    </div>
    <div class="nav-links">
      <span class="badge ok">320/320 Beats · 0 Errors · 0 Em-Dashes</span>
      <a class="badge" href="index.html">StoryTree Standard Cut</a>
      <a class="badge dark" href="dark-edition.html">Nocturne Cut (18+)</a>
      <a class="badge" href="GUIDE.html">Architecture Guide</a>
      <a class="badge" href="https://github.com/LAION-AI/longform-storytree" target="_blank">GitHub</a>
    </div>
  </div>
  <div class="kpis">
    <div class="kpi"><strong>{t["worlds"]}</strong> Distinct Worlds</div>
    <div class="kpi"><strong>{t["beats"]}</strong> Validated Beats (64/World)</div>
    <div class="kpi"><strong>{t["visible_words"]:,}</strong> Visible Words (~{t["approx_visible_tokens"]:,} tok)</div>
    <div class="kpi"><strong>{t["total_words_with_notes"]:,}</strong> Total Words w/ Notes (~{t["approx_total_tokens"]:,} tok)</div>
    <div class="kpi"><strong>{t["inline_state_changes"]:,}</strong> Inline W/M/N Ops</div>
    <div class="kpi"><strong>{t["triggers_total"]}</strong> Conditional Triggers ({t["triggers_active_s2"]} S2 Live)</div>
    <div class="kpi"><strong>{t["qa_items"]:,}</strong> Benchmark QA Items</div>
  </div>
</header>

<div class="world-tabs" id="world-tabs"></div>
<main id="stage"><div class="loading">Loading Season 1 fleet manifest...</div></main>

<script>
const MANIFEST = {inline_manifest};
const DATA_BASE = 'data/rpg_rollouts/';
const CACHE = {{}};
let activeWorldIdx = 0;
let activeSubtab = 'screenplay';
let chunkFilter = 'all';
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

function chunkForBeat(id) {{
  if (id <= 8) return 1;
  if (id <= 16) return 2;
  if (id <= 28) return 3;
  if (id <= 40) return 4;
  if (id <= 52) return 5;
  return 6;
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
  el.innerHTML = MANIFEST.rollouts.map((r, idx) => `
    <button class="world-tab ${{idx === activeWorldIdx ? 'active' : ''}}" onclick="selectWorld(${{idx}})">
      ${{esc(r.short_label)}} · ${{r.beats}} Beats
    </button>
  `).join('');
}}

async function selectWorld(idx) {{
  activeWorldIdx = idx;
  selectedBeatId = 1;
  chunkFilter = 'all';
  searchQuery = '';
  qaCategoryFilter = 'all';
  qaSearchQuery = '';
  entitySearchQuery = '';
  renderWorldTabs();
  const meta = MANIFEST.rollouts[idx];
  const stage = document.getElementById('stage');
  stage.innerHTML = `<div class="panel"><div class="loading">Loading <strong>${{esc(meta.title)}}</strong> (64 beats, ${{meta.qa_count}} QA items)...</div></div>`;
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
  const headerHtml = `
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
          <div><strong>Ops:</strong> ${{m.inline_state_changes}} · <strong>Triggers:</strong> ${{m.triggers_total}} (${{m.triggers_active_s2}} S2 live, ${{m.triggers_expired_s1}} retired) · <strong>Entities:</strong> ${{m.entities_count}} · <strong>QA:</strong> ${{m.qa_count}}</div>
        </div>
      </div>

      <div class="subtabs">
        <button class="subtab ${{activeSubtab==='screenplay'?'active':''}}" onclick="setSubtab('screenplay')">1. Full Season 1 Screenplay (64 Beats)</button>
        <button class="subtab ${{activeSubtab==='inspector'?'active':''}}" onclick="setSubtab('inspector')">2. Beat &amp; Thinking Inspector</button>
        <button class="subtab ${{activeSubtab==='triggers'?'active':''}}" onclick="setSubtab('triggers')">3. Conditional Triggers (${{m.triggers_total}})</button>
        <button class="subtab ${{activeSubtab==='entities'?'active':''}}" onclick="setSubtab('entities')">4. Folded Entities (${{m.entities_count}})</button>
        <button class="subtab ${{activeSubtab==='chronicle'?'active':''}}" onclick="setSubtab('chronicle')">5. Chronicle &amp; Season 2 Handoff</button>
        <button class="subtab ${{activeSubtab==='qa'?'active':''}}" onclick="setSubtab('qa')">6. Benchmark QA Pack (${{m.qa_count}})</button>
      </div>
      <div id="substage"></div>
    </div>
  `;
  stage.innerHTML = headerHtml;
  const sub = document.getElementById('substage');

  if (activeSubtab === 'screenplay') renderScreenplay(sub, bundle);
  else if (activeSubtab === 'inspector') renderInspector(sub, bundle);
  else if (activeSubtab === 'triggers') renderTriggers(sub, bundle);
  else if (activeSubtab === 'entities') renderEntities(sub, bundle);
  else if (activeSubtab === 'chronicle') renderChronicle(sub, bundle);
  else if (activeSubtab === 'qa') renderQA(sub, bundle);
}}

function renderScreenplay(el, bundle) {{
  const q = searchQuery.trim().toLowerCase();
  const filtered = bundle.beats.filter(b => {{
    if (chunkFilter !== 'all' && String(chunkForBeat(b.beat_id)) !== chunkFilter) return false;
    if (q) {{
      const hay = (b.scene_title + ' ' + b.player_input + ' ' + b.clean_script).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  el.innerHTML = `
    <div class="toolbar">
      <select onchange="chunkFilter=this.value; renderStage(CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">
        <option value="all" ${{chunkFilter==='all'?'selected':''}}>All 64 Beats (Season 1)</option>
        <option value="1" ${{chunkFilter==='1'?'selected':''}}>Chunk 1 · Beats 1–8 (Act I Setup)</option>
        <option value="2" ${{chunkFilter==='2'?'selected':''}}>Chunk 2 · Beats 9–16 (Act I Turn)</option>
        <option value="3" ${{chunkFilter==='3'?'selected':''}}>Chunk 3 · Beats 17–28 (Act II Escalation)</option>
        <option value="4" ${{chunkFilter==='4'?'selected':''}}>Chunk 4 · Beats 29–40 (Act II Reversal)</option>
        <option value="5" ${{chunkFilter==='5'?'selected':''}}>Chunk 5 · Beats 41–52 (Act III Crisis)</option>
        <option value="6" ${{chunkFilter==='6'?'selected':''}}>Chunk 6 · Beats 53–64 (Season 1 Finale)</option>
      </select>
      <input type="text" placeholder="Search dialogue, characters, cues, or scenes..." value="${{esc(searchQuery)}}" oninput="searchQuery=this.value; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" />
      <label><input type="checkbox" ${{showPlayerMoves?'checked':''}} onchange="showPlayerMoves=this.checked; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" /> Show Player Moves</label>
      <label><input type="checkbox" ${{showStateOps?'checked':''}} onchange="showStateOps=this.checked; renderScreenplay(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);" /> Expand W/M/N Ops</label>
      <span class="muted">Showing <strong>${{filtered.length}}</strong> / 64 beats</span>
    </div>
    ${{filtered.map(b => `
      <div class="beat-card">
        <div class="beat-head">
          <div class="beat-title">BEAT ${{b.beat_id}} — ${{esc(b.scene_title)}}</div>
          <div style="font-size:12px;color:var(--muted);">
            <span class="pill plum">Chunk ${{chunkForBeat(b.beat_id)}}</span>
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
  const b = bundle.beats.find(x => x.beat_id === selectedBeatId) || bundle.beats[0];
  el.innerHTML = `
    <div class="toolbar">
      <button class="subtab" onclick="selectedBeatId=Math.max(1, selectedBeatId-1); renderInspector(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">&larr; Prev Beat</button>
      <select onchange="selectedBeatId=Number(this.value); renderInspector(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">
        ${{bundle.beats.map(x => `<option value="${{x.beat_id}}" ${{x.beat_id===b.beat_id?'selected':''}}>Beat ${{x.beat_id}} (Chunk ${{chunkForBeat(x.beat_id)}}) — ${{esc(x.scene_title)}}</option>`).join('')}}
      </select>
      <button class="subtab" onclick="selectedBeatId=Math.min(64, selectedBeatId+1); renderInspector(document.getElementById('substage'), CACHE[MANIFEST.rollouts[activeWorldIdx].dir]);">Next Beat &rarr;</button>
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
    <div class="muted" style="margin-bottom:14px;">Every conditional trigger is mechanically tracked with explicit activation conditions, scope exceptions, hard character invariants, timers, and chronological firing history. Active triggers at Beat 64 represent enduring world rules or live Season 2 hooks.</div>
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
      <span class="muted">Showing <strong>${{entries.length}}</strong> / ${{Object.keys(bundle.entities || {{}}).length}} folded entities at Beat 64</span>
    </div>
    <table>
      <thead><tr><th>Entity ID</th><th>Type / Role</th><th>Folded Terminal State (Beat 64)</th><th>History</th></tr></thead>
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
        <h3 style="margin-top:0;">Season 1 Arc Chronicle (${{arcs.length}} Entries)</h3>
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
        <h3 style="margin-top:0;">Season 2 Launchpad Handoff (<code>chunk_07_handoff.md</code>)</h3>
        <pre class="notes" style="max-height:700px;">${{esc(bundle.chunk_07_handoff_md || '')}}</pre>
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
selectWorld(0);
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
            f"{r['inline_state_changes']} ops | {r['triggers_total']} triggers ({r['triggers_active_s2']} S2) | "
            f"{r['qa_count']} QA | em_dash={r['em_dashes']}"
        )
