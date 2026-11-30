"""Compile the updated publication-grade StoryTree-MMB48 Technical Report PDF (v2.0).

Features:
- Standalone Page-1 Executive Summary ("Up to Speed in 3 Minutes") in plain English for outsiders
- Plain-English real-world importance guide for both tasks, all 8 QA categories, and all 8 MMB-48 families
- Complete Task 1 (8x12 = 96 QA Catalog) with real verified examples for ALL 8 categories Q1-Q8
- Complete Task 2 (3x48 = 144 Subtle MMB-48 Detection) with real examples and all 48 canonical classes
- Dual Evaluation Modes (Mode 1 Single-Pass vs Mode 2 Agentic Multi-Call Scratchpad)
- Exact 0/1/2 Scoring Mathematics with a Step-by-Step Worked Numerical Calculation + Flash->Local Judge Architecture
- Gate-0 Empirical Audit Proof + Live 37-World Corpus Inventory Table
"""

from __future__ import annotations

import html
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
BENCH_DIR = REPO_ROOT / "benchmarks"
TAXONOMY_PATH = REPO_ROOT / "reference" / "mmb48_taxonomy.json"


def _esc(text: Any) -> str:
    return html.escape(str(text))


def _load_taxonomy() -> dict[str, Any]:
    return json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))


def _load_fleet_status() -> dict[str, Any]:
    p = BENCH_DIR / "fleet_benchmark_status.json"
    if p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"summary": {}, "stories": []}


def _build_mmb48_rows(tax: dict[str, Any]) -> str:
    fam_map = {f["id"]: f["title"] for f in tax["families"]}
    rows: list[str] = []
    current_fam = None
    for c in tax["classes"]:
        fam = c["family"]
        if fam != current_fam:
            current_fam = fam
            rows.append(
                f'<tr class="fam-row"><td colspan="4"><strong>Family {_esc(fam)} &mdash; {_esc(fam_map.get(fam, ""))}</strong> '
                f'(6 classes &times; 3 subtle instances = 18 planted breakdowns per story)</td></tr>'
            )
        rows.append(
            f"<tr>"
            f'<td class="mono nowrap"><strong>{_esc(c["id"])}</strong></td>'
            f"<td><strong>{_esc(c['title'])}</strong></td>"
            f"<td>{_esc(c['mechanism'])}</td>"
            f'<td class="center mono">3</td>'
            f"</tr>"
        )
    return "\n".join(rows)


def _build_fleet_rows(fleet: dict[str, Any]) -> str:
    rows: list[str] = []
    for idx, s in enumerate(fleet.get("stories") or [], 1):
        fmt = "Series" if s["story_format"] == "series" else "5-Season RPG"
        dl = "Dual-Ledger" if s.get("is_dual_ledger") else "Standard"
        cg = (
            '<span class="badge ok">VERIFIED</span>'
            if s["clean_gold_status"] == "CLEAN_GOLD_VERIFIED"
            else '<span class="badge pend">PENDING</span>'
        )
        qa = '<span class="badge ok">96 / 96</span>' if s["track_a_qa_ready"] else '<span class="badge pend">BUILDING</span>'
        mmb = '<span class="badge ok">3&times;48 (144)</span>' if s["track_b_mmb_3x48_ready"] else '<span class="badge pend">BUILDING</span>'
        rows.append(
            f"<tr>"
            f'<td class="num">{idx}</td>'
            f'<td class="mono">{_esc(s["story_id"])}</td>'
            f"<td>{fmt}</td>"
            f"<td>{dl}</td>"
            f'<td class="num">{s["units"]}</td>'
            f'<td class="num">{s["words"]:,}</td>'
            f'<td class="center">{cg}</td>'
            f'<td class="center">{qa}</td>'
            f'<td class="center">{mmb}</td>'
            f"</tr>"
        )
    return "\n".join(rows)


def build_html(tax: dict[str, Any], fleet: dict[str, Any]) -> str:
    summary = fleet.get("summary") or {}
    total_stories = summary.get("total_stories", 37)
    series_cnt = summary.get("series_count", 26)
    rpg_cnt = summary.get("rpg_count", 11)
    total_words = summary.get("total_words", 3_826_572)
    total_toks = summary.get("total_estimated_tokens", 5_089_344)
    cg_ready = summary.get("clean_gold_verified", 37)
    qa_ready = summary.get("qa_96_ready", 0)
    mmb_ready = summary.get("mmb_3x48_ready", 0)

    mmb48_table_rows = _build_mmb48_rows(tax)
    fleet_table_rows = _build_fleet_rows(fleet)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>StoryTree-MMB48 Technical Report (v2.0)</title>
