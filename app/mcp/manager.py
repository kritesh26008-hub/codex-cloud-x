"""MCP integration layer - registration and tool proxy.
MCP servers require explicit approval. No automatic privileged access.
"""
from typing import Dict, Any
from app.core.logging import logger


class MCPManager:
    def __init__(self):
        self.servers: Dict[str, dict] = {}
        self.enabled: Dict[str, bool] = {}

    def register(self, name: str, config: dict):
        self.servers[name] = config
        self.enabled[name] = False
        logger.info("mcp_registered", name=name)

    def enable(self, name: str, approved: bool = False):
        if not approved:
            raise PermissionError("MCP enable requires explicit approval")
        if name in self.servers:
            self.enabled[name] = True

    async def call_tool(self, server: str, tool: str, args: dict) -> Any:
        if not self.enabled.get(server, False):
            return {"error": "MCP server not enabled or not approved"}
        # Placeholder for actual MCP protocol client
        logger.info("mcp_call", server=server, tool=tool)
        return {"status": "not_implemented_in_this_build", "tool": tool}
