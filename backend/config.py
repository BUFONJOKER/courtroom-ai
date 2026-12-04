from functools import lru_cache
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Required field: raises a ValidationError on startup if missing
    openai_api_key: SecretStr

    # Optional field with a default fallback
    openai_model: str = "gpt-4o-mini"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Ignores extra variables in .env without raising errors
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
