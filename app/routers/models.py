"""模型列表接口 GET /v1/models"""

from __future__ import annotations

from fastapi import APIRouter

from app.models.schemas import ModelInfo, ModelsResponse
from app.providers import get_provider, list_providers

router = APIRouter(tags=["Models"])


@router.get("/v1/models", response_model=ModelsResponse)
async def list_models():
    """列出所有支持的模型"""
    models: list[ModelInfo] = []
    for name in list_providers():
        provider = get_provider(name)
        for m in provider.available_models():
            models.append(
                ModelInfo(id=m["id"], provider=name, description=m["description"])
            )
    return ModelsResponse(models=models)
