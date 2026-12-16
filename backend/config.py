from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Required field: raises a ValidationError on startup if missing
    openai_api_key: SecretStr = Field(
        default=..., description="OpenAI API key for accessing the OpenAI services."
    )

    # # Optional field with a default fallback
    # openai_model: str = "gpt-6-luna"  # Default model for OpenAI if not specified in .env

    # # DeepEval Judge Configuration
    # judge_provider: Literal["ollama", "openai"] = Field(
    #     default="ollama", description="LLM provider used as the DeepEval judge."
    # )
    # openai_judge_model: str = Field(
    #     default="gpt-6-luna", description="OpenAI model name used when judge_provider is 'openai'."
    # )

    # # Ollama Configuration
    # ollama_model_name: str = Field(
    #     default="deepseek-r1:1.5b", description="Local Ollama model used when judge_provider is 'ollama'."
    # )
    # local_model_api_key: SecretStr = Field(
    #     default=SecretStr("ollama"), description="API key placeholder for local Ollama server."
    # )
    # local_model_base_url: str = Field(
    #     default="http://localhost:11434", description="Base URL for the local Ollama server."
    # )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Ignores extra variables in .env without raising errors
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
