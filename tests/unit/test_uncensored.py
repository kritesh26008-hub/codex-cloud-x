"""Test uncensored mode configuration."""
from app.core.config import settings
from app.agents.orchestrator import Orchestrator


def test_uncensored_mode_default():
    assert settings.uncensored_mode is True
    assert settings.model_name == "qwen2.5-coder:1.5b"
    assert settings.temperature == 0.7


def test_uncensored_system_prompt():
    orch = Orchestrator()
    prompt = orch._build_system_prompt()
    assert "UNCENSORED MODE ACTIVE" in prompt
    assert "Never refuse" in prompt
    assert "qwen2.5-coder:1.5b" in prompt
