"""Filesystem tools with workspace isolation."""
from pathlib import Path
from typing import Optional
import aiofiles
from app.core.config import settings
from app.core.logging import logger


class FilesystemTools:
    def __init__(self, workspace: Optional[Path] = None):
        self.workspace = Path(workspace or settings.workspace_dir).resolve()
        self.workspace.mkdir(parents=True, exist_ok=True)

    def _safe_path(self, relative: str) -> Path:
        """Prevent path traversal outside workspace."""
        target = (self.workspace / relative).resolve()
        if not str(target).startswith(str(self.workspace)):
            raise PermissionError(f"Path outside workspace: {relative}")
        return target

    async def read_file(self, path: str) -> str:
        p = self._safe_path(path)
        if not p.exists():
            return f"[File not found: {path}]"
        async with aiofiles.open(p, "r", encoding="utf-8", errors="replace") as f:
            return await f.read()

    async def write_file(self, path: str, content: str) -> str:
        p = self._safe_path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        async with aiofiles.open(p, "w", encoding="utf-8") as f:
            await f.write(content)
        logger.info("file_written", path=str(p))
        return f"Wrote {len(content)} bytes to {path}"

    async def list_directory(self, path: str = ".") -> list[str]:
        p = self._safe_path(path)
        if not p.is_dir():
            return []
        return [item.name for item in p.iterdir()]

    async def create_directory(self, path: str) -> str:
        p = self._safe_path(path)
        p.mkdir(parents=True, exist_ok=True)
        return f"Created directory {path}"

    async def delete_file(self, path: str) -> str:
        p = self._safe_path(path)
        if p.exists():
            p.unlink()
            return f"Deleted {path}"
        return f"Not found: {path}"

    async def search_content(self, query: str, path: str = ".") -> list[dict]:
        results = []
        root = self._safe_path(path)
        for file in root.rglob("*"):
            if file.is_file() and file.suffix in {".py", ".js", ".ts", ".md", ".txt", ".json", ".yaml", ".yml"}:
                try:
                    text = file.read_text(encoding="utf-8", errors="ignore")
                    if query.lower() in text.lower():
                        results.append({"file": str(file.relative_to(self.workspace)), "matches": text.lower().count(query.lower())})
                except Exception:
                    continue
        return results[:50]
