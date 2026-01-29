"""
Configuration module.

Production pattern:
- Settings loaded from environment variables (and optionally .env)
- Safe defaults for local development and deterministic tests

Note:
- We keep external SERP fetching disabled by default to ensure:
  - deterministic results for tests
  - no network dependency during evaluation
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application configuration."""
    app_name: str = "AI SEO Assignment"
    environment: str = "dev"  # dev/prod

    # In a real system, this could enable real SERP API calls.
    # Default: False for deterministic offline execution.
    enable_external_serp: bool = False

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
