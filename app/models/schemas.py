"""请求 / 响应 数据模型"""

from __future__ import annotations

from pydantic import BaseModel, Field


# ── 统一的消息结构 ──────────────────────────────────────────────

class Message(BaseModel):
    role: str = Field(..., description="角色: system / user / assistant")
    content: str = Field(..., description="消息内容")


# ── 聊天补全 ───────────────────────────────────────────────────

class ChatRequest(BaseModel):
    messages: list[Message] = Field(
        ..., min_length=1,
        description="对话消息列表，支持多轮",
        examples=[[{"role": "user", "content": "你好！"}]],
    )
    model: str | None = Field(None, description="模型名称，不填则使用默认值")
    provider: str | None = Field(None, description="Provider 名称 (zhipu / openai)")
    temperature: float | None = Field(None, ge=0, le=2, description="采样温度")
    max_tokens: int | None = Field(None, ge=1, le=8192, description="最大输出 Token 数")


class ChatResponse(BaseModel):
    reply: str = Field(..., description="模型回复内容")
    model: str = Field(..., description="实际使用的模型")
    provider: str = Field(..., description="实际使用的 Provider")


# ── 文本生成（单次） ────────────────────────────────────────────

class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="输入提示词")
    system_prompt: str | None = Field(None, description="系统提示词（可选）")
    model: str | None = Field(None, description="模型名称")
    provider: str | None = Field(None, description="Provider 名称")
    temperature: float | None = Field(None, ge=0, le=2)
    max_tokens: int | None = Field(None, ge=1, le=8192)


class GenerateResponse(BaseModel):
    result: str = Field(..., description="生成结果")
    model: str = Field(..., description="实际使用的模型")
    provider: str = Field(..., description="实际使用的 Provider")


# ── 模型列表 ───────────────────────────────────────────────────

class ModelInfo(BaseModel):
    id: str = Field(..., description="模型 ID")
    provider: str = Field(..., description="所属 Provider")
    description: str = Field("", description="模型说明")


class ModelsResponse(BaseModel):
    models: list[ModelInfo]


# ── 错误 ───────────────────────────────────────────────────────

class ErrorResponse(BaseModel):
    detail: str
