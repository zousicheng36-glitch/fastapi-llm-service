"""应用配置 —— 通过环境变量 + .env 文件加载"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # LLM 密钥
    zhipu_api_key: str = ""
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"

    # 默认
    default_provider: str = "zhipu"
    default_model: str = "glm-4-plus"

    # 服务
    host: str = "0.0.0.0"
    port: int = 8000

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
