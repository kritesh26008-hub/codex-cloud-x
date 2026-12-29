"""Core configuration for CODEX CLOUD X."""
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Telegram
    bot_token: str = Field(default="", alias="BOT_TOKEN")
    telegram_owner_id: int = Field(default=0, alias="TELEGRAM_OWNER_ID")

    # Ollama
    ollama_host: str = Field(default="http://127.0.0.1:11434", alias="OLLAMA_HOST")
    model_name: str = Field(default="qwen2.5-coder:1.5b", alias="MODEL_NAME")
    ollama_timeout: int = Field(default=120, alias="OLLAMA_TIMEOUT")
    uncensored_mode: bool = Field(default=True, alias="UNCENSORED_MODE")
    temperature: float = Field(default=0.7, alias="TEMPERATURE")
    top_p: float = Field(default=0.9, alias="TOP_P")

    # Paths
    database_url: str = Field(default="sqlite:///./data/codex.db", alias="DATABASE_URL")
    workspace_dir: Path = Field(default=Path("./workspace"), alias="WORKSPACE_DIR")
    data_dir: Path = Field(default=Path("./data"), alias="DATA_DIR")

    # Agent
    max_agent_iterations: int = Field(default=15, alias="MAX_AGENT_ITERATIONS")
    max_concurrent_tasks: int = Field(default=1, alias="MAX_CONCURRENT_TASKS")
    tool_timeout: int = Field(default=60, alias="TOOL_TIMEOUT")
    max_context_tokens: int = Field(default=4096, alias="MAX_CONTEXT_TOKENS")

    # Dashboard
    enable_dashboard: bool = Field(default=False, alias="ENABLE_DASHBOARD")
    dashboard_host: str = Field(default="127.0.0.1", alias="DASHBOARD_HOST")
    dashboard_port: int = Field(default=8000, alias="DASHBOARD_PORT")
    dashboard_secret: str = Field(default="", alias="DASHBOARD_SECRET")

    # Logging
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    log_file: Path = Field(default=Path("./data/codex.log"), alias="LOG_FILE")

    # Security
    allowed_commands: str = Field(
        default="ls,cat,python,pytest,git,npm,pip,node",
        alias="ALLOWED_COMMANDS",
    )
    sandbox_enabled: bool = Field(default=True, alias="SANDBOX_ENABLED")

    @property
    def allowed_command_list(self) -> list[str]:
        return [c.strip() for c in self.allowed_commands.split(",") if c.strip()]


settings = Settings()
