"""文本生成接口 POST /v1/generate"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.models.schemas import GenerateRequest, GenerateResponse
from app.providers import get_provider, list_providers

router = APIRouter(tags=["Generate"])


@router.post("/v1/generate", response_model=GenerateResponse)
async def generate_endpoint(req: GenerateRequest):
    """单次文本生成接口

    适合总结、翻译、写作等一次性生成任务。
    """
    provider_name = req.provider or "zhipu"

    if provider_name not in list_providers():
        raise HTTPException(
            status_code=400,
            detail=f"不支持的 Provider: {provider_name}，可选: {list_providers()}",
        )

    try:
        provider = get_provider(provider_name)
        result = provider.generate(
            prompt=req.prompt,
            system_prompt=req.system_prompt,
            model=req.model,
            temperature=req.temperature,
            max_tokens=req.max_tokens,
        )
        return GenerateResponse(
            result=result,
            model=req.model or (
                "glm-4-plus" if provider_name == "zhipu" else "gpt-4o-mini"
            ),
            provider=provider_name,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))
