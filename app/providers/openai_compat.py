"""OpenAI 兼容接口 Provider（可用于任何兼容 OpenAI 格式的 API）"""

from __future__ import annotations

import httpx

from app.config import settings
from app.models.schemas import Message
from app.providers.base import BaseProvider


class OpenAICompatProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "openai"

    def _request(
        self,
        messages: list[dict],
        model: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        api_key = settings.openai_api_key
        if not api_key:
            raise ValueError("未配置 OPENAI_API_KEY")

        base_url = settings.openai_base_url.rstrip("/")

        body: dict = {
            "model": model,
            "messages": messages,
        }
        if temperature is not None:
            body["temperature"] = temperature
        if max_tokens is not None:
            body["max_tokens"] = max_tokens

        resp = httpx.post(
            f"{base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json=body,
            timeout=60,
        )
        if resp.status_code != 200:
            detail = resp.text
            try:
                detail = resp.json().get("error", {}).get("message", resp.text)
            except Exception:
                pass
            raise RuntimeError(f"OpenAI API 错误 [{resp.status_code}]: {detail}")

        data = resp.json()
        return data["choices"][0]["message"]["content"]

    def chat(
        self,
        messages: list[Message],
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        model = model or "gpt-4o-mini"
        raw = [m.model_dump() for m in messages]
        return self._request(raw, model, temperature, max_tokens)

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        model = model or "gpt-4o-mini"
        return self._request(messages, model, temperature, max_tokens)

    def available_models(self) -> list[dict]:
        return [
            {"id": "gpt-4o", "description": "GPT-4o 旗舰模型"},
            {"id": "gpt-4o-mini", "description": "GPT-4o-mini 轻量经济"},
            {"id": "gpt-4-turbo", "description": "GPT-4 Turbo"},
        ]
