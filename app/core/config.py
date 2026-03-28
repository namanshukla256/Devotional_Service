from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Devotional Assistant"
    environment: str = "local"
    default_timezone: str = "Asia/Kolkata"
    default_language: str = "en"
    reminder_default_time: str = "06:30:00"
    panchang_cache_ttl_seconds: int = 21600
    supabase_url: str | None = None
    supabase_anon_key: str | None = None
    supabase_service_role_key: str | None = None
    supabase_jwt_secret: str | None = None
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://devotional.vercel.app",
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="DEVOTIONAL_",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