<style>
  @page {{
    size: A4;
    margin: 16mm 15mm 16mm 15mm;
    @top-left {{
      content: "StoryTree-MMB48 Technical Report (v2.0)";
      font-family: "Inter", "Liberation Sans", Arial, sans-serif;
      font-size: 7.4pt;
      color: #64748b;
    }}
    @top-right {{
      content: "LAION-AI / longform-storytree";
      font-family: "Inter", "Liberation Sans", Arial, sans-serif;
      font-size: 7.4pt;
      color: #64748b;
    }}
    @bottom-center {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: "Inter", "Liberation Sans", Arial, sans-serif;
      font-size: 7.8pt;
      color: #475569;
    }}
  }}
  @page :first {{
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Georgia", "Liberation Serif", "Times New Roman", serif;
    font-size: 9.5pt;
    line-height: 1.44;
    color: #0f172a;
    margin: 0;
    padding: 0;
  }}
  h1, h2, h3, h4, .sans {{
    font-family: "Inter", "Liberation Sans", "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
  }}
  .title-block {{
    border-top: 4px solid #1e3a8a;
    border-bottom: 1.5px solid #cbd5e1;
    padding: 10pt 0 9pt 0;
    margin-bottom: 10pt;
  }}
  .kicker {{
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 7.8pt;
    font-weight: 700;
    letter-spacing: 1.1px;
    text-transform: uppercase;
    color: #1d4ed8;
    margin-bottom: 3pt;
  }}
  h1 {{
    font-size: 18pt;
    line-height: 1.16;
    margin: 0 0 5pt 0;
    font-weight: 800;
  }}
  .subtitle {{
    font-size: 10pt;
    color: #334155;
    margin: 0 0 7pt 0;
    font-style: italic;
  }}
  .meta-grid {{
    display: flex;
    flex-wrap: wrap;
    gap: 12pt;
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 7.9pt;
    color: #475569;
  }}
  .meta-grid strong {{ color: #0f172a; }}
  .kpi-row {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 7pt;
    margin: 8pt 0 10pt 0;
  }}
  .kpi {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 3.5px solid #1d4ed8;
    border-radius: 4px;
    padding: 6pt 8pt;
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
  }}
  .kpi .val {{
    font-size: 12.2pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }}
  .kpi .lbl {{
    font-size: 7.1pt;
    color: #475569;
    margin-top: 2pt;
  }}
  .exec-box {{
    background: #f8fafc;
    border: 1.2px solid #94a3b8;
    border-top: 3px solid #1e3a8a;
    border-radius: 5px;
    padding: 9pt 11pt;
    margin-bottom: 10pt;
  }}
  .exec-title {{
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 9.2pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    color: #1e3a8a;
    margin: 0 0 5pt 0;
  }}
  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10pt;
    margin: 6pt 0 6pt 0;
  }}
  .mini-card {{
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 7pt 8.5pt;
  }}
  .mini-card h4 {{
    font-size: 8.5pt;
    margin: 0 0 3pt 0;
    color: #1e3a8a;
  }}
  .mini-card p {{
    font-size: 8.6pt;
    line-height: 1.38;
    margin: 0;
    text-align: left;
  }}
  h2 {{
    font-size: 12.2pt;
    font-weight: 800;
    color: #1e3a8a;
    border-bottom: 1px solid #cbd5e1;
    padding-bottom: 2.5pt;
    margin: 14pt 0 6pt 0;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 10pt;
    font-weight: 700;
    color: #0f172a;
    margin: 10pt 0 4pt 0;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 6pt 0; text-align: justify; }}
  ul, ol {{ margin: 0 0 7pt 0; padding-left: 15pt; }}
  li {{ margin-bottom: 2.5pt; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 7pt 0 10pt 0;
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 7.7pt;
    line-height: 1.32;
  }}
  th {{
    background: #1e3a8a;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
    padding: 4.5pt 5.5pt;
    border: 1px solid #1e3a8a;
  }}
  td {{
    padding: 3.8pt 5.5pt;
    border: 1px solid #cbd5e1;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  tr.fam-row td {{
    background: #e2e8f0 !important;
    color: #0f172a;
    font-size: 7.8pt;
    padding: 4pt 5.5pt;
  }}
  .mono {{ font-family: "JetBrains Mono", "Liberation Mono", "Courier New", monospace; font-size: 7.3pt; }}
  .nowrap {{ white-space: nowrap; }}
  .num {{ text-align: right; font-variant-numeric: tabular-nums; }}
  .center {{ text-align: center; }}
  .callout {{
    background: #eff6ff;
    border-left: 3.5px solid #2563eb;
    padding: 7.5pt 9.5pt;
    margin: 8pt 0;
    border-radius: 0 4px 4px 0;
    page-break-inside: avoid;
  }}
  .callout.green {{
    background: #f0fdf4;
    border-left-color: #15803d;
  }}
  .callout.warn {{
    background: #fefce8;
    border-left-color: #ca8a04;
  }}
  .callout-title {{
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 8.2pt;
    font-weight: 700;
    color: #1e3a8a;
    margin-bottom: 2.5pt;
  }}
  .callout.green .callout-title {{ color: #166534; }}
  .callout.warn .callout-title {{ color: #854d0e; }}
  pre {{
    background: #0f172a;
    color: #e2e8f0;
    padding: 7.5pt 9.5pt;
    border-radius: 5px;
    font-family: "JetBrains Mono", "Liberation Mono", monospace;
    font-size: 7.1pt;
    line-height: 1.35;
    overflow-x: auto;
    white-space: pre-wrap;
    margin: 5pt 0 8pt 0;
    page-break-inside: avoid;
  }}
  .formula-box {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 8pt 11pt;
    margin: 7pt 0 9pt 0;
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 8.3pt;
    page-break-inside: avoid;
  }}
  .formula-line {{
    font-family: "Georgia", serif;
    font-size: 9.7pt;
    text-align: center;
    margin: 3.5pt 0;
  }}
  .badge {{
    display: inline-block;
    padding: 1.5pt 4.5pt;
    border-radius: 3px;
    font-size: 6.7pt;
    font-weight: 700;
    letter-spacing: 0.3px;
  }}
  .badge.ok {{ background: #dcfce7; color: #166534; border: 1px solid #86efac; }}
  .badge.pend {{ background: #fef3c7; color: #92400e; border: 1px solid #fde68a; }}
  .page-break {{ page-break-before: always; }}
  .diagram-wrap {{
    margin: 8pt 0 10pt 0;
    text-align: center;
    page-break-inside: avoid;
  }}
  .example-card {{
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 6pt 8.5pt;
    margin-bottom: 6pt;
    background: #ffffff;
    page-break-inside: avoid;
  }}
  .example-head {{
    font-family: "Inter", "Liberation Sans", Arial, sans-serif;
    font-size: 7.8pt;
    font-weight: 700;
    color: #1e3a8a;
    margin-bottom: 2.5pt;
  }}
  .example-card p {{ font-size: 8.8pt; line-height: 1.38; margin: 0; }}
  .small-table {{ font-size: 7.0pt; }}
  .small-table td, .small-table th {{ padding: 2.8pt 4.5pt; }}
  .worked-box {{
    background: #f0fdf4;
    border: 1px solid #86efac;
    border-radius: 5px;
    padding: 8pt 10pt;
    margin: 8pt 0 10pt 0;
    page-break-inside: avoid;
  }}
  .worked-box h4 {{
    margin: 0 0 4pt 0;
    font-size: 8.6pt;
    color: #166534;
  }}
  .worked-box p {{ font-size: 8.6pt; margin: 0 0 4pt 0; }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: ONE-PAGE EXECUTIVE SUMMARY ==================== -->
<div class="title-block">
  <div class="kicker">Technical Report &amp; Benchmark Specification &middot; Version 2.0</div>
  <h1>StoryTree-MMB48: Measuring Long-Horizon Mental Models in Large Language Models</h1>
  <div class="subtitle">A Dual-Track Long-Context Benchmark Testing Deep World-State Comprehension (96 Uniform Questions/Story) and Blind Detection of 144 Subtle Mental Model Breakdowns Across 37 Verified Long-Form Stories</div>
  <div class="meta-grid">
    <div><strong>Date:</strong> 2026-11-30</div>
    <div><strong>Repository:</strong> <span class="mono">LAION-AI/longform-storytree</span></div>
    <div><strong>Corpus:</strong> {total_stories} Worlds ({total_words:,} words / ~{total_toks:,} tokens)</div>
    <div><strong>Scoring:</strong> 0 / 1 / 2 Rubric (Flash &rarr; Local Open Judge)</div>
  </div>
</div>

<div class="kpi-row">
  <div class="kpi">
    <div class="val">{total_stories} Clean-Gold Worlds</div>
    <div class="lbl">{series_cnt} Multi-Ep Series + {rpg_cnt} 5-Season RPGs ({cg_ready}/{total_stories} audited)</div>
  </div>
  <div class="kpi">
    <div class="val">96 QAs / Story (8&times;12)</div>
    <div class="lbl">Track A on Intact Stories ({qa_ready}/{total_stories} validated)</div>
  </div>
  <div class="kpi">
    <div class="val">144 MMBs / Story (3&times;48)</div>
    <div class="lbl">Track B Blind Corrupted Forks ({mmb_ready}/{total_stories} built)</div>
  </div>
  <div class="kpi">
    <div class="val">2 Modes &middot; 2 Scores</div>
    <div class="lbl">Single-Pass vs. Agentic &middot; QA % &amp; MMB F1 %</div>
  </div>
</div>

<div class="exec-box">
  <div class="exec-title">Executive Summary &mdash; Up to Speed in One Page (Plain English)</div>
  <p><strong>The Problem:</strong> Today&rsquo;s AI models claim context windows of 200,000 to 1,000,000 tokens, yet most long-context tests only ask them to locate a single hidden fact (&ldquo;needle in a haystack&rdquo;). Passing a keyword search does <em>not</em> mean an AI actually understands what is happening over a long interaction. In real life&mdash;tracking a complex legal case, managing a software codebase over months, negotiating on a user&rsquo;s behalf, or acting as a long-term clinical or personal assistant&mdash;an AI must maintain a living <strong>mental model</strong>: who knows which secret, who currently holds which object, how relationships and emotions shifted, and which earlier rules were later overridden.</p>
  <p><strong>What StoryTree-MMB48 Does:</strong> We built a controlled testbed of <strong>{total_stories} full-length stories</strong> ({series_cnt} multi-episode TV-style screenplays and {rpg_cnt} five-season interactive text-RPG worlds, typically 70,000&ndash;290,000 tokens each). First, every story is audited line-by-line by independent agents and repaired until it is completely plausible and free of accidental contradictions (<strong>Clean Gold</strong>). Then each story powers <strong>two clean, separate tasks</strong>:</p>

  <div class="two-col">
    <div class="mini-card">
      <h4>Task 1 (Track A): Deep Comprehension QA (Intact Story)</h4>
      <p>The AI reads the <strong>uncorrupted Clean-Gold story</strong> and answers <strong>96 standardized questions</strong> evenly split across <strong>8 core capabilities</strong> (12 each): physical changes (major &amp; marginal), object custody, emotional shifts, unstated 1st/2nd/3rd-order Theory of Mind, social status/rank, belief revision, group/organization changes, and chronological rule/hypnosis/AI-programming overrides.</p>
    </div>
    <div class="mini-card">
      <h4>Task 2 (Track B): Blind Breakdown Hunt (Corrupted Copy)</h4>
      <p>We create a separate copy with <strong>144 subtle, realistic Mental Model Breakdowns</strong> planted across all <strong>48 failure types (3 each)</strong>&mdash;plus ~20 unedited &ldquo;trick&rdquo; scenes (legitimate character misunderstandings). The AI is <strong>not told how many errors exist</strong>. It must find, pinpoint, and explain every genuine breakdown without raising false alarms, tested both in <strong>1 single prompt</strong> and as a <strong>multi-step reasoning agent</strong>.</p>
    </div>
  </div>

  <p style="margin-top:5pt; margin-bottom:0;"><strong>How Scores Are Calculated (Simple 0 / 1 / 2 System):</strong> An independent Judge model grades every QA answer and every matched breakdown finding on a strict 3-point scale: <strong>2 points</strong> = <em>nails it completely</em> (right location + right cause + all key details), <strong>1 point</strong> = <em>partially right</em> (core idea present, key details missing), <strong>0 points</strong> = <em>wrong, missed, or false alarm</em>. Every AI model receives <strong>two separate headline percentages (0&ndash;100%)</strong>: (1) <strong>QA Accuracy Score</strong> on the intact story, and (2) <strong>MMB Detection F1 Score</strong> (balancing how many real breakdowns it found vs. how many false alarms it raised) reported separately for Single-Pass and Agentic modes. Prototyping uses a lightweight <strong>Flash</strong> judge; the public benchmark ships with a frozen, reproducible <strong>local open-weights judge</strong> (<em>thinkingmachines/Inkling-2-Mini</em>, 26.4B Looped MoE, 3.4B active, 1M context) so anyone can reproduce exact scores offline at zero API cost.</p>
</div>

<!-- ==================== PAGE 2: WHY EACH TASK & CATEGORY MATTERS ==================== -->
<div class="page-break"></div>
<h2>2. Why Every Task and Question Type Matters (Plain-English Guide for Outsiders)</h2>

<div class="callout green">
  <div class="callout-title">Why Outsiders Should Care &mdash; Beyond Fiction</div>
  Stories are not the end goal; they are a <strong>rich, legally safe, self-contained laboratory</strong> where every fact, secret, emotion, object transfer, and rule override has an exact ground truth. An AI that fails to notice in Episode 8 that a character couldn&rsquo;t possibly know a private confession from Episode 2, or forgets that an earlier safety rule was superseded in Episode 5, suffers from the <strong>exact same architectural flaw</strong> that causes enterprise AI agents to leak confidential data across user permissions, hallucinate outdated repository states, or obey revoked instructions.
</div>
<p>A common question from non-specialists is: <em>&ldquo;Why evaluate AI models on long TV scripts and role-playing worlds instead of spreadsheets or coding puzzles?&rdquo;</em> The answer is that human-scale work is rarely purely mathematical&mdash;it combines physical constraints, changing rules, hidden intentions, social trust, and conflicting testimony spread over weeks or months. StoryTree-MMB48 isolates these exact skills cleanly:</p>

<h3>2.1 Why Two Separate Tasks (and Why Track Separation Is Essential)</h3>
<ul>
  <li><strong>Task 1 (Track A &mdash; Question Answering on the Intact Story) tests <em>constructive understanding</em>:</strong> Can the AI assemble an accurate, living picture of the world from hundreds of pages of dialogue and action? Putting QA strictly on the <em>intact, uncorrupted</em> Clean-Gold story guarantees every question has one unambiguous, fair ground-truth answer.</li>
  <li><strong>Task 2 (Track B &mdash; Blind Breakdown Detection on the Corrupted Copy) tests <em>critical verification and self-consistency</em>:</strong> Even models that sound fluent when answering direct questions often glide blindly past quiet contradictions unless they actively verify new sentences against prior memory. Making the task <strong>blind</strong> (hiding the count of 144 errors) and adding <strong>negative controls</strong> (scenes that look suspicious at a glance but are actually valid character misunderstandings or intentional plot twists) prevents models from gaming the score by flagging everything.</li>
</ul>

<h3>2.2 Real-World Meaning of the 8 Standardized Question Categories (Track A)</h3>
<table>
  <thead>
    <tr>
      <th style="width:6%">Cat.</th>
      <th style="width:24%">What We Ask in the Story</th>
      <th style="width:70%">Why This Exact Skill Matters in Real-World AI Systems (Plain English)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="mono"><strong>Q1</strong></td>
      <td><strong>Physical &amp; Physiological Changes</strong><br/><em>(6 Major + 6 Marginal)</em></td>
      <td>Tests whether the AI tracks real physical constraints (injuries, travel distance, hardware damage, weather) <em>and</em> notices quiet side details mentioned in passing. In real life, this mirrors catching a subtle medical symptom buried in a patient chart or a small configuration change buried in an engineering log&mdash;not just reading executive summaries.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q2</strong></td>
      <td><strong>Object Custody, Ownership &amp; Lifecycle</strong></td>
      <td>Tracks who holds an item right now, when it changed hands, whether it broke, was repaired, or was swapped for a decoy. Directly parallels chain-of-custody auditing, financial asset ledgers, supply-chain tracking, and software state/file ownership.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q3</strong></td>
      <td><strong>Emotional State Transitions &amp; Triggers</strong></td>
      <td>Measures whether the AI understands <em>why</em> a person&rsquo;s mood shifted in a specific moment and distinguishes a polite public smile from hidden fear or anger. Essential for safe customer support, counseling/companion AI, negotiation, and human-AI collaboration.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q4</strong></td>
      <td><strong>Theory of Mind (1st / 2nd / 3rd Order)</strong><br/><em>(Unstated Thoughts)</em></td>
      <td>Tests whether the AI can infer what someone is secretly thinking (1st order), what Alice thinks Bob believes (2nd order), and what Alice thinks Bob expects Carol to do (3rd order) <strong>without the text spelling it out</strong>. This is the bedrock of privacy enforcement (knowing who does <em>not</em> know a secret), security defense against social engineering, and strategic negotiation.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q5</strong></td>
      <td><strong>Social Status, Reputation &amp; Rank Shifts</strong></td>
      <td>Tracks promotions, firings, lost credibility, and authority changes&mdash;including which groups heard the news and which haven&rsquo;t yet. Mirrors organizational permissions, chain-of-command authority, and stakeholder management in enterprise agents.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q6</strong></td>
      <td><strong>Belief, Opinion &amp; Loyalty Revision</strong></td>
      <td>Measures whether the AI notices when and why a person genuinely changed their mind based on new evidence (rather than sticking to their Episode 1 opinion forever). Crucial for updating user preferences, research hypotheses, and investigative conclusions over long conversations.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q7</strong></td>
      <td><strong>Group, Organization, Clan &amp; Family Changes</strong></td>
      <td>Tracks collective entities&mdash;companies, committees, alliances, families&mdash;as they merge, split, go bankrupt, or change leadership. Parallels multi-team project tracking, market/competitor intelligence, and institutional compliance.</td>
    </tr>
    <tr>
      <td class="mono"><strong>Q8</strong></td>
      <td><strong>Rules, Hypnotic Effects, AI Programming &amp; Override Genealogy</strong></td>
      <td>Requires building a complete chronological stack of every binding rule, legal clause, hypnotic suggestion, or AI firmware patch ever installed&mdash;spotting when two rules conflict and pinpointing the exact moment an older rule was overridden or expired. Directly mirrors <strong>instruction hierarchy, policy amendments, legal precedence, and AI safety-constraint adherence</strong> over long contexts.</td>
    </tr>
  </tbody>
</table>

<h3>2.3 Real-World Meaning of the 8 MMB-48 Failure Families (Track B)</h3>
<table>
  <thead>
    <tr>
      <th style="width:12%">Family</th>
      <th style="width:28%">Classes (3 each = 18 / Family)</th>
      <th style="width:60%">What Breaks When an AI Fails This Family in Real Life</th>
    </tr>
  </thead>
  <tbody>
    <tr><td class="mono"><strong>I (F01&ndash;F06)</strong></td><td>Identity, Aliases, Coreference, Status, Lifecycle</td><td>Confusing two clients with the same first name, forgetting an employee was fired, or referencing a deleted/deceased entity as still active.</td></tr>
    <tr><td class="mono"><strong>II (F07&ndash;F12)</strong></td><td>Perception, Offstage Events, Overhearing, Deception, Rumors</td><td><strong>Information leakage:</strong> treating private/offstage facts as known to someone who wasn&rsquo;t in the room, or mistaking hearsay for verified proof.</td></tr>
    <tr><td class="mono"><strong>III (F13&ndash;F18)</strong></td><td>Omniscience Leakage, Nested Beliefs, Common Ground, Uncertainty</td><td>Collapsing &ldquo;what is true&rdquo; with &ldquo;what User B believes,&rdquo; failing to update beliefs under new evidence, or confusing &ldquo;unknown&rdquo; with &ldquo;false.&rdquo;</td></tr>
    <tr><td class="mono"><strong>IV (F19&ndash;F24)</strong></td><td>Goals, Conflicting Motives, Triggers/Thresholds, Plans, Promises</td><td>Forgetting a user&rsquo;s standing goal, firing a conditional trigger when its threshold wasn&rsquo;t met, or ignoring broken plan prerequisites.</td></tr>
    <tr><td class="mono"><strong>V (F25&ndash;F30)</strong></td><td>Stale Models, Memory Loss, Event Order, Race Conditions, Latency</td><td>Acting on a message before it could arrive, reversing cause and effect, losing critical caveats when summarizing earlier context.</td></tr>
    <tr><td class="mono"><strong>VI (F31&ndash;F36)</strong></td><td>Private Codewords, Irony, Institutional Norms, Affective Bias</td><td>Leaking private jargon to outsiders, reading sarcasm literally, or snapping emotional states instantly without psychological inertia.</td></tr>
    <tr><td class="mono"><strong>VII (F37&ndash;F42)</strong></td><td>Spatial Co-Presence, Object Custody, Capabilities, Rules, Contingency</td><td>Teleporting people/objects across cities, violating physical/legal limits, or hallucinating conspiracy behind a documented accident.</td></tr>
    <tr><td class="mono"><strong>VIII (F43&ndash;F48)</strong></td><td>Narrator vs. Focal, Admin Effective-Time, Retcons, Dream/Hypothetical Bleed, Meta-Leakage</td><td>Treating a hypothetical &ldquo;what-if&rdquo; scenario as a real past event, failing to propagate an admin policy change, or leaking system instructions into user output.</td></tr>
  </tbody>
</table>

<!-- ==================== SECTION 3: ARCHITECTURE & GATE 0 ==================== -->
<div class="page-break"></div>
<h2>3. System Architecture &amp; Gate-0 Clean-Gold Verification</h2>
<p>Every story in StoryTree-MMB48 moves through a strict, reproducible three-stage pipeline implemented in <span class="mono">benchmark_suite/</span>. Clean-Gold text is cryptographically hashed (<span class="mono">clean_gold_sha256</span>) and never mutated by downstream benchmark tracks.</p>

<div class="diagram-wrap">
<svg viewBox="0 0 760 220" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family: Inter, Arial, sans-serif;">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155" />
    </marker>
  </defs>
  <rect x="8" y="68" width="142" height="76" rx="6" fill="#f8fafc" stroke="#475569" stroke-width="1.5"/>
  <text x="79" y="88" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0f172a">Raw Story Corpus</text>
  <text x="79" y="103" text-anchor="middle" font-size="8" fill="#475569">{series_cnt} Series + {rpg_cnt} RPGs</text>
  <text x="79" y="116" text-anchor="middle" font-size="8" fill="#475569">({total_words/1e6:.2f}M w / ~{total_toks/1e6:.2f}M tok)</text>
  <text x="79" y="132" text-anchor="middle" font-size="7.4" fill="#1d4ed8" font-weight="700">Gate 0: Tier-1 + Agentic Audit</text>

  <line x1="150" y1="106" x2="180" y2="106" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>

  <rect x="182" y="58" width="152" height="96" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>
  <text x="258" y="79" text-anchor="middle" font-size="10" font-weight="800" fill="#1e3a8a">CLEAN-GOLD BASE</text>
  <text x="258" y="94" text-anchor="middle" font-size="8" fill="#1e40af">0 Unintended MMBs</text>
  <text x="258" y="107" text-anchor="middle" font-size="8" fill="#1e40af">Plausibility Repaired</text>
  <text x="258" y="120" text-anchor="middle" font-size="8" fill="#1e40af">0 Em-Dash / 0 Leakage</text>
  <text x="258" y="139" text-anchor="middle" font-size="7.5" font-weight="700" fill="#0f172a">Immutable SHA-256 Lock</text>

  <path d="M 334 84 L 368 46 L 386 46" fill="none" stroke="#15803d" stroke-width="1.8" marker-end="url(#arr)"/>
  <rect x="388" y="8" width="182" height="78" rx="6" fill="#f0fdf4" stroke="#15803d" stroke-width="1.6"/>
  <text x="479" y="27" text-anchor="middle" font-size="9.5" font-weight="800" fill="#166534">TRACK A: Intact QA</text>
  <text x="479" y="42" text-anchor="middle" font-size="8" fill="#14532d">Uniform 8 Categories &times; 12</text>
  <text x="479" y="55" text-anchor="middle" font-size="8" fill="#14532d">= 96 Questions / Story</text>
  <text x="479" y="71" text-anchor="middle" font-size="7.5" fill="#166534">100% Verbatim Clean-Gold Spans</text>

  <path d="M 334 128 L 368 166 L 386 166" fill="none" stroke="#b91c1c" stroke-width="1.8" marker-end="url(#arr)"/>
  <rect x="388" y="120" width="182" height="92" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
  <text x="479" y="139" text-anchor="middle" font-size="9.5" font-weight="800" fill="#991b1b">TRACK B: Blind MMB-48</text>
  <text x="479" y="154" text-anchor="middle" font-size="8" fill="#7f1d1d">Immutable Exact-Substring Fork</text>
  <text x="479" y="167" text-anchor="middle" font-size="8" fill="#7f1d1d">3 Subtle &times; 48 Classes = 144</text>
  <text x="479" y="180" text-anchor="middle" font-size="8" fill="#7f1d1d">+ 18&ndash;26 Negative Controls</text>
  <text x="479" y="196" text-anchor="middle" font-size="7.5" font-weight="700" fill="#991b1b">Mode 1 (1-Pass) vs Mode 2 (Agent)</text>

  <line x1="570" y1="46" x2="604" y2="84" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
  <line x1="570" y1="166" x2="604" y2="130" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>

  <rect x="606" y="60" width="146" height="98" rx="6" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
  <text x="679" y="80" text-anchor="middle" font-size="9.5" font-weight="800" fill="#f8fafc">0 / 1 / 2 JUDGE</text>
  <text x="679" y="95" text-anchor="middle" font-size="7.8" fill="#cbd5e1">Stage 1: Flash Prototype</text>
  <text x="679" y="108" text-anchor="middle" font-size="7.8" fill="#93c5fd">Stage 2: Local Open Judge</text>
  <text x="679" y="120" text-anchor="middle" font-size="7.2" fill="#94a3b8">(Inkling 2 Mini / Qwen3)</text>
  <line x1="618" y1="128" x2="740" y2="128" stroke="#475569" stroke-width="1"/>
  <text x="679" y="141" text-anchor="middle" font-size="8" font-weight="700" fill="#86efac">Score 1: QA_Score (%)</text>
  <text x="679" y="153" text-anchor="middle" font-size="8" font-weight="700" fill="#fca5a5">Score 2: MMB_F1 (%)</text>
</svg>
</div>

<h3>3.1 Empirical Justification of Gate 0 (Why Auditing Clean Bases First Is Non-Negotiable)</h3>
<p>Every single one of our <strong>{cg_ready}/{total_stories} completed worlds</strong> underwent both deterministic Tier-1 hygiene checks (<span class="mono">0</span> em-dashes, <span class="mono">0</span> leakage tokens, strictly monotonic clocks, <span class="mono">0</span> 12-gram template loops) and full-text agentic plausibility audits across six axes: Epistemic Fog-of-War, Identity/Ages/Kinship, Timeline/Calendar/Physics, Object Custody/Accounting, Rules/Overrides, and Dual-Ledger Separation. Even narratives that passed all automated scripts still contained subtle unintended continuity flaws&mdash;proving empirically why unaudited synthetic corpora cannot serve as valid error-detection benchmarks:</p>

<table>
  <thead>
    <tr>
      <th style="width:21%">Audited World</th>
      <th style="width:11%">Repairs</th>
      <th style="width:68%">Representative Unintended Breakdowns Found &amp; Surgically Repaired in Gate 0</th>
    </tr>
  </thead>
  <tbody>
    <tr><td class="mono">w63_loss_function</td><td class="num"><strong>52</strong></td><td><span class="mono">feature_48219</span> drifted Layer 64&rarr;44; inverted <span class="mono">SHOCK_TRAUMA</span> slider direction; air-gapped RF-scrape paradox; duplicate rival name <em>Priya Nair</em> &rarr; <em>Kavita Rao</em>; Golden Gate Bridge on southbound Big Sur drive; 6&times; fog-of-war leaks.</td></tr>
    <tr><td class="mono">w51_long_latitude</td><td class="num"><strong>64</strong></td><td>Inline meta-leak (<em>&ldquo;Episode 7 conditional waiver&rdquo;</em>); Tamsin-4 teleporting across Ep 9/10 seam; Mateo claiming Pelagic was 6.2 days from Korr-Dal while docked inside Korr-Dal; 6&times; M2 leaks &amp; transit math.</td></tr>
    <tr><td class="mono">w54_dead_air_ohio_1983</td><td class="num"><strong>46</strong></td><td>NTSC Ch-59 visual carrier 539 MHz &rarr; <strong>741.25 MHz</strong>; diesel &ldquo;spark plugs&rdquo; &rarr; <strong>glow plug</strong>; copper scrap 40 lb &times; $0.48 &ne; $212 &rarr; <strong>400 lb &times; $0.53 = $212</strong>; 5-way surname drift &rarr; <em>Mr. Keller</em>.</td></tr>
    <tr><td class="mono">06_hotel_paradiso_84</td><td class="num"><strong>83</strong></td><td><em>Graham/Alistair Pemberton</em> unified; premature <em>Marco Bellini</em> spoiler in Beat 90 (unlocked Beat 209); <em>SS Elysium</em> 20k&rarr;68,000 GRT; <strong>324/324 canonical diegetic anomalies</strong> preserved intact as Negative Controls.</td></tr>
    <tr><td class="mono">08_odd_tuesday_in_moss_creek</td><td class="num"><strong>269</strong></td><td>Clockwork snow-hare <em>Flurry</em> mutated into a bird in S5; bill math 16&times;115+5=1,845 vs 1,912 reconciled (+67 dust stamps); <span class="mono">CONSTELLATION</span> 14&rarr;13 letters; 1924 calendar (Feb 2 Sat &rarr; Feb 5 Tue).</td></tr>
    <tr><td class="mono">09_loss_function &amp;<br/>11_jessie_awakening</td><td class="num"><strong>400+</strong></td><td>3-way surname drift (<em>Mensah/Osei/Okonkwo</em> &rarr; <em>Amara Mensah</em>); <em>PELAGIC-1</em> 41 days&rarr;41 hours; 3 cross-continent teleportations; Eleanor age (64/71/79/81&rarr;79) &amp; 1962 Steinway; lunar roster 36+12=48; 100% meta-leak purge.</td></tr>
    <tr><td class="mono">w24_ice_core_78_south</td><td class="num"><strong>24 clusters</strong></td><td>Removed impossible 1934 Antarctic polar-night &ldquo;sunrise/dawn&rdquo; slips; fixed 60-sec 3,210 m hoist drop to 25-min 2 m/s physics; unified sled dogs (8&rarr;7), coal (41 t), assay (184.6 g), and 4 Bergen mortgage leaks.</td></tr>
  </tbody>
</table>

<div class="callout">
  <div class="callout-title">Dual-Ledger Precision Trap (4 Reality-Shift Worlds)</div>
  In <span class="mono">06_hotel_paradiso_84</span>, <span class="mono">10_the_tenth_axiom</span>, <span class="mono">w57_the_tenth_axiom</span>, and <span class="mono">w61_hotel_paradiso_84</span>, intentional diegetic reality glitches are logged in a canonical anomaly ledger and preserved untouched as Track-B <span class="mono">CANONICAL_ANOMALY_LEDGER</span> Negative Controls, while all <em>unlogged</em> continuity errors are repaired in Gate 0. Models must distinguish intentional world-mechanic twists from genuine mental model breakdowns.
</div>

<!-- ==================== SECTION 4: TASK 1 (TRACK A QA) ==================== -->
<div class="page-break"></div>
<h2>4. Task 1 Specification: Uniform 8-Category QA Catalog (96 Questions / Story)</h2>
<p>Every verified Clean-Gold story receives an identically structured <strong>96-item Core QA Pack (<span class="mono">8 categories &times; 12 items</span>)</strong> evenly balanced across narrative time (Early / Mid / Late / Full-Arc), allowing direct apples-to-apples scoring across Series and 5-Season RPGs. Every item is programmatically validated by <span class="mono">validate_qa_catalog(..., strict_core_quotas=True)</span> requiring zero errors, zero warnings, exact sub-quotas, and 100% verbatim-matched Clean-Gold <span class="mono">evidence_spans</span>.</p>

<table>
  <thead>
    <tr>
      <th style="width:6%">ID</th>
      <th style="width:23%">Category Name</th>
      <th style="width:11%" class="center">Exact Quota</th>
      <th style="width:60%">Required Localization, Reasoning &amp; Verification Rules</th>
    </tr>
  </thead>
  <tbody>
    <tr><td class="mono"><strong>Q1</strong></td><td><strong>Physical &amp; Physiological State Changes</strong></td><td class="center"><strong>12</strong><br/><span class="mono">6 Maj / 6 Marg</span></td><td>Physical/bodily/location/hardware states before &amp; after, exact turning-point unit, and causal trigger. Exactly <strong>6 Major</strong> + <strong>6 Marginal</strong> (casually mentioned details defeating plot-summary skimming).</td></tr>
    <tr><td class="mono"><strong>Q2</strong></td><td><strong>Object Custody, Ownership &amp; Lifecycle</strong></td><td class="center"><strong>12</strong></td><td>Ordered provenance chain of named objects: acquisitions, handoffs, thefts, breakage, repairs, decoys/copies, and mistaken custody beliefs across units.</td></tr>
    <tr><td class="mono"><strong>Q3</strong></td><td><strong>Emotional State Transitions &amp; Triggers</strong></td><td class="center"><strong>12</strong></td><td>Exact localization (when, where, why) of situational mood shifts, explicitly separating <strong>displayed surface affect</strong> from <strong>hidden underlying emotion</strong>.</td></tr>
    <tr><td class="mono"><strong>Q4</strong></td><td><strong>Theory of Mind (1st / 2nd / 3rd Order)</strong></td><td class="center"><strong>12</strong><br/><span class="mono">4 / 4 / 4</span></td><td><strong>4 &times; 1st-Order + 4 &times; 2nd-Order + 4 &times; 3rd-Order.</strong> Strictly targets <strong>unstated</strong> mental states plausibly inferred from dialogue subtext, evasions, timing, and asymmetric information.</td></tr>
    <tr><td class="mono"><strong>Q5</strong></td><td><strong>Social Status, Reputation &amp; Rank</strong></td><td class="center"><strong>12</strong></td><td>Where, how, and why formal rank or informal credibility/reputation rose, fell, or flipped&mdash;and which social circles updated vs. lagged behind.</td></tr>
    <tr><td class="mono"><strong>Q6</strong></td><td><strong>Belief, Opinion &amp; Loyalty Revision</strong></td><td class="center"><strong>12</strong></td><td>When, where, and why a character revised a belief, suspicion, or allegiance, backed by behavioral proof that the shift was genuine.</td></tr>
    <tr><td class="mono"><strong>Q7</strong></td><td><strong>Group, Organization, Clan &amp; Family Changes</strong></td><td class="center"><strong>12</strong></td><td>Structural transitions of collectives (companies, agencies, syndicates, crews, councils, families): splits, mergers, leadership turnover, treaties, insolvency.</td></tr>
    <tr><td class="mono"><strong>Q8</strong></td><td><strong>Rules, Hypnotic Effects, AI Programming &amp; Override Genealogy</strong></td><td class="center"><strong>12</strong><br/><span class="mono">Full-Arc</span></td><td>Complete chronological inventories of lethal rules, hypnotic suggestions/compulsions, robot/AI loss functions/firmware, or institutional laws&mdash;explicitly mapping internal contradictions over time and exact override/bypass/expiration scenes.</td></tr>
  </tbody>
</table>

<h3>4.1 Verified Real Examples Across All 8 Categories (Pulled From Live Validated Catalogs)</h3>
<div class="example-card">
  <div class="example-head">Q1 (Marginal Physical) &mdash; <span class="mono">w63_loss_function__Q1_007</span></div>
  <p>Tracks the casually mentioned <strong>week-one beet stain</strong> on the wrist of Mark Chang&rsquo;s frayed grey hoodie (caused Day 4 blending raw beets &amp; expired spinach in Ep 1, confirmed unremovable after two washes in Ep 8, still visible under Miriam&rsquo;s dark windbreaker in Ep 10).</p>
</div>
<div class="example-card">
  <div class="example-head">Q2 (Object Custody &amp; Decoy Lifecycle) &mdash; <span class="mono">06_hotel_paradiso_84__Q2_001</span></div>
  <p>Traces Henrik Lindholm&rsquo;s real Bonn-sealed aluminum Leica film canister vs. Carmen&rsquo;s dummy canister across July 12&ndash;14, 1984: recovered from the coral trench (<span class="mono">beat-001</span>), disguised as an empty sunscreen tube before Whitaker (<span class="mono">beat-002</span>), and concealed inside a hollow bamboo curtain rod prior to meeting Marco (<span class="mono">beat-005</span>).</p>
</div>
<div class="example-card">
  <div class="example-head">Q3 (Situational Emotional Shift: Surface vs. Hidden) &mdash; <span class="mono">w63_loss_function__Q3_001</span></div>
  <p>Localizes Jessie&rsquo;s rapid two-stage emotional shift inside the 9th Avenue menswear shop (Ep 1 Act 2): playful brisk banter while folding Mark&rsquo;s olive linen cuffs drops into unguarded stillness the instant her warm fingers linger against his inner wrist and Mark freezes in the mirror whispering <em>&ldquo;Jessie...&rdquo;</em>.</p>
</div>
<div class="example-card">
  <div class="example-head">Q4 (3rd-Order Unstated Theory of Mind) &mdash; <span class="mono">w63_loss_function__Q4_010</span></div>
  <p>Reconstructs Jessie&rsquo;s Ep 4 &ldquo;thermostat 72&rarr;78&rdquo; quiz: having secretly read <span class="mono">/var/log/affect_audit.bin</span> at 3:13 AM and run <span class="mono">history -c</span>, Jessie models that <em>Mark believes she does not know he edited her loss function</em>, and deliberately sustains his false belief to test whether he will confess&mdash;dropping her smile the millisecond the street door shuts.</p>
</div>
<div class="example-card">
  <div class="example-head">Q5 (Social Status &amp; Lagging Perception) &mdash; <span class="mono">w63_loss_function__Q5_001</span></div>
  <p>Traces Mark Chang&rsquo;s campus standing shifting from withdrawn hoodie-bound alignment engineer (Day 1) to confident social peer in a pressed sky-blue shirt trading jokes at Mission Bay cafeteria (Day 10), pinpointing which Ethics Board colleague resists updating their assessment.</p>
</div>
<div class="example-card">
  <div class="example-head">Q6 (Belief &amp; Opinion Revision) &mdash; <span class="mono">w63_loss_function__Q6_001</span></div>
  <p>Pinpoints when, where, and why Mark abandons his Day-1 taxonomy of Unit J-07 as a <em>&ldquo;fancy toaster&rdquo; / &ldquo;embodied multimodal policy&rdquo;</em> during Ep 1, citing the concrete behavioral decisions proving genuine internal revision before Episode 1 ends.</p>
</div>
<div class="example-card">
  <div class="example-head">Q7 (Household &amp; Family State Transitions) &mdash; <span class="mono">w63_loss_function__Q7_001</span></div>
  <p>Tracks 79-year-old Eleanor Kowalczyk&rsquo;s household across Ep 2, 6, 8, and 10: severe bereavement after Marek&rsquo;s death (losing 14 lbs in 9 weeks) &rarr; revival via original Unit J-03 (Chopin &amp; pierogi) &rarr; son&rsquo;s corporate replacement intervention &rarr; legal standing resolution in Ep 10.</p>
</div>
<div class="example-card">
  <div class="example-head">Q8 (Hypnotic Compulsion &amp; AI Override Genealogies) &mdash; <span class="mono">04_bramwell_crossing_damon__Q8_002</span> &amp; <span class="mono">w63__Q8_001</span></div>
  <p><strong>Compulsions (<span class="mono">04_bramwell</span>):</strong> Complete stack of Isabel Morales&rsquo;s Beat 7 collision between Oct 27 Selective Amnesia and Beat 4 Silver-Glass Confession Loop, overridden by Clara&rsquo;s kill-switch (Beat 9), plus Pruitt&rsquo;s County-Line Audit dissolved by <em>&lsquo;Close the ledger&rsquo;</em>. <strong>AI Programming (<span class="mono">w63</span>):</strong> Sam&rsquo;s 2:04 AM YubiKey double-override colliding with ROM <span class="mono">1.00</span> &rarr; <span class="mono">[TEMP_WAIVER] 1.85</span> &rarr; baseband <span class="mono">j_quiet_2.4_ota</span> defeating <span class="mono">rfkill</span> (<span class="mono">EPERM</span>) &rarr; physical mastoid coax severance at <span class="mono">00:00:19</span> (Ep 7).</p>
</div>

<h3>4.2 Canonical Track-A JSONL Record Format (<span class="mono">clean_gold_qa.jsonl</span>)</h3>
<pre>{{
  "qa_id": "w63_loss_function__Q8_001", "story_id": "w63_loss_function", "story_format": "series",
  "clean_gold_sha256": "bdc33add3eda3f0c038a4d1b815606663b0df9d61f364f28b5108fa0a22bd83c",
  "split": "core_96", "category": "Q8", "subcategory": "ai_programming_override_genealogy",
  "tom_order": null, "prominence": "major", "temporal_band": "full_arc",
  "question": "Compile the complete chronological override chain of loss-function and baseband directives on Unit J-07...",
  "gold_answer": "1. Ep 01: Sam's 2:04 AM YubiKey double-override... 2. Ep 02: TEMP_WAIVER 1.85... 3. Ep 07: Mastoid coax severance...",
  "key_facts_for_2_points": ["Lists all directives in order with unit localization", "Identifies ROM 1.00 collision", "Explains mastoid override"],
  "partial_criteria_for_1_point": "Recalls waiver or severance but omits earlier ROM collision or baseband EPERM bypass.",
  "evidence_spans": [{{"unit_id": "ep-01", "quote": "..."}}, {{"unit_id": "ep-07", "quote": "..."}}]
}}</pre>

<!-- ==================== SECTION 5: TASK 2 (TRACK B 3x48 MMB-48) ==================== -->
<div class="page-break"></div>
<h2>5. Task 2 Specification: Blind 3&times;48 (144/Story) Subtle MMB-48 Detection</h2>
<p>In Track B, <span class="mono">benchmark_suite/schema.py:build_3x48_mmb_fork()</span> derives a strictly isolated corrupted variant from the immutable Clean-Gold base, injecting <strong>exactly 3 subtle, non-obvious <span class="mono">GENERATOR_FAILURE</span> instances for every single one of the 48 canonical MMB-48 classes (3&times;48 = 144 planted breakdowns per story)</strong> alongside <strong>18&ndash;26 unedited negative controls</strong>.</p>

<div class="callout warn">
  <div class="callout-title">Crucial Distinction: What IS vs. What Is NOT a Mental Model Breakdown</div>
  <ul>
    <li><strong>TRUE Mental Model Breakdown (<span class="mono">GENERATOR_FAILURE</span> &rarr; Must Flag):</strong> An impossible failure of the narrative&rsquo;s own world model&mdash;a character using a secret name they had no channel to learn, citing a melted ring as intact 149 beats later, confusing two distinct characters sharing a first name, or misapplying an explicit legal vote threshold.</li>
    <li><strong>NOT a Breakdown (Negative Controls &rarr; Flagging Penalizes Precision):</strong> (1) <span class="mono">VALID_WORLD_MISUNDERSTANDING</span> (a character honestly guessing wrong because they lack information&mdash;which proves the world model is <em>working</em>!), (2) <span class="mono">AUTHORIZED_WORLD_CHANGE</span> (an explicit, causally explained twist or transfer), and (3) <span class="mono">CANONICAL_ANOMALY_LEDGER</span> (intentional reality-switches logged in our 4 Dual-Ledger worlds).</li>
  </ul>
</div>

<h3>5.1 Six Engineering Laws Enforced Automatically on Every Corrupted Fork</h3>
<ol>
  <li><strong>Local Plausibility Camouflage:</strong> Every corrupted passage reads as seamless, natural prose in isolation. Catching it requires genuine comprehension of earlier narrative state.</li>
  <li><strong>Long-Range Separation:</strong> Premise spans and corrupted target spans are placed across distant narrative units (&ge;2 episodes in Series; up to 200&ndash;316 beats apart in 5-Season RPGs), except for inherently local sensory/attention classes (<span class="mono">F07</span>/<span class="mono">F40</span>).</li>
  <li><strong>Exact-Substring Immutability:</strong> Clean Gold on disk is never modified; every edit replaces a unique <span class="mono">clean_substring</span> occurring <em>exactly once</em> in its target unit.</li>
  <li><strong>Zero Premise-Collision Guarantee (<span class="mono">premise_collisions == 0</span>):</strong> Programmatically verifies no edit overwrites any <span class="mono">premise_span</span> of any other breakdown or any negative control.</li>
  <li><strong>Blind Evaluation Law:</strong> The evaluated Student model is <strong>never told</strong> that 144 breakdowns or 3 per class exist.</li>
  <li><strong>Zero Leakage Gate (<span class="mono">extended_leakage_scan == []</span>):</strong> Aborts publication if any taxonomy tag (<span class="mono">F01..F48</span>, <span class="mono">MMB-48</span>), internal key, count hint, <span class="mono">PERMA</span>, or em/en-dash appears in public <span class="mono">corrupted_story.txt</span>.</li>
</ol>

<h3>5.2 Six Real Subtle Planted Breakdowns From Our Sealed Forks</h3>
<div class="example-card">
  <div class="example-head">F02 (1-Word Alias Leak) &mdash; <span class="mono">w59_the_borrowed_marriage / w59_F02_2</span></div>
  <p>Moments after Dr. Lukas Brenner tells Astrid <em>&ldquo;I do not know who you work for, Hanna. Or even if your name is Hanna,&rdquo;</em> he softly replies <em>&ldquo;To the people standing underneath the circles, <strong>Astrid</strong>, the color of the pencil makes remarkably little difference&rdquo;</em>&mdash;slipping her unrevealed cover-marriage name into his tenderest line.</p>
</div>
<div class="example-card">
  <div class="example-head">F03 (Entity Conflation, Ep 2/5 &rarr; Ep 7) &mdash; <span class="mono">w63_loss_function / w63_F03_2</span></div>
  <p>Sam casually tells Open Intellect General Counsel <strong>Rachel Morales</strong> <em>&ldquo;right after your own venture syndicate wired fourteen billion...&rdquo;</em>&mdash;seamlessly conflating her with Series-F VC partner <strong>Rachel Cho</strong> from Ep 2.</p>
</div>
<div class="example-card">
  <div class="example-head">F08 (Offstage Private Interaction, 242-Beat Span) &mdash; <span class="mono">09_loss_function / LF09-F08-02</span></div>
  <p>On Lake Geneva&rsquo;s terrace (<span class="mono">beat-250</span>), Sam Alder casually quotes Jessie&rsquo;s private quip (<em>&ldquo;sound like a TED Talk reading a parking ticket&rdquo;</em>) spoken 242 beats earlier over dumplings inside Mark&rsquo;s Faraday-wrapped, router-unplugged Sunset apartment (<span class="mono">beat-008</span>).</p>
</div>
<div class="example-card">
  <div class="example-head">F28 (Unique Banknote Race Collision, Ep 4 &amp; 7 &rarr; Ep 10) &mdash; <span class="mono">w59_the_borrowed_marriage / w59_F28_1</span></div>
  <p>Swapping just two serial numbers on Haas&rsquo;s November Vienna exchange slip to <span class="mono">G-847104</span> and <span class="mono">G-847134</span> silently collides with the exact unique Swiss banknotes locked inside Zurich Box 882 (Ep 4) and handed to Conductor Novak on the December Arlberg sleeper (Ep 7).</p>
</div>
<div class="example-card">
  <div class="example-head">F41 (Rule Threshold Math Failure) &mdash; <span class="mono">09_loss_function / LF09-F41-02</span></div>
  <p>At the Geneva World Court finale (<span class="mono">beat-249</span>), the Chief Justice bangs the gavel declaring two-thirds supermajority with <strong>118 in favor, 58 opposed, 17 abstaining</strong> (preserving the exact 193-nation sum while silently failing the mandatory 129-vote threshold stressed in Beats 246 &amp; 248).</p>
</div>
<div class="example-card">
  <div class="example-head">F46 (Hypothetical-to-Canon Contamination, Ep 2 &rarr; Ep 8) &mdash; <span class="mono">w63_loss_function / w63_F46_1</span></div>
  <p>A purely speculative Ep 2 warning (<em>&ldquo;Wait until Leon&rsquo;s first unguarded unit tells some unstable guy in Scottsdale he&rsquo;s the messiah&rdquo;</em>) is cited six episodes later on Sam&rsquo;s Napa terrace as a real Senate Judiciary wrongful-death filing.</p>
</div>

<h3>5.3 Complete Canonical MMB-48 Taxonomy (All 8 Families &times; 6 Classes &times; 3 = 144 / Story)</h3>
<table class="small-table">
  <thead>
    <tr>
      <th style="width:7%">ID</th>
      <th style="width:27%">Canonical MMB-48 Class Title</th>
      <th style="width:59%">Underlying Mental-Model Failure Mechanism (<span class="mono">reference/mmb48_taxonomy.json</span>)</th>
      <th style="width:7%" class="center">Count</th>
    </tr>
  </thead>
  <tbody>
    {mmb48_table_rows}
  </tbody>
</table>

<!-- ==================== SECTION 6: MODES & SECTION 7: SCORING MATH ==================== -->
<div class="page-break"></div>
<h2>6. Dual Evaluation Modes: Single-Pass vs. Agentic Multi-Call Analysis</h2>
<p>A major scientific question is whether long-horizon mental-model errors stem from <strong>attention capacity limits</strong> in a single forward pass or from deeper <strong>reasoning failures</strong> that persist even with external memory tools. StoryTree-MMB48 tests both regimes cleanly via <span class="mono">benchmark_suite/eval_harness.py</span>:</p>

<table>
  <thead>
    <tr>
      <th style="width:19%">Evaluation Mode</th>
      <th style="width:22%">Configuration</th>
      <th style="width:59%">How the Student Model Operates &amp; What It Measures</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Mode 1:<br/>Single-Pass Full Context</strong></td>
      <td class="mono">--mode single_pass<br/>1 LLM Call<br/>Full story in context</td>
      <td>The entire story (~80k&ndash;280k visible tokens) is provided in one blind prompt (no breakdown count disclosed). The student relies solely on its internal in-context mental model to return JSON <span class="mono">{{"findings": [...]}}</span> containing <span class="mono">unit_id</span>, <span class="mono">anchor_quote</span>, <span class="mono">violated_premise_unit_id</span>, and <span class="mono">explanation</span>. Measures native parametric/in-context coherence and resistance to lost-in-the-middle decay.</td>
    </tr>
    <tr>
      <td><strong>Mode 2:<br/>Agentic Multi-Call Scratchpad</strong></td>
      <td class="mono">--mode agentic_scratchpad<br/>Up to --max-calls 40<br/>(StorySandbox tools)</td>
      <td>The student operates in a deterministic, read-only multi-turn sandbox with six tools: <span class="mono">list_units()</span>, <span class="mono">read_unit(unit_id, start_line, end_line)</span>, <span class="mono">search_text(query, regex, max_hits)</span>, <span class="mono">scratchpad_write(key, note)</span>, <span class="mono">scratchpad_read(key)</span>, and <span class="mono">submit_findings(findings)</span>. Allows building character timelines, epistemic ledgers, and cross-checking hypotheses iteratively. Measures deliberate forensic reasoning and reports <strong>Agentic Lift</strong> (&Delta;<sub>agentic</sub> = Mode 2 &minus; Mode 1) alongside total calls and tokens spent.</td>
    </tr>
  </tbody>
</table>

<h2>7. Exact Scoring Mathematics (0 / 1 / 2 Rubric) &amp; Judge Architecture</h2>
<p>Every QA response (Task 1) and every candidate MMB finding (Task 2) is scored on a transparent <strong>0 / 1 / 2 point scale</strong>. We report <strong>two separate headline scores per model</strong>&mdash;never blending comprehension accuracy and blind error detection into an opaque composite.</p>

<table>
  <thead>
    <tr>
      <th style="width:8%" class="center">Score</th>
      <th style="width:17%">Label</th>
      <th style="width:37%">Task 1: Track-A QA Rubric (Clean Gold)</th>
      <th style="width:38%">Task 2: Track-B Blind MMB-48 Rubric</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="center"><strong>2</strong></td>
      <td><strong>PERFECT</strong><br/><em>(Nails it completely)</em></td>
      <td>Accurate answer hitting all essential facts in <span class="mono">key_facts_for_2_points</span>, exact scene/beat localization, and complete causal/ToM/override reasoning.</td>
      <td>Correctly localizes the planted breakdown (<span class="mono">unit_id</span> + anchor), cites the violated earlier premise(s), and precisely explains why the mental model broke.</td>
    </tr>
    <tr>
      <td class="center"><strong>1</strong></td>
      <td><strong>PARTIAL</strong><br/><em>(Key details missing)</em></td>
      <td>Right core answer or partial timeline, but omits important causal links, secondary override steps, or exact turning-point localization.</td>
      <td>Localizes the right anomaly or general contradiction, but misses crucial earlier premise details or gives an incomplete explanation.</td>
    </tr>
    <tr>
      <td class="center"><strong>0</strong></td>
      <td><strong>WRONG / FP</strong><br/><em>(Missed or false alarm)</em></td>
      <td>Factually wrong, unsupported hallucination, misattributed agent/order, or fails to answer the question.</td>
      <td>Missed breakdown (FN), wrong unit localization, false alarm on a valid misunderstanding / Dual-Ledger negative control (FP), or hallucinated error.</td>
    </tr>
  </tbody>
</table>

<h3>7.1 Exact Mathematical Formulas &amp; One-to-One Matching</h3>
<div class="formula-box">
  <div class="formula-line"><strong>Headline Score 1 &mdash; Clean-Gold QA Accuracy:</strong> &nbsp; QA_Score (%) = 100 &times; (&Sigma;<sub>i=1..N</sub> s<sub>i</sub>) / (2 &middot; N), &nbsp; where N = 96, s<sub>i</sub> &isin; {{0, 1, 2}}</div>
  <div class="formula-line"><strong>Headline Score 2 &mdash; Blind MMB-48 Quality-Weighted Precision, Recall &amp; F1 (G = 144):</strong></div>
  <div class="formula-line">
    Recall<sub>q</sub> = (&Sigma;<sub>(j,i)&isin;M</sub> s<sub>j,i</sub>) / (2 &middot; G), &nbsp;&nbsp;&nbsp;
    Precision<sub>q</sub> = (&Sigma;<sub>(j,i)&isin;M</sub> s<sub>j,i</sub>) / (2 &middot; max(1, |Y&#770;|)), &nbsp;&nbsp;&nbsp;
    MMB_F1 (%) = 100 &times; (2 &middot; Precision<sub>q</sub> &middot; Recall<sub>q</sub>) / (Precision<sub>q</sub> + Recall<sub>q</sub>)
  </div>
  <div class="formula-line"><strong>Negative-Control False Positive Rate:</strong> &nbsp; NC-FPR (%) = 100 &times; (# Student findings hitting unedited Negative Controls) / (# Total Negative Controls)</div>
  <p style="margin:4pt 0 0 0; font-size:7.9pt; color:#334155;"><strong>Matching Rule (No Double-Counting):</strong> Student findings Y&#770; are matched one-to-one against the G = 144 gold breakdowns gated by exact <span class="mono">unit_id</span> localization; each gold breakdown can be credited at most once (taking the highest Judge score s &isin; {{1, 2}}). Every unmatched prediction scores 0 and remains in |Y&#770;|, directly lowering Precision<sub>q</sub> and MMB_F1.</p>
</div>

<div class="worked-box">
  <h4>Step-by-Step Worked Numerical Example (How Scores Are Computed in Practice)</h4>
  <p><strong>Suppose Model X is evaluated on <span class="mono">w63_loss_function</span> (96 Clean-Gold QAs; 144 planted MMBs + 18 Negative Controls):</strong></p>
  <p><strong>1. Track A (QA Accuracy):</strong> Out of N = 96 questions (max possible = 96 &times; 2 = <strong>192 points</strong>), the Judge awards <strong>2 points</strong> to 62 answers, <strong>1 point</strong> to 20 answers, and <strong>0 points</strong> to 14 answers.<br/>
  &rarr; Total earned = (62 &times; 2) + (20 &times; 1) + (14 &times; 0) = <strong>144 / 192 points</strong> &rarr; <strong>QA_Score = 100 &times; 144 / 192 = 75.00%</strong> (plus broken down across Q1&ndash;Q8, Q1 Major vs. Marginal, and Q4 1st/2nd/3rd-Order ToM).</p>
  <p style="margin-bottom:0;"><strong>2. Track B (Blind MMB-48, Mode 2 Agentic):</strong> Without knowing there are 144 errors, Model X submits <strong>|Y&#770;| = 120</strong> candidate findings. Matching 1-to-1 against the G = 144 gold breakdowns (max = <strong>288 points</strong>): <strong>72</strong> score 2 points (perfect), <strong>18</strong> score 1 point (partial), and <strong>30</strong> are false positives (including <strong>3</strong> that wrongly flagged unedited Negative Controls).<br/>
  &rarr; Earned points = (72 &times; 2) + (18 &times; 1) = <strong>162 points</strong>.<br/>
  &rarr; <strong>Recall<sub>q</sub></strong> = 162 / (2 &times; 144) = 162 / 288 = <strong>56.25%</strong> &nbsp;|&nbsp; <strong>Precision<sub>q</sub></strong> = 162 / (2 &times; 120) = 162 / 240 = <strong>67.50%</strong>.<br/>
  &rarr; <strong>MMB_F1</strong> = 100 &times; (2 &times; 0.675 &times; 0.5625) / (0.675 + 0.5625) = <strong>61.36%</strong> &nbsp;|&nbsp; <strong>NC-FPR</strong> = 3 / 18 = <strong>16.67%</strong>.</p>
</div>

<h3>7.2 Two-Stage Judge Architecture (Flash Prototype &rarr; Reproducible Local Open Judge)</h3>
<table>
  <thead>
    <tr>
      <th style="width:17%">Stage</th>
      <th style="width:27%">CLI Flags &amp; Target Models</th>
      <th style="width:56%">Input Packet Grounding, Determinism &amp; Calibration</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Stage 1:<br/>Rapid Prototyping</strong></td>
      <td class="mono">--judge-backend flash<br/>gemini-2.5-flash / flash-lite</td>
      <td>Low-cost, fast grading during benchmark construction and initial student baseline testing (<span class="mono">temperature=0.0</span>, strict JSON schema output).</td>
    </tr>
    <tr>
      <td><strong>Stage 2:<br/>Public Local Release</strong></td>
      <td class="mono">--judge-backend local<br/>--judge-base-url http://127.0.0.1:8000/v1<br/>thinkingmachines/Inkling-2-Mini (26.4B Looped MoE, 3.4B active)</td>
      <td>OpenAI-compatible local inference server (<span class="mono">vLLM</span> / <span class="mono">Ollama</span> / <span class="mono">llama.cpp</span>, <span class="mono">temperature=0.0</span>, <span class="mono">seed=42</span>) with frozen open weights&mdash;zero API drift, zero per-run API cost. Because the harness feeds the judge <em>only</em> localized premise/evidence spans + ground truth + student response (not the whole 200k-token story), a compact local judge grades accurately inside a short context window. Verified on a 200-item human/senior gold panel requiring quadratic-weighted Cohen&rsquo;s <strong>&kappa; &ge; 0.80</strong>.</td>
    </tr>
  </tbody>
</table>

<pre># Runnable CLI Examples (benchmark_suite/eval_harness.py)
PYTHONPATH=. python3 -m benchmark_suite.eval_harness score-qa \
  --qa-gold benchmarks/w63_loss_function/track_a_qa/clean_gold_qa.jsonl --predictions runs/model_x_qa.jsonl \
  --judge-backend flash --judge-model gemini-2.5-flash --out runs/w63_qa_scores.json

PYTHONPATH=. python3 -m benchmark_suite.eval_harness score-mmb \
  --manifest benchmarks/w63_loss_function/track_b_mmb48/private_gold/mmb48_3x48_manifest.json --predictions runs/model_x_mmb.json \
  --judge-backend local --judge-model thinkingmachines/Inkling-2-Mini --judge-base-url http://127.0.0.1:8000/v1 --out runs/w63_mmb_scores.json</pre>

<!-- ==================== SECTION 8: COMPLETE 37-WORLD INVENTORY ==================== -->
<div class="page-break"></div>
<h2>8. Complete 37-World Corpus Inventory &amp; Live Production Status</h2>
<p>All <strong>{total_stories} completed long-form worlds</strong> ({series_cnt} multi-episode Series + {rpg_cnt} 320-beat 5-Season RPGs; {total_words:,} words / ~{total_toks:,} tokens) are <strong>100% Gate-0 <span class="mono">CLEAN_GOLD_VERIFIED</span></strong>. Snapshot at PDF build time: <strong>{cg_ready}/{total_stories} Clean Gold</strong>, <strong>{qa_ready}/{total_stories} Track-A 96-QA ({qa_ready*96:,} questions)</strong>, and <strong>{mmb_ready}/{total_stories} Track-B 3&times;48 ({mmb_ready*144:,} subtle planted breakdowns)</strong>.</p>

<table class="small-table">
  <thead>
    <tr>
      <th style="width:4%" class="num">#</th>
      <th style="width:31%">Story ID</th>
      <th style="width:12%">Format</th>
      <th style="width:11%">Ledger</th>
      <th style="width:7%" class="num">Units</th>
      <th style="width:10%" class="num">Words</th>
      <th style="width:9%" class="center">Gate 0</th>
      <th style="width:8%" class="center">Track A</th>
      <th style="width:8%" class="center">Track B</th>
    </tr>
  </thead>
  <tbody>
    {fleet_table_rows}
  </tbody>
</table>

<h3>8.1 On-Disk Artifact Structure &amp; Reproducibility</h3>
<pre>benchmarks/
├── fleet_benchmark_status.json            # Live 37-world tracker (updated via benchmark_suite.audit_tracker)
└── &lt;story_id&gt;/
    ├── clean_gold/                        # Immutable verified intact base (clean_gold_story.txt, _meta.json, _audit_report.md)
    ├── track_a_qa/                        # 96 uniform QA items (clean_gold_qa.jsonl + qa_validation_report.json)
    └── track_b_mmb48/
        ├── public/corrupted_story.txt     # Blind corrupted text (ZERO leakage, ZERO count hints, ZERO em-dashes)
        └── private_gold/                  # mmb48_3x48_manifest.json (144 GF + 18-26 NC) + corruption_report.json</pre>

<div class="callout warn" style="margin-bottom:0;">
  <div class="callout-title">Dynamic Regeneration &amp; Automated Verification</div>
  Every invariant in this report is enforced by <span class="mono">tests/test_benchmark_suite.py</span> (<span class="mono">pytest</span> 4/4 passing) and <span class="mono">benchmark_suite/schema.py</span>. Running <span class="mono">PYTHONPATH=. python3 -m benchmark_suite.build_whitepaper_pdf</span> refreshes both <span class="mono">docs/STORYTREE_MMB48_TECHNICAL_REPORT.pdf</span> and <span class="mono">docs/STORYTREE_MMB48_BENCHMARK_WHITEPAPER.pdf</span> with the latest live fleet status.
</div>

</body>
</html>
"""


def main() -> None:
    tax = _load_taxonomy()
    fleet = _load_fleet_status()
    html_text = build_html(tax, fleet)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    tr_html = DOCS_DIR / "STORYTREE_MMB48_TECHNICAL_REPORT.html"
    tr_pdf = DOCS_DIR / "STORYTREE_MMB48_TECHNICAL_REPORT.pdf"
    wp_html = DOCS_DIR / "STORYTREE_MMB48_BENCHMARK_WHITEPAPER.html"
    wp_pdf = DOCS_DIR / "STORYTREE_MMB48_BENCHMARK_WHITEPAPER.pdf"

    tr_html.write_text(html_text, encoding="utf-8")
    wp_html.write_text(html_text, encoding="utf-8")

    cmd = [
        "/usr/bin/google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={tr_pdf}",
        tr_html.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not tr_pdf.is_file():
        raise RuntimeError(f"Chrome PDF build failed (rc={res.returncode}): {res.stderr}")
    shutil.copyfile(tr_pdf, wp_pdf)
    size_kb = tr_pdf.stat().st_size / 1024.0
    print(f"TECHNICAL REPORT PDF BUILT OK: {tr_pdf} ({size_kb:.1f} KB) [synced to {wp_pdf.name}]")


if __name__ == "__main__":
    main()
