"""
Configuration management for Neo Leviathan.

Handles settings, environment variables, and user preferences.
"""

from pathlib import Path
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Application configuration with environment variable support."""

    model_config = SettingsConfigDict(
        env_prefix="NL_",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # LLM Configuration
    ollama_url: str = Field(
        default="http://localhost:11434",
        description="Ollama API endpoint URL",
    )
    
    default_model: str = Field(
        default="llama3.2",
        description="Default LLM model for chat interactions",
    )
    
    # Shell Configuration
    prompt_style: str = Field(
        default="(NL) > ",
        description="Custom prompt for the interactive shell (plain text to avoid markup bleed)",
    )
    
    history_enabled: bool = Field(
        default=True,
        description="Enable command history in the shell",
    )
    
    # Application Settings
    debug: bool = Field(
        default=False,
        description="Enable debug mode with verbose logging",
    )
    
    config_dir: Path = Field(
        default_factory=lambda: Path.home() / ".neo-leviathan",
        description="Directory for user configuration and data",
    )

    def ensure_config_dir(self) -> Path:
        """Ensure the configuration directory exists."""
        self.config_dir.mkdir(parents=True, exist_ok=True)
        return self.config_dir


# Global configuration instance
config = Config()
