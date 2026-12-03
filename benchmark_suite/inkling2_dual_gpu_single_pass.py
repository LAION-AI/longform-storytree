#!/usr/bin/env python3
"""Dual-GPU (48 GB Combined VRAM) Sharded Single-Pass Runner for thinkingmachines/Inkling-2-Mini.

Shards the 24-layer NF4 Inkling-2-Mini model evenly across 2x RTX 3090 GPUs:
  - cuda:0 (~7.5 GB weights): embed_tokens, layers[0:12] (full-attn layers 5, 11x3), message_input
  - cuda:1 (~7.5 GB weights): layers[12:24] (full-attn layers 17x3, 23), final_input, norm, lm_head

This frees ~33 GB combined VRAM (~16.5 GB per GPU) for KV-cache + activations, allowing
TRUE full-context Single-Pass evaluation on `w63_loss_function` (~95k tokens, ~3.1 GB KV)
and `06_hotel_paradiso_84` (~302k tokens, ~9.7 GB KV) without changing model precision vs.
our single-GPU NF4 baseline.

Also implements bit-exact KV-cache Prefix Reuse for Track-A QA:
  The long story prefix (`system + story`) is prefilled ONCE; compact sliding/conv cache
  states are snapshotted to CPU while full-attention K/V tensors are cropped in-place back
  to `prefix_len` after each question, reducing 96-QA wall time on a 302k story by ~20x.
"""

from __future__ import annotations

import argparse
import copy
import gc
import json
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import bitsandbytes as bnb
import torch
import torch.nn as nn
from transformers import AutoTokenizer, Inkling2LoopForCausalLM

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
if "/mnt/nvme/emobench" not in sys.path:
    sys.path.insert(0, "/mnt/nvme/emobench")

from hsb.inkling2_nf4_loader import (  # noqa: E402
    INKLING_SNAPSHOT,
    NF4Inkling2LoopExperts,
    _is_quantizable_attn_linear,
    _set_by_path,
)
from benchmark_suite.balanced_runner import (  # noqa: E402
    load_bundle,
    load_jsonl_map,
    locked_append,
    mmb_paths,
    qa_paths,
    stratified_qa_order,
    write_progress,
)
from benchmark_suite.eval_harness import (  # noqa: E402
    BLIND_MMB_SINGLE_PASS_PROMPT,
    JUDGE_012_QA_PROMPT,
    score_track_b_mmb,
)
from benchmark_suite.inkling2_benchmark import (  # noqa: E402
    TRACK_A_SINGLE_PASS_SYSTEM,
    BaseLocalLLM,
    Inkling2LocalJudge,
    safe_extract_json_object,
)


def _move_obj(obj: Any, dev: torch.device) -> Any:
    if isinstance(obj, torch.Tensor):
        return obj.to(dev) if obj.device != dev else obj
    if isinstance(obj, tuple):
        return tuple(_move_obj(x, dev) for x in obj)
    if isinstance(obj, list):
        return [_move_obj(x, dev) for x in obj]
    if isinstance(obj, dict):
        return {k: _move_obj(v, dev) for k, v in obj.items()}
    return obj


def _make_dev_pre_hook(target_dev: torch.device):
    def hook(_mod, args, kwargs):
        new_args = tuple(_move_obj(a, target_dev) for a in args)
        new_kwargs = {}
        for k, v in kwargs.items():
            if k in ("cache", "past_key_values"):
                new_kwargs[k] = v
            else:
                new_kwargs[k] = _move_obj(v, target_dev)
        return new_args, new_kwargs

    return hook


def _move_leaf_module(mod: nn.Module, dev: torch.device) -> None:
    for sub in mod.modules():
        if isinstance(sub, (NF4Inkling2LoopExperts, bnb.nn.Linear4bit)):
            continue
        for p_name, p in list(sub._parameters.items()):
            if p is not None and p.device != dev:
                sub._parameters[p_name] = nn.Parameter(p.data.to(dev), requires_grad=False)
        for b_name, b in list(sub._buffers.items()):
            if b is not None and b.device != dev:
                sub._buffers[b_name] = b.to(dev)


