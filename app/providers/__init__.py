from app.providers.base import BaseProvider
from app.providers.zhipu import ZhipuProvider
from app.providers.openai_compat import OpenAICompatProvider


def get_provider(name: str) -> BaseProvider:
    """根据名称获取 Provider 实例"""
    registry: dict[str, type[BaseProvider]] = {
        "zhipu": ZhipuProvider,
        "openai": OpenAICompatProvider,
    }
    cls = registry.get(name)
    if cls is None:
        raise ValueError(f"不支持的 Provider: {name}，可选: {list(registry.keys())}")
    return cls()


def list_providers() -> list[str]:
    return ["zhipu", "openai"]
