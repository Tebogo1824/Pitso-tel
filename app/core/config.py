from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="PITSO_TEL_",
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "Pitso-tel API"
    environment: str = "development"


@lru_cache
def get_settings() -> Settings:
    return Settings()
