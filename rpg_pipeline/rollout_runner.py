"""Long-Form Text-RPG Rollout Runner (500k-700k Visible Tokens / ~1M Tokens with Thinking).

Supports TWO execution modes:
1. `--mode api`: Autonomous dual-agent loop (PlayerPersona Agent <-> Storyteller v2 Engine)
   over OpenAI-compatible / Anthropic / Gemini / local vLLM endpoints with sliding-window
   deterministic state injection, post-turn validation, and monotonic repair.
2. `--mode subagent-pack`: Generates self-contained checkpointed Session/Chunk Handoff Packs
   for running 25-40 beats per autonomous subagent / Antigravity / Claude Code / Codex CLI
   session over a flat-rate subscription, then folding each completed chunk deterministically.

Also exports:
- Clean Human-Readable Screenplay (`.fountain`) with inline state markers optionally stripped
- Multi-Hop, State-Change, Latent-Cognitive-State (ToM), and Conditional-Trigger Benchmark QA (`.jsonl`)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from orchestrator.api_client import LLMClient, extract_json_object
from rpg_pipeline.player_personas import PERSONA_LIBRARY
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat

PROMPT_V2_PATH = Path("/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt")


def load_storyteller_system_prompt() -> str:
    if PROMPT_V2_PATH.exists():
        return PROMPT_V2_PATH.read_text(encoding="utf-8")
    local_copy = Path(__file__).resolve().parent / "prompts" / "storyteller_system_v2.txt"
    return local_copy.read_text(encoding="utf-8")


def estimate_token_budget(target_visible_tokens: int = 600_000, avg_visible_words_per_beat: int = 420) -> dict[str, Any]:
    """Compute exact beat & session chunk budgets for 500k-700k visible (~1M total) token rollouts."""
    avg_visible_tokens = int(avg_visible_words_per_beat * 1.33)
    # Observed empirical ratio in rich structured RPGs: ~0.65:1 planning/thinking : visible prose
    avg_reasoning_tokens = int(avg_visible_tokens * 0.65)
    beats_needed = max(1, round(target_visible_tokens / avg_visible_tokens))
    total_with_thinking = beats_needed * (avg_visible_tokens + avg_reasoning_tokens)
    chunks_30_beats = max(1, round(beats_needed / 30))
    return {
        "target_visible_tokens": target_visible_tokens,
        "avg_visible_words_per_beat": avg_visible_words_per_beat,
        "avg_visible_tokens_per_beat": avg_visible_tokens,
        "avg_thinking_and_notes_tokens_per_beat": avg_reasoning_tokens,
        "estimated_beats_needed": beats_needed,
        "estimated_total_tokens_with_thinking": total_with_thinking,
        "recommended_subagent_chunks_at_30_beats": chunks_30_beats,
        "constant_prompt_input_tokens_per_beat": "~12,000-18,000 (sliding K=6 recent beats + folded world/trigger state)",
    }


def export_human_screenplay(engine: RPGStateEngine, out_path: Path, *, include_state_annotations: bool = False) -> dict[str, Any]:
    """Compile the entire multi-hundred-beat RPG rollout into a readable human screenplay."""
    lines = [
        f"TITLE: {engine.title.upper()}",
        f"CREDIT: Generated via Long-Form StoryTree Interactive RPG Rollout Pipeline ({engine.beat_count} Beats)",
        "=" * 78,
        "",
    ]
    total_words = 0
    for b in engine.beat_log:
        lines.append(f"/* BEAT {b['beat_id']:04d} | {b['in_world_timestamp']} | {b['scene_title']} */")
        if b["player_input"]:
            lines.append(f"[[ PLAYER MOVE: {b['player_input']} ]]")
            lines.append("")
        script_txt = (b["beat_json"].get("screenplay_beat") or {}).get("script", "") if include_state_annotations else b["clean_script"]
        lines.append(script_txt.strip())
        lines.append("")
        total_words += len(b["clean_script"].split())

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return {"out_path": str(out_path), "beats": engine.beat_count, "visible_words": total_words, "approx_visible_tokens": int(total_words * 1.33)}


def export_benchmark_qa(engine: RPGStateEngine, out_jsonl: Path) -> dict[str, Any]:
    """Extract Multi-Hop, State-Change, Latent-Cognitive-State, and Conditional-Trigger QA pairs from folded rollout ground truth."""
    qa_items: list[dict[str, Any]] = []
    qid = 1

    # 1. State-Change & Multi-Hop Entity Trajectory QA
    for eid, ent in engine.entities.items():
        hist = ent.get("history") or []
        if len(hist) >= 2:
            first, last = hist[0], hist[-1]
            qa_items.append({
                "qa_id": f"rpg_qa_{qid:04d}",
                "category": "multi_hop_state_change",
                "target_entity": eid,
                "evidence_beats": [first["beat_id"], last["beat_id"]],
                "question": f"How did {eid}'s state evolve between Beat {first['beat_id']} ({first['timestamp']}) and Beat {last['beat_id']} ({last['timestamp']}), and what caused the shift?",
                "ground_truth": {"initial_change": first, "final_change": last, "current_folded_state": ent.get("state", {})},
            })
            qid += 1

    # 2. Conditional Trigger & Behavioral Effect QA
    for tid, tr in engine.triggers.items():
        if tr.history or tr.last_fired_at_beat is not None:
            qa_items.append({
                "qa_id": f"rpg_qa_{qid:04d}",
                "category": "conditional_trigger_and_effect",
                "trigger_id": tid,
                "targets": tr.targets,
                "evidence_beats": [b for b in [tr.planted_at_beat, tr.last_fired_at_beat] if b is not None],
                "question": (
                    f"What exact conditions, exceptions, and behavioral effects govern `{tr.name}` ({tid}) on {', '.join(tr.targets)}, "
                    f"and how did its status evolve by Beat {engine.beat_count}?"
                ),
                "ground_truth": tr.to_dict(),
            })
            qid += 1

    # 3. Latent Cognitive State / Theory-of-Mind / Surface-vs-Hidden Emotion QA
    for b in engine.beat_log:
        csim = (b["beat_json"].get("character_simulations") or {}).get("present_characters") or []
        wkw = (b["beat_json"].get("author_simulation") or {}).get("who_knows_what") or {}
        for ch in csim:
            cid = ch.get("character_id", "")
            if cid == engine.pc_id:
                continue
            emo = ch.get("emotions") or {}
            if isinstance(emo, list) and len(emo) >= 2:
                surf_emo, hid_emo = str(emo[0]), str(emo[1])
            elif isinstance(emo, dict):
                surf_emo = emo.get("surface_emotion")
                hid_emo = emo.get("hidden_underlying_emotion")
            else:
                surf_emo, hid_emo = None, None
            if surf_emo and hid_emo:
                qa_items.append({
                    "qa_id": f"rpg_qa_{qid:04d}",
                    "category": "latent_cognitive_and_emotional_state",
                    "target_entity": cid,
                    "evidence_beats": [b["beat_id"]],
                    "question": (
                        f"During Beat {b['beat_id']} ('{b['scene_title']}'), what emotion was {cid} displaying on the surface "
                        f"versus hiding underneath, what unconscious effect was pushing them, and what did they falsely believe or conceal?"
                    ),
                    "ground_truth": {
                        "surface_emotion": surf_emo,
                        "hidden_underlying_emotion": hid_emo,
                        "unconscious_effects": ch.get("unconscious_effects"),
                        "intentions": ch.get("intentions"),
                        "fog_of_war": wkw.get(cid, {}),
                    },
                })
                qid += 1

    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    with out_jsonl.open("w", encoding="utf-8") as f:
        for item in qa_items:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    return {"out_path": str(out_jsonl), "total_qa_items": len(qa_items)}


def generate_subagent_handoff_pack(
    engine: RPGStateEngine,
    persona_id: str,
    chunk_index: int,
    beats_per_chunk: int,
    out_path: Path,
) -> Path:
    """Emit a self-contained Subscription/Subagent Handoff Pack for running 25-40 beats per subagent."""
    persona = PERSONA_LIBRARY[persona_id]
    brief = engine.build_turn_context_brief(recent_k=6)
    content = f"""# Subagent Rollout Handoff Pack — Chunk {chunk_index:02d}