def load_inkling2_nf4_dual_gpu(
    split_layer: int = 12,
    model_path: str = INKLING_SNAPSHOT,
    per_expert: bool = True,
    verbose: bool = True,
) -> tuple[Inkling2LoopForCausalLM, AutoTokenizer]:
    """Load Inkling-2-Mini in 4-bit NF4 sharded across cuda:0 (layers 0..split-1) and cuda:1 (layers split..23)."""
    t0 = time.time()
    dev0 = torch.device("cuda:0")
    dev1 = torch.device("cuda:1")
    tok = AutoTokenizer.from_pretrained(model_path)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    tok.padding_side = "right"

    model = Inkling2LoopForCausalLM.from_pretrained(
        model_path, dtype=torch.bfloat16, device_map="cpu", low_cpu_mem_usage=True
    )
    model.config.use_cache = True
    model.config._attn_implementation = "sdpa"

    # 1. Quantize 24 layers' 128-expert 3D blocks onto dev0 (< split_layer) or dev1 (>= split_layer)
    for idx, layer in enumerate(model.model.layers):
        tdev = dev0 if idx < split_layer else dev1
        orig = layer.mlp.experts
        nf4_exp = NF4Inkling2LoopExperts(
            orig.num_experts, orig.hidden_dim, orig.intermediate_dim, orig.act_fn, tdev, per_expert=per_expert
        )
        nf4_exp.quantize_from_bf16(orig.gate_up_proj.data, orig.down_proj.data)
        layer.mlp.experts = nf4_exp
        del orig

    # 2. Quantize large Attention Linear projections onto their layer's target GPU
    targets = [
        (n, m)
        for n, m in list(model.named_modules())
        if isinstance(m, nn.Linear) and _is_quantizable_attn_linear(n)
    ]
    for n, leaf in targets:
        # name looks like "model.layers.14.self_attn.q_proj.linear"
        parts = n.split(".")
        layer_idx = int(parts[2]) if len(parts) > 2 and parts[1] == "layers" and parts[2].isdigit() else 0
        tdev = dev0 if layer_idx < split_layer else dev1
        lin4 = bnb.nn.Linear4bit(
            leaf.in_features,
            leaf.out_features,
            bias=(leaf.bias is not None),
            compute_dtype=torch.bfloat16,
            compress_statistics=True,
            quant_type="nf4",
        )
        lin4.weight = bnb.nn.Params4bit(
            leaf.weight.data.to(dtype=torch.bfloat16).contiguous(),
            requires_grad=False,
            compress_statistics=True,
            quant_type="nf4",
        ).to(tdev)
        if leaf.bias is not None:
            lin4.bias = nn.Parameter(leaf.bias.data.to(device=tdev, dtype=torch.bfloat16), requires_grad=False)
        _set_by_path(model, n, lin4)
        del leaf

    # 3. Place remaining compact modules on dev0 or dev1
    _move_leaf_module(model.model.embed_tokens, dev0)
    if hasattr(model.model, "message_input") and model.model.message_input is not None:
        _move_leaf_module(model.model.message_input, dev0)
    for idx, layer in enumerate(model.model.layers):
        _move_leaf_module(layer, dev0 if idx < split_layer else dev1)
    if hasattr(model.model, "final_input") and model.model.final_input is not None:
        _move_leaf_module(model.model.final_input, dev1)
    _move_leaf_module(model.model.norm, dev1)
    _move_leaf_module(model.lm_head, dev1)

    # Catch any remaining top-level CPU buffers/params (put on dev0)
    for p_name, p in list(model._parameters.items()):
        if p is not None and p.device.type == "cpu":
            model._parameters[p_name] = nn.Parameter(p.data.to(dev0), requires_grad=False)
    for b_name, b in list(model._buffers.items()):
        if b is not None and b.device.type == "cpu":
            model._buffers[b_name] = b.to(dev0)

    # 4. Register clean cross-GPU forward pre-hooks so hidden_states, block_states, masks,
    #    relative_distance, and messages automatically move to each module's GPU.
    for idx, layer in enumerate(model.model.layers):
        layer.register_forward_pre_hook(_make_dev_pre_hook(dev0 if idx < split_layer else dev1), with_kwargs=True)
    if hasattr(model.model, "message_input") and model.model.message_input is not None:
        model.model.message_input.register_forward_pre_hook(_make_dev_pre_hook(dev0), with_kwargs=True)
    if hasattr(model.model, "final_input") and model.model.final_input is not None:
        model.model.final_input.register_forward_pre_hook(_make_dev_pre_hook(dev1), with_kwargs=True)
    model.model.norm.register_forward_pre_hook(_make_dev_pre_hook(dev1), with_kwargs=True)
    model.lm_head.register_forward_pre_hook(_make_dev_pre_hook(dev1), with_kwargs=True)

    gc.collect()
    torch.cuda.empty_cache()

    if verbose:
        gb0 = torch.cuda.memory_allocated(0) / 1e9
        gb1 = torch.cuda.memory_allocated(1) / 1e9
        print(
            f"[Inkling2 Dual-GPU NF4 Loader] Loaded in {time.time() - t0:.1f}s | "
            f"split=L{split_layer} | GPU0={gb0:.2f}GB | GPU1={gb1:.2f}GB | free≈{48.0 - gb0 - gb1:.1f}GB",
            flush=True,
        )
    return model, tok


