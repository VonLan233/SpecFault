"""Configuration management for SpecFault."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # LLM Configuration
    llm_provider: str = Field(default="openai", alias="LLM_PROVIDER")
    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-4o", alias="OPENAI_MODEL")
    anthropic_api_key: str | None = Field(default=None, alias="ANTHROPIC_API_KEY")
    anthropic_model: str = Field(default="claude-sonnet-4-20250514", alias="ANTHROPIC_MODEL")

    # Paths
    data_dir: Path = Field(default=Path("data"), alias="SPECFAULT_DATA_DIR")
    results_dir: Path = Field(default=Path("results"), alias="SPECFAULT_RESULTS_DIR")

    # Evaluation
    default_severity: str = Field(default="medium", alias="SPECFAULT_DEFAULT_SEVERITY")
    max_tasks: int = Field(default=30, alias="SPECFAULT_MAX_TASKS")

    # Web Server
    web_host: str = Field(default="127.0.0.1", alias="SPECFAULT_WEB_HOST")
    web_port: int = Field(default=8080, alias="SPECFAULT_WEB_PORT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
