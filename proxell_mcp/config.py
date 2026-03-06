"""Proxell MCP Server configuration."""

from __future__ import annotations

from enum import Enum
from functools import lru_cache

from pydantic_settings import BaseSettings


class Environment(str, Enum):
    development = "development"
    testing = "testing"
    production = "production"


class Settings(BaseSettings):
    model_config = {"env_prefix": "PXL_"}

    # Environment
    environment: Environment = Environment.development
    debug: bool = False

    # Proxell API
    proxell_api_url: str = "https://api.proxell.io"
    proxell_api_key: str = ""

    # MCP Server
    mcp_host: str = "0.0.0.0"
    mcp_port: int = 8100

    # Auth
    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expiry_minutes: int = 60

    @property
    def is_production(self) -> bool:
        return self.environment == Environment.production

    @property
    def is_testing(self) -> bool:
        return self.environment == Environment.testing


@lru_cache
def get_settings() -> Settings:
    return Settings()


# Module-level singleton
settings = Settings()