- **Scenario:** `{engine.scenario_id}` — *{engine.title}*
- **Beat Window:** Beat `{engine.beat_count + 1}` → Beat `{engine.beat_count + beats_per_chunk}` (`{beats_per_chunk}` beats)
- **Player Persona:** `{persona.persona_id}` ({persona.label})
- **Current Deterministic World Clock:** `{brief['current_clock_iso']}` ({brief['current_day_label']})

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `{beats_per_chunk}` sequential beats alternating:
   - **Player Move** strictly in-persona (`{persona.persona_id}`): {persona.system_instruction}
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{{"state_change": ...}}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `{beats_per_chunk}` JSON beats to `chunk_{chunk_index:02d}_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `{chunk_index + 1:02d}`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat {engine.beat_count})

```json
{json.dumps(brief, indent=2, ensure_ascii=False)}
```
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")
    return out_path


def run_api_rollout(
    *,
    scenario_seed: dict[str, Any],
    persona_id: str,
    beats: int,
    out_dir: Path,
    storyteller_client: LLMClient,
    player_client: LLMClient | None = None,
    max_repairs: int = 3,
) -> dict[str, Any]:
    """Execute an autonomous N-beat dual-agent rollout over LLM APIs with deterministic state folding."""
    engine = RPGStateEngine(scenario_seed)
    persona = PERSONA_LIBRARY[persona_id]
    sys_story = load_storyteller_system_prompt()
    p_client = player_client or storyteller_client

    for step in range(beats):
        brief = engine.build_turn_context_brief(recent_k=6)
        if step == 0 and scenario_seed.get("opening_player_move"):
            player_move = scenario_seed["opening_player_move"]
        else:
            last_handoff = (engine.beat_log[-1]["beat_json"].get("player_handoff") or {}) if engine.beat_log else {}
            p_resp = p_client.complete(
                system_prompt=persona.system_instruction,
                user_prompt=(
                    f"CURRENT SCENARIO STATE (PC={engine.pc_name}, clock={brief['current_clock_iso']}):\n"
                    f"Active Triggers: {json.dumps(brief['active_triggers_preflight'], ensure_ascii=False)}\n"
                    f"Recent Beats: {json.dumps(brief['recent_beats'][-3:], ensure_ascii=False)}\n"
                    f"Immediate Dilemma: {json.dumps(last_handoff, ensure_ascii=False)}\n\n"
                    f"Output ONLY your next in-character player move or rule intervention (2-5 sentences)."
                ),
                temperature=0.8,
                max_tokens=512,
                json_mode=False,
            )
            player_move = p_resp.text.strip()

        user_prompt = (
            f"DETERMINISTIC STATE & PRE-FLIGHT TRIGGER BRIEF:\n{json.dumps(brief, indent=2, ensure_ascii=False)}\n\n"
            f"PLAYER INPUT FOR BEAT {engine.beat_count + 1}:\n{player_move}"
        )
        s_resp = storyteller_client.complete(system_prompt=sys_story, user_prompt=user_prompt, json_mode=True)
        beat_json = extract_json_object(s_resp.text)
        v_res = validate_beat(beat_json, engine, player_input=player_move)

        for _ in range(max_repairs):
            if v_res.ok:
                break
            rep_prompt = (
                f"Your beat JSON failed deterministic validation:\n" + "\n".join(f"- {e}" for e in v_res.errors)
                + f"\n\nReturn the COMPLETE repaired JSON beat.\nPREVIOUS:\n{json.dumps(beat_json, ensure_ascii=False)}"
            )
            r2 = storyteller_client.complete(system_prompt=sys_story, user_prompt=rep_prompt, json_mode=True)
            cand = extract_json_object(r2.text)
            cand_v = validate_beat(cand, engine, player_input=player_move)
            if len(cand_v.errors) < len(v_res.errors):
                beat_json, v_res = cand, cand_v

        engine.apply_beat(player_move, beat_json)
        if (step + 1) % 5 == 0 or step == beats - 1:
            engine.save_checkpoint(out_dir)

    sp_info = export_human_screenplay(engine, out_dir / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, out_dir / "benchmark_qa.jsonl")
    return {"status": "completed", "beats": engine.beat_count, "screenplay": sp_info, "benchmark_qa": qa_info}


def main() -> None:
    ap = argparse.ArgumentParser(description="Long-Form Text-RPG Rollout Pipeline (API & Subscription Subagent Modes)")
    ap.add_argument("--mode", choices=["budget", "subagent-pack", "api"], default="budget")
    ap.add_argument("--target-visible-tokens", type=int, default=600_000)
    ap.add_argument("--persona", choices=sorted(PERSONA_LIBRARY.keys()), default="systems_trickster_admin")
    ap.add_argument("--scenario", default=None, help="Path to scenario_seed.json")
    ap.add_argument("--beats", type=int, default=30)
    ap.add_argument("--out-dir", default="runs/rpg_rollout_demo")
    ap.add_argument("--provider", default="openai_compat", choices=["openai_compat", "anthropic", "gemini"])
    ap.add_argument("--model", default="anthropic/claude-sonnet-4")
    ap.add_argument("--base-url", default=None)
    args = ap.parse_args()

    if args.mode == "budget":
        print(json.dumps(estimate_token_budget(args.target_visible_tokens), indent=2))
        return

    if not args.scenario:
        ap.error("--scenario is required for subagent-pack and api modes")
    seed = json.loads(Path(args.scenario).read_text(encoding="utf-8"))

    if args.mode == "subagent-pack":
        eng = RPGStateEngine(seed)
        out = generate_subagent_handoff_pack(eng, args.persona, 1, args.beats, Path(args.out_dir) / "chunk_01_handoff.md")
        print(f"Wrote subagent handoff pack: {out}")
    elif args.mode == "api":
        client = LLMClient(provider=args.provider, model=args.model, base_url=args.base_url)
        res = run_api_rollout(scenario_seed=seed, persona_id=args.persona, beats=args.beats, out_dir=Path(args.out_dir), storyteller_client=client)
        print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