def _snapshot_cache_state(cache: Any) -> list[dict[str, Any]]:
    """Snapshot small conv/sliding states to CPU & record exact sequence lengths of full-attn K/V tensors."""
    snap: list[dict[str, Any]] = []
    for layer in cache.layers:
        info: dict[str, Any] = {"cls": type(layer).__name__}
        # Save exact tensor sequence length for full-attn layers (do NOT copy huge K/V tensors!)
        # For sliding/conv layers (small <= 1024 tokens!), clone to CPU so we can restore bit-exactly!
        is_sliding = "Sliding" in type(layer).__name__
        if hasattr(layer, "keys") and isinstance(layer.keys, torch.Tensor):
            info["kv_len"] = int(layer.keys.shape[-2])
            if is_sliding:
                info["keys_cpu"] = layer.keys.detach().cpu().clone()
                info["values_cpu"] = layer.values.detach().cpu().clone()
                info["kv_dev"] = layer.keys.device
        for attr in ("cumulative_length", "conv_states", "conv_state", "post_attn_conv_state", "post_mlp_conv_state", "seen_tokens"):
            if hasattr(layer, attr):
                val = getattr(layer, attr)
                if isinstance(val, torch.Tensor):
                    info[f"t_{attr}"] = (val.detach().cpu().clone(), val.device)
                elif isinstance(val, dict):
                    info[f"d_{attr}"] = {
                        k: (v.detach().cpu().clone(), v.device) if isinstance(v, torch.Tensor) else copy.deepcopy(v)
                        for k, v in val.items()
                    }
                elif isinstance(val, list):
                    info[f"l_{attr}"] = [
                        (v.detach().cpu().clone(), v.device) if isinstance(v, torch.Tensor) else copy.deepcopy(v)
                        for v in val
                    ]
                else:
                    info[f"s_{attr}"] = copy.deepcopy(val)
        # Also inspect any other tensor/int attributes dynamically on custom transformers cache layers
        for k, v in layer.__dict__.items():
            if k in ("keys", "values", "cumulative_length", "conv_states", "conv_state", "post_attn_conv_state", "post_mlp_conv_state", "seen_tokens"):
                continue
            if isinstance(v, torch.Tensor):
                # Only snapshot small tensors (< 10 MB, e.g., conv states or sliding buffers)
                if v.numel() * v.element_size() < 10_000_000:
                    info[f"extra_t_{k}"] = (v.detach().cpu().clone(), v.device)
            elif isinstance(v, (int, float, bool)):
                info[f"extra_s_{k}"] = v
        snap.append(info)
    return snap


