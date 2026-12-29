"""Unit tests for core components."""
import pytest
from pathlib import Path
from app.tools.filesystem import FilesystemTools
from app.core.config import settings


@pytest.fixture
def fs(tmp_path):
    return FilesystemTools(workspace=tmp_path)


@pytest.mark.asyncio
async def test_write_and_read(fs):
    await fs.write_file("test.txt", "hello")
    content = await fs.read_file("test.txt")
    assert content == "hello"


@pytest.mark.asyncio
async def test_path_traversal_blocked(fs):
    with pytest.raises(PermissionError):
        await fs.read_file("../../etc/passwd")


def test_settings_load():
    assert settings.model_name == "qwen2.5-coder:1.5b"
    assert "127.0.0.1" in settings.ollama_host
