"""Tool registry with schemas and handlers."""
from typing import Callable, Any, Optional
from pydantic import BaseModel
from app.tools.filesystem import FilesystemTools
from app.tools.terminal import TerminalTools
from app.core.logging import logger


class ToolSchema(BaseModel):
    name: str
    description: str
    parameters: dict


class ToolRegistry:
    def __init__(self):
        self.tools: dict[str, Callable] = {}
        self.schemas: dict[str, ToolSchema] = {}
        self.fs = FilesystemTools()
        self.terminal = TerminalTools()
        self._register_defaults()

    def _register_defaults(self):
        self.register(
            "read_file",
            "Read a file from the project workspace",
            {"path": {"type": "string"}},
            self.fs.read_file,
        )
        self.register(
            "write_file",
            "Write content to a file in the workspace",
            {"path": {"type": "string"}, "content": {"type": "string"}},
            self.fs.write_file,
        )
        self.register(
            "list_directory",
            "List files in a directory",
            {"path": {"type": "string", "default": "."}},
            self.fs.list_directory,
        )
        self.register(
            "execute_command",
            "Execute an allowed terminal command in the workspace",
            {"command": {"type": "string"}},
            self.terminal.execute,
        )
        self.register(
            "search_content",
            "Search for text in project files",
            {"query": {"type": "string"}, "path": {"type": "string", "default": "."}},
            self.fs.search_content,
        )

    def register(self, name: str, description: str, parameters: dict, handler: Callable):
        self.tools[name] = handler
        self.schemas[name] = ToolSchema(name=name, description=description, parameters=parameters)

    async def execute(self, name: str, args: dict) -> Any:
        if name not in self.tools:
            return {"error": f"Unknown tool: {name}"}
        try:
            handler = self.tools[name]
            if asyncio.iscoroutinefunction(handler):
                result = await handler(**args)
            else:
                result = handler(**args)
            logger.info("tool_executed", tool=name)
            return result
        except Exception as e:
            logger.error("tool_failed", tool=name, error=str(e))
            return {"error": str(e)}

    def list_tools(self) -> list[dict]:
        return [s.model_dump() for s in self.schemas.values()]


import asyncio  # late import for iscoroutinefunction