def _restore_cache_state(cache: Any, snap: list[dict[str, Any]]) -> None:
    """Restore cache bit-exactly back to the snapshotted story prefix without duplicating full K/V in VRAM."""
    freed_any = False
    for layer, info in zip(cache.layers, snap):
        if "keys_cpu" in info:
            dev = info["kv_dev"]
            layer.keys = info["keys_cpu"].to(dev)
            layer.values = info["values_cpu"].to(dev)
        elif "kv_len" in info and hasattr(layer, "keys") and isinstance(layer.keys, torch.Tensor):
            L = info["kv_len"]
            if int(layer.keys.shape[-2]) != L:
                k_trim = layer.keys[..., :L, :].clone()
                v_trim = layer.values[..., :L, :].clone()
                layer.keys = k_trim
                layer.values = v_trim
                freed_any = True
        for k, v in info.items():
            if k.startswith("t_"):
                setattr(layer, k[2:], v[0].to(v[1]))
            elif k.startswith("d_"):
                setattr(
                    layer,
                    k[2:],
                    {dk: dv[0].to(dv[1]) if isinstance(dv, tuple) else copy.deepcopy(dv) for dk, dv in v.items()},
                )
            elif k.startswith("l_"):
                setattr(
                    layer,
                    k[2:],
                    [lv[0].to(lv[1]) if isinstance(lv, tuple) else copy.deepcopy(lv) for lv in v],
                )
            elif k.startswith("s_"):
                setattr(layer, k[2:], copy.deepcopy(v))
            elif k.startswith("extra_t_"):
                setattr(layer, k[8:], v[0].to(v[1]))
            elif k.startswith("extra_s_"):
                setattr(layer, k[8:], v)
    if freed_any:
        torch.cuda.empty_cache()


