"""Restricted terminal execution inside workspace."""
import asyncio
import shlex
from pathlib import Path
from app.core.config import settings
from app.core.logging import logger


class TerminalTools:
    def __init__(self, workspace: Path = None):
        self.workspace = Path(workspace or settings.workspace_dir).resolve()
        self.allowed = set(settings.allowed_command_list)

    def _validate_command(self, cmd: str) -> bool:
        parts = shlex.split(cmd)
        if not parts:
            return False
        base = Path(parts[0]).name
        return base in self.allowed or base.startswith("python") or base.startswith("pytest")

    async def execute(self, command: str, timeout: int = None) -> dict:
        if not self._validate_command(command):
            return {"success": False, "stdout": "", "stderr": f"Command not allowed: {command}", "code": -1}

        timeout = timeout or settings.tool_timeout
        try:
            proc = await asyncio.create_subprocess_shell(
                command,
                cwd=str(self.workspace),
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=timeout)
            return {
                "success": proc.returncode == 0,
                "stdout": stdout.decode(errors="replace")[:10000],
                "stderr": stderr.decode(errors="replace")[:5000],
                "code": proc.returncode,
            }
        except asyncio.TimeoutError:
            return {"success": False, "stdout": "", "stderr": "Timeout", "code": -2}
        except Exception as e:
            logger.error("terminal_error", command=command, error=str(e))
            return {"success": False, "stdout": "", "stderr": str(e), "code": -3}
