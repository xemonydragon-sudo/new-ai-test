from functools import lru_cache
from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_name: str = "Open Assistant Platform"
    environment: str = "development"
    secret_key: str = Field(default="change-me", min_length=8)
    database_url: str = "sqlite:///./assistant.db"
    redis_url: str = "redis://localhost:6379/0"
    cors_origins: str = "http://localhost:5173"
    access_token_minutes: int = 60 * 24
    default_provider: str = "openai-compatible"
    default_model: str = "gpt-4.1-mini"

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

@lru_cache
def get_settings() -> Settings:
    return Settings()
