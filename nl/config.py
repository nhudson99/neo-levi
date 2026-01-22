"""
Configuration management for Neo Leviathan.

Handles settings, environment variables, and user preferences.
"""

from pathlib import Path
from typing import Optional, List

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
        default="http://192.168.1.191:11434",
        description="Ollama API endpoint URL",
    )
    
    default_model: str = Field(
        default="phi3:mini",
        description="Default LLM model for chat interactions",
    )
    
    ollama_timeout: int = Field(
        default=300,
        description="Timeout in seconds for Ollama API requests",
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


def _get_env_files() -> List[Path]:
    """Return a prioritized list of .env files to load.

    Order:
    1. Current working directory (project-local overrides)
    2. User config directory (~/.neo-leviathan/.env)
    """
    cwd_env = Path.cwd() / ".env"
    user_env = (Path.home() / ".neo-leviathan" / ".env")
    files: List[Path] = []
    if cwd_env.exists():
        files.append(cwd_env)
    if user_env.exists():
        files.append(user_env)
    return files


# Global configuration instance (loads from env vars and discovered .env files)
config = Config(_env_file=_get_env_files() or None, _env_file_encoding="utf-8")
