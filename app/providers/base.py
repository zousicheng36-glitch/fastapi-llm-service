"""Provider 抽象基类 —— 对接任意大模型只需继承此类"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.models.schemas import Message


class BaseProvider(ABC):
    """大模型供应商抽象接口"""

    @property
    @abstractmethod
    def name(self) -> str:
        """Provider 唯一标识，如 'zhipu'、'openai'"""
        ...

    @abstractmethod
    def chat(
        self,
        messages: list[Message],
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        """多轮对话

        Args:
            messages: 历史 + 当前消息列表
            model: 模型名称，None 时使用默认
            temperature: 采样温度
            max_tokens: 最大输出长度

        Returns:
            模型回复文本
        """
        ...

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        """单次文本生成

        Args:
            prompt: 用户输入
            system_prompt: 系统提示词
            model: 模型名称
            temperature: 采样温度
            max_tokens: 最大输出长度

        Returns:
            生成文本
        """
        ...

    @abstractmethod
    def available_models(self) -> list[dict]:
        """返回该 Provider 支持的模型列表

        Returns:
            [{"id": "xxx", "description": "xxx"}, ...]
        """
        ...
