"""智谱 AI (GLM) Provider"""

from __future__ import annotations

import json

import httpx

from app.config import settings
from app.models.schemas import Message
from app.providers.base import BaseProvider


class ZhipuProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "zhipu"

    @staticmethod
    def _generate_token(api_key: str) -> str:
        """智谱使用 JWT 鉴权，api_key 格式为 'id.secret'"""
        import time
        import jwt

        parts = api_key.split(".")
        if len(parts) != 2:
            raise ValueError("智谱 API Key 格式错误，应为 id.secret")

        key_id, secret = parts
        payload = {
            "api_key": key_id,
            "exp": int(time.time()) + 3600,
            "timestamp": int(time.time() * 1000),
        }
        headers = {"alg": "HS256", "sign_type": "SIGN"}
        return jwt.encode(payload, secret, headers=headers)

    def _request(
        self,
        messages: list[dict],
        model: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        api_key = settings.zhipu_api_key
        if not api_key:
            raise ValueError("未配置 ZHIPU_API_KEY")

        token = self._generate_token(api_key)
        body: dict = {
            "model": model,
            "messages": messages,
        }
        if temperature is not None:
            body["temperature"] = temperature
        if max_tokens is not None:
            body["max_tokens"] = max_tokens

        resp = httpx.post(
            "https://open.bigmodel.cn/api/paas/v4/chat/completions",
            headers={
                "Authorization": f"Bearer {token}",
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
            raise RuntimeError(f"智谱 API 错误 [{resp.status_code}]: {detail}")

        data = resp.json()
        return data["choices"][0]["message"]["content"]

    def chat(
        self,
        messages: list[Message],
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        model = model or settings.default_model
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
        model = model or settings.default_model
        return self._request(messages, model, temperature, max_tokens)

    def available_models(self) -> list[dict]:
        return [
            {"id": "glm-4-plus", "description": "GLM-4-Plus 最新旗舰"},
            {"id": "glm-4-0520", "description": "GLM-4-0520 高精度版本"},
            {"id": "glm-4-flash", "description": "GLM-4-Flash 快速推理"},
            {"id": "glm-4-air", "description": "GLM-4-Air 轻量经济"},
        ]