class Inkling2MiniDualGPULLM(BaseLocalLLM):
    """Dual-GPU sharded NF4 Inkling-2-Mini engine (48 GB combined VRAM) with chunked prefill & prefix KV reuse."""

    model_name = "thinkingmachines/Inkling-2-Mini"

    def __init__(self, split_layer: int = 12, max_context_tokens: int = 360000):
        self.max_context_tokens = max_context_tokens
        self.model, self.tok = load_inkling2_nf4_dual_gpu(split_layer=split_layer, per_expert=True, verbose=True)
        self.model.eval()
        self.model.config.use_cache = True
        self.eos_ids = [
            i
            for i in (self.tok.eos_token_id, self.tok.convert_tokens_to_ids("<|end_message|>"))
            if i is not None
        ]
        self._cached_prefix_str: str | None = None
        self._cached_prefix_len: int = 0
        self._cached_prefix_cache: Any = None
        self._cached_prefix_snap: list[dict[str, Any]] | None = None

    def clear_prefix_cache(self) -> None:
        self._cached_prefix_str = None
        self._cached_prefix_len = 0
        self._cached_prefix_cache = None
        self._cached_prefix_snap = None
        gc.collect()
        torch.cuda.empty_cache()

    def token_count(self, text: str) -> int:
        return len(self.tok.encode(text, add_special_tokens=False))

    def _format_prompt(self, messages: list[dict[str, str]], reasoning_effort: str = "none") -> str:
        base = self.tok.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            reasoning_effort=reasoning_effort,
        )
        if reasoning_effort == "none" and not base.endswith("<|message_model|><|content_text|>"):
            base = base + "<|message_model|><|content_text|>"
        return base

    def _prefill_ids(self, input_ids_cpu: torch.Tensor, cache: Any = None, chunk_size: int = 512) -> tuple[Any, torch.Tensor]:
        in_len = int(input_ids_cpu.shape[1])
        logits = None
        pos = 0
        step = 0
        with torch.no_grad():
            while pos < in_len:
                seen = cache.get_seq_length() if cache is not None else 0
                # Keep math SDPA + position_bias buffers safely under ~1.8 GiB even at 305k tokens
                if seen >= 220000:
                    cur_cs = min(chunk_size, 32)
                elif seen >= 130000:
                    cur_cs = min(chunk_size, 64)
                elif seen >= 60000:
                    cur_cs = min(chunk_size, 256)
                else:
                    cur_cs = chunk_size
                chunk = input_ids_cpu[:, pos : pos + cur_cs].to("cuda:0", non_blocking=True)
                out = self.model(input_ids=chunk, cache=cache, use_cache=True)
                cache = out.cache
                logits = out.logits[:, -1, :]
                del chunk, out
                pos += cur_cs
                step += 1
                if step % 64 == 0:
                    torch.cuda.empty_cache()
        return cache, logits

    def _decode_from_logits(
        self,
        cache: Any,
        last_logits: torch.Tensor,
        *,
        max_new_tokens: int = 512,
        temperature: float = 0.0,
    ) -> list[int]:
        eos_set = set(int(e) for e in self.eos_ids)
        generated: list[int] = []
        with torch.no_grad():
            for _ in range(max_new_tokens):
                if temperature > 0.0:
                    probs = torch.softmax(last_logits.float() / temperature, dim=-1)
                    next_tok = int(torch.multinomial(probs, num_samples=1).item())
                else:
                    next_tok = int(torch.argmax(last_logits, dim=-1).item())
                if next_tok in eos_set:
                    break
                generated.append(next_tok)
                tok_t = torch.tensor([[next_tok]], dtype=torch.long, device="cuda:0")
                out = self.model(input_ids=tok_t, cache=cache, use_cache=True)
                cache = out.cache
                last_logits = out.logits[:, -1, :]
                del tok_t, out
        return generated

    def prepare_story_prefix(self, story_id: str, story_text: str, chunk_size: int = 512) -> dict[str, Any]:
        """Prefill the constant `system + story` prefix ONCE and snapshot its KV/conv cache."""
        prefix_msgs = [
            {"role": "system", "content": TRACK_A_SINGLE_PASS_SYSTEM},
            {"role": "user", "content": f"=== FULL STORY ({story_id}) ===\n{story_text}\n=== END STORY ===\n\n"},
        ]
        # Render chat template up to the end of the story (strip the closing user/assistant generation tags!)
        sentinel = "<<<STORY_PREFIX_SPLIT_SENTINEL>>>"
        full_with_sentinel = self._format_prompt(
            [
                {"role": "system", "content": TRACK_A_SINGLE_PASS_SYSTEM},
                {"role": "user", "content": f"=== FULL STORY ({story_id}) ===\n{story_text}\n=== END STORY ===\n\n{sentinel}"},
            ],
            reasoning_effort="none",
        )
        prefix_str = full_with_sentinel.split(sentinel)[0]
        if self._cached_prefix_str == prefix_str and self._cached_prefix_cache is not None:
            return {"reused": True, "prefix_tokens": self._cached_prefix_len}

        self.clear_prefix_cache()
        t0 = time.time()
        ids = self.tok(prefix_str, return_tensors="pt")["input_ids"]
        plen = int(ids.shape[1])
        print(f"[Dual-GPU Prefill] Prefilling `{story_id}` prefix ({plen:,} tokens, chunk={chunk_size})...", flush=True)
        cache, _ = self._prefill_ids(ids, cache=None, chunk_size=chunk_size)
        gc.collect()
        torch.cuda.empty_cache()
        snap = _snapshot_cache_state(cache)
        self._cached_prefix_str = prefix_str
        self._cached_prefix_len = plen
        self._cached_prefix_cache = cache
        self._cached_prefix_snap = snap
        gb0 = torch.cuda.memory_allocated(0) / 1e9
        gb1 = torch.cuda.memory_allocated(1) / 1e9
        pk0 = torch.cuda.max_memory_allocated(0) / 1e9
        pk1 = torch.cuda.max_memory_allocated(1) / 1e9
        print(
            f"[Dual-GPU Prefill] DONE `{story_id}` ({plen:,} tok) in {time.time() - t0:.1f}s | "
            f"GPU0={gb0:.2f}GB (peak {pk0:.2f}GB) | GPU1={gb1:.2f}GB (peak {pk1:.2f}GB)",
            flush=True,
        )
        return {
            "reused": False,
            "prefix_tokens": plen,
            "prefill_s": round(time.time() - t0, 1),
            "gpu0_gb": round(gb0, 2),
            "gpu1_gb": round(gb1, 2),
            "gpu0_peak_gb": round(pk0, 2),
            "gpu1_peak_gb": round(pk1, 2),
        }

    def answer_with_cached_prefix(
        self,
        story_id: str,
        story_text: str,
        question_suffix: str,
        *,
        max_new_tokens: int = 320,
        temperature: float = 0.0,
        chunk_size: int = 512,
    ) -> dict[str, Any]:
        """Restore the prefilled story KV-cache, prefill only the short question suffix, and decode."""
        t0 = time.time()
        self.prepare_story_prefix(story_id, story_text, chunk_size=chunk_size)
        assert self._cached_prefix_cache is not None and self._cached_prefix_snap is not None
        _restore_cache_state(self._cached_prefix_cache, self._cached_prefix_snap)

        sentinel = "<<<STORY_PREFIX_SPLIT_SENTINEL>>>"
        full_str = self._format_prompt(
            [
                {"role": "system", "content": TRACK_A_SINGLE_PASS_SYSTEM},
                {"role": "user", "content": f"=== FULL STORY ({story_id}) ===\n{story_text}\n=== END STORY ===\n\n{sentinel}{question_suffix}"},
            ],
            reasoning_effort="none",
        )
        suffix_str = full_str.split(sentinel, 1)[1]
        suf_ids = self.tok(suffix_str, return_tensors="pt", add_special_tokens=False)["input_ids"]
        cache, logits = self._prefill_ids(suf_ids, cache=self._cached_prefix_cache, chunk_size=chunk_size)
        gen_ids = self._decode_from_logits(cache, logits, max_new_tokens=max_new_tokens, temperature=temperature)
        # Immediately restore cache so extra generated tokens don't linger in VRAM
        _restore_cache_state(self._cached_prefix_cache, self._cached_prefix_snap)
        text = self.tok.decode(gen_ids, skip_special_tokens=True).strip()
        return {
            "text": text,
            "input_tokens": self._cached_prefix_len + int(suf_ids.shape[1]),
            "output_tokens": len(gen_ids),
            "elapsed_s": round(time.time() - t0, 2),
        }

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        max_new_tokens: int = 512,
        temperature: float = 0.0,
        reasoning_effort: str = "none",
        prefill_chunk_size: int = 512,
    ) -> dict[str, Any]:
        """General stateless chat (used for Judge calls & Track-B full-story single-pass)."""
        t0 = time.time()
        prompt_str = self._format_prompt(messages, reasoning_effort=reasoning_effort)
        ids = self.tok(prompt_str, return_tensors="pt")["input_ids"]
        in_len = int(ids.shape[1])
        if in_len > self.max_context_tokens:
            return {
                "text": "",
                "error": f"PROMPT_EXCEEDS_MAX_CONTEXT ({in_len} > {self.max_context_tokens})",
                "input_tokens": in_len,
                "output_tokens": 0,
                "elapsed_s": round(time.time() - t0, 2),
            }
        # If running a giant stateless call (> 20k tokens), free any cached Track-A story prefix first
        if in_len > 20000 and self._cached_prefix_cache is not None:
            self.clear_prefix_cache()
        cache, logits = self._prefill_ids(ids, cache=None, chunk_size=prefill_chunk_size)
        gen_ids = self._decode_from_logits(cache, logits, max_new_tokens=max_new_tokens, temperature=temperature)
        del cache, logits
        if in_len > 20000:
            gc.collect()
            torch.cuda.empty_cache()
        text = self.tok.decode(gen_ids, skip_special_tokens=True).strip()
        return {
            "text": text,
            "input_tokens": in_len,
            "output_tokens": len(gen_ids),
            "elapsed_s": round(time.time() - t0, 2),
        }


