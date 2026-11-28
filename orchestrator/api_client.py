"""Zero-dependency multi-provider LLM API client (OpenAI-compat, Anthropic, Gemini)."""

from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass
class LLMResponse:
    text: str
    prompt_tokens: int
    completion_tokens: int
    latency_sec: float
    model: str


def extract_json_object(text: str) -> dict[str, Any]:
    """Robustly extract a JSON object from raw LLM output (with or without code fences)."""
    raw = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", raw, re.DOTALL)
    if fence:
        raw = fence.group(1)
    else:
        start = raw.find("{")
        end = raw.rfind("}")
        if start != -1 and end != -1 and end > start:
            raw = raw[start : end + 1]
    return json.loads(raw)


class LLMClient:
    """Minimal stdlib HTTP client supporting OpenAI-compatible, Anthropic, and Gemini APIs."""

    def __init__(
        self,
        *,
        provider: str = "openai_compat",
        model: str = "anthropic/claude-sonnet-4",
        base_url: str | None = None,
        api_key: str | None = None,
        timeout_sec: int = 180,
        max_retries: int = 4,
    ) -> None:
        self.provider = provider
        self.model = model
        self.timeout_sec = timeout_sec
        self.max_retries = max_retries
        self.api_key = api_key or os.environ.get("STORYTREE_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""
        if base_url:
            self.base_url = base_url.rstrip("/")
        elif provider == "anthropic":
            self.base_url = "https://api.anthropic.com/v1"
        elif provider == "gemini":
            self.base_url = "https://generativelanguage.googleapis.com/v1beta"
        else:
            self.base_url = os.environ.get("STORYTREE_BASE_URL", "https://api.openai.com/v1").rstrip("/")

    def complete(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 8192,
        json_mode: bool = False,
    ) -> LLMResponse:
        if not self.api_key:
            raise RuntimeError("Missing API key: set STORYTREE_API_KEY or pass --api-key")

        last_err: Exception | None = None
        for attempt in range(self.max_retries):
            t0 = time.monotonic()
            try:
                if self.provider == "anthropic":
                    return self._call_anthropic(system_prompt, user_prompt, temperature, max_tokens, t0)
                if self.provider == "gemini":
                    return self._call_gemini(system_prompt, user_prompt, temperature, max_tokens, json_mode, t0)
                return self._call_openai_compat(system_prompt, user_prompt, temperature, max_tokens, json_mode, t0)
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
                last_err = e
                backoff = min(30.0, 2.0 ** (attempt + 1))
                time.sleep(backoff)
        raise RuntimeError(f"LLM API failed after {self.max_retries} attempts: {last_err}")

    def _post(self, url: str, headers: dict[str, str], payload: dict[str, Any]) -> dict[str, Any]:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", **headers},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def _call_openai_compat(
        self, system_prompt: str, user_prompt: str, temperature: float, max_tokens: int, json_mode: bool, t0: float
    ) -> LLMResponse:
        payload: dict[str, Any] = {
            "model": self.model,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        data = self._post(
            f"{self.base_url}/chat/completions",
            {"Authorization": f"Bearer {self.api_key}"},
            payload,
        )
        text = data["choices"][0]["message"]["content"]
        usage = data.get("usage") or {}
        return LLMResponse(
            text=text,
            prompt_tokens=int(usage.get("prompt_tokens", 0)),
            completion_tokens=int(usage.get("completion_tokens", 0)),
            latency_sec=round(time.monotonic() - t0, 2),
            model=data.get("model", self.model),
        )

    def _call_anthropic(
        self, system_prompt: str, user_prompt: str, temperature: float, max_tokens: int, t0: float
    ) -> LLMResponse:
        payload = {
            "model": self.model,
            "system": system_prompt,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        data = self._post(
            f"{self.base_url}/messages",
            {"x-api-key": self.api_key, "anthropic-version": "2023-06-01"},
            payload,
        )
        text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
        usage = data.get("usage") or {}
        return LLMResponse(
            text=text,
            prompt_tokens=int(usage.get("input_tokens", 0)),
            completion_tokens=int(usage.get("output_tokens", 0)),
            latency_sec=round(time.monotonic() - t0, 2),
            model=data.get("model", self.model),
        )

    def _call_gemini(
        self, system_prompt: str, user_prompt: str, temperature: float, max_tokens: int, json_mode: bool, t0: float
    ) -> LLMResponse:
        gen_cfg: dict[str, Any] = {"temperature": temperature, "maxOutputTokens": max_tokens}
        if json_mode:
            gen_cfg["responseMimeType"] = "application/json"
        payload = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": gen_cfg,
        }
        url = f"{self.base_url}/models/{self.model}:generateContent?key={self.api_key}"
        data = self._post(url, {}, payload)
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        usage = data.get("usageMetadata") or {}
        return LLMResponse(
            text=text,
            prompt_tokens=int(usage.get("promptTokenCount", 0)),
            completion_tokens=int(usage.get("candidatesTokenCount", 0)),
            latency_sec=round(time.monotonic() - t0, 2),
            model=self.model,
        )