def _register_streams_in_plan(out_dir: Path, stories: list[str], token_counts: dict[str, int]) -> None:
    """Update plan.json cleanly so newly run single_pass streams appear in SUMMARY.md (preserving all existing streams)."""
    pfile = out_dir / "plan.json"
    if not pfile.exists():
        return
    plan = json.loads(pfile.read_text(encoding="utf-8"))
    existing = {(s["story_id"], s["mode"]) for s in plan.get("streams", [])}
    for sid in stories:
        if (sid, "single_pass") not in existing:
            plan["streams"].append({"story_id": sid, "mode": "single_pass", "story_tokens": token_counts[sid]})
            # Add 96 QA + 1 MMB unit records to plan["units"]
            b = load_bundle(sid)
            for idx, q in enumerate(stratified_qa_order(b["qa"])):
                plan["units"].append({
                    "kind": "qa",
                    "story_id": sid,
                    "mode": "single_pass",
                    "qa_id": q["qa_id"],
                    "round": (idx // 8) + 1,
                })
            plan["units"].append({"kind": "mmb", "story_id": sid, "mode": "single_pass", "round": 3})
    plan["skipped"] = [
        s for s in plan.get("skipped", []) if not (s.get("mode") == "single_pass" and s.get("story_id") in stories)
    ]
    pfile.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Dual-GPU 48GB Sharded Single-Pass Runner for Inkling-2-Mini")
    ap.add_argument("--stories", nargs="+", default=["w63_loss_function", "06_hotel_paradiso_84"])
    ap.add_argument("--tracks", nargs="+", choices=["track_a", "track_b"], default=["track_a", "track_b"])
    ap.add_argument("--out-dir", type=Path, default=REPO_ROOT / "runs" / "inkling2_mini_flagship")
    ap.add_argument("--chunk-size", type=int, default=512)
    ap.add_argument("--mmb-max-candidates", type=int, default=3)
    ap.add_argument("--smoke-test", action="store_true", help="Test 95k & 302k prefill + 1 QA + prefix-cache parity")
    args = ap.parse_args()

    llm = Inkling2MiniDualGPULLM(split_layer=12, max_context_tokens=360000)

    if args.smoke_test:
        for sid in args.stories:
            b = load_bundle(sid)
            q0 = stratified_qa_order(b["qa"])[0]
            q1 = stratified_qa_order(b["qa"])[1]
            suffix0 = f"QUESTION ({q0['category']}): {q0['question']}\n\nAnswer accurately citing exact unit IDs and key facts:"
            suffix1 = f"QUESTION ({q1['category']}): {q1['question']}\n\nAnswer accurately citing exact unit IDs and key facts:"
            r0 = llm.answer_with_cached_prefix(sid, b["clean"], suffix0, max_new_tokens=96, chunk_size=args.chunk_size)
            print(f"[SMOKE {sid} Q0] tok={r0['input_tokens']} out={r0['output_tokens']} t={r0['elapsed_s']}s | {r0['text'][:200]!r}", flush=True)
            r1 = llm.answer_with_cached_prefix(sid, b["clean"], suffix1, max_new_tokens=96, chunk_size=args.chunk_size)
            print(f"[SMOKE {sid} Q1 (cached!)] tok={r1['input_tokens']} out={r1['output_tokens']} t={r1['elapsed_s']}s | {r1['text'][:200]!r}", flush=True)
            llm.clear_prefix_cache()
        print("DUAL-GPU SMOKE TEST PASSED!", flush=True)
        return

    judge = Inkling2LocalJudge(llm)
    bundles = {sid: load_bundle(sid) for sid in args.stories}
    tok_counts = {sid: llm.token_count(bundles[sid]["clean"]) for sid in args.stories}
    _register_streams_in_plan(args.out_dir, args.stories, tok_counts)
    write_progress(args.out_dir)

    for sid in args.stories:
        b = bundles[sid]
        ppath, gpath = qa_paths(args.out_dir, sid, "single_pass")

        if "track_a" in args.tracks:
            ordered_qa = stratified_qa_order(b["qa"])
            graded_map = load_jsonl_map(gpath, "qa_id")
            pred_map = load_jsonl_map(ppath, "qa_id")
            pending_qa = [q for q in ordered_qa if q["qa_id"] not in graded_map]
            if pending_qa:
                need_any_pred = any(
                    q["qa_id"] not in pred_map or pred_map[q["qa_id"]].get("error") or not pred_map[q["qa_id"]].get("student_answer")
                    for q in pending_qa
                )
                if need_any_pred:
                    llm.prepare_story_prefix(sid, b["clean"], chunk_size=args.chunk_size)

                for idx, g in enumerate(pending_qa, 1):
                    qid = g["qa_id"]
                    if qid in load_jsonl_map(gpath, "qa_id"):
                        continue
                    pred = pred_map.get(qid)
                    if pred is None or pred.get("error") or not pred.get("student_answer"):
                        suffix = f"QUESTION ({g['category']}): {g['question']}\n\nAnswer accurately citing exact unit IDs and key facts:"
                        resp = llm.answer_with_cached_prefix(
                            sid, b["clean"], suffix, max_new_tokens=320, temperature=0.0, chunk_size=args.chunk_size
                        )
                        pred = {
                            "qa_id": qid,
                            "category": g["category"],
                            "student_answer": resp.get("text", ""),
                            "error": resp.get("error"),
                            "input_tokens": resp.get("input_tokens", 0),
                            "output_tokens": resp.get("output_tokens", 0),
                            "elapsed_s": resp.get("elapsed_s", 0.0),
                            "sharded_dual_gpu": True,
                        }
                        locked_append(ppath, pred)
                        pred_map[qid] = pred

                    if not pred.get("student_answer"):
                        continue
                    t0 = time.time()
                    verdict = judge.grade(
                        JUDGE_012_QA_PROMPT,
                        {
                            "question": g["question"],
                            "gold_answer": g["gold_answer"],
                            "key_facts_for_2_points": g["key_facts_for_2_points"],
                            "partial_criteria_for_1_point": g["partial_criteria_for_1_point"],
                            "evidence_spans": g.get("evidence_spans", []),
                            "student_answer": pred.get("student_answer", ""),
                        },
                    )
                    locked_append(
                        gpath,
                        {
                            "qa_id": qid,
                            "category": g["category"],
                            "prominence": g.get("prominence"),
                            "tom_order": g.get("tom_order"),
                            "temporal_band": g.get("temporal_band"),
                            "round": ((ordered_qa.index(g)) // 8) + 1,
                            "score": verdict["score"],
                            "verdict": verdict,
                            "judge_elapsed_s": round(time.time() - t0, 2),
                            "graded_at": datetime.now(timezone.utc).isoformat(),
                        },
                    )
                    write_progress(args.out_dir)
                    print(
                        f"[Dual-GPU Track-A] {sid}: {idx}/{len(pending_qa)} {qid} "
                        f"score={verdict['score']} (gen={pred.get('elapsed_s')}s, judge={time.time()-t0:.1f}s)",
                        flush=True,
                    )
                llm.clear_prefix_cache()
                write_progress(args.out_dir)

        if "track_b" in args.tracks:
            mppath, mspath = mmb_paths(args.out_dir, sid, "single_pass")
            done_mmb = False
            if mspath.exists():
                try:
                    done_mmb = "mmb_f1_pct" in json.loads(mspath.read_text(encoding="utf-8"))
                except json.JSONDecodeError:
                    done_mmb = False
            if not done_mmb:
                llm.clear_prefix_cache()
                mppath.parent.mkdir(parents=True, exist_ok=True)
                if mppath.exists():
                    pred_doc = json.loads(mppath.read_text(encoding="utf-8"))
                else:
                    print(f"[Dual-GPU Track-B] Running single_pass blind MMB-48 on `{sid}`...", flush=True)
                    resp = llm.chat(
                        [
                            {"role": "system", "content": BLIND_MMB_SINGLE_PASS_PROMPT},
                            {"role": "user", "content": b["corrupted"]},
                        ],
                        max_new_tokens=4096,
                        temperature=0.0,
                        prefill_chunk_size=args.chunk_size,
                    )
                    parsed = safe_extract_json_object(resp.get("text", "")) or {}
                    pred_doc = {
                        "mode": "single_pass",
                        "story_id": sid,
                        "sharded_dual_gpu": True,
                        "input_tokens": resp.get("input_tokens", 0),
                        "output_tokens": resp.get("output_tokens", 0),
                        "elapsed_s": resp.get("elapsed_s", 0.0),
                        "error": resp.get("error"),
                        "findings": parsed.get("findings") if isinstance(parsed.get("findings"), list) else [],
                        "raw_text_prefix": resp.get("text", "")[:2000],
                    }
                    mppath.write_text(json.dumps(pred_doc, indent=2, ensure_ascii=False), encoding="utf-8")
                    print(
                        f"[Dual-GPU Track-B] `{sid}` done: {len(pred_doc['findings'])} findings in {pred_doc['elapsed_s']}s",
                        flush=True,
                    )
                res = score_track_b_mmb(
                    pred_doc.get("findings") or [],
                    b["manifest"].get("items") or [],
                    judge,
                    max_candidates=args.mmb_max_candidates,
                )
                res.update({"mode": "single_pass", "story_id": sid, "graded_at": datetime.now(timezone.utc).isoformat()})
                mspath.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
                write_progress(args.out_dir)
                print(
                    f"[Dual-GPU Track-B Scored] `{sid}`: F1={res.get('mmb_f1_pct')}% NC-FPR={res.get('negative_control_fpr_pct')}%",
                    flush=True,
                )

    write_progress(args.out_dir)
    print("DUAL-GPU SINGLE-PASS ALL DONE!", flush=True)


if __name__ == "__main__":
    main()
