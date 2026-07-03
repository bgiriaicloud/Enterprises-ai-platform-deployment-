import logging
from typing import Dict, Any, Callable

logger = logging.getLogger(__name__)

class MCPRegistry:
    """Central registry tracking active Model Context Protocol (MCP) tool bindings and schemas."""
    def __init__(self):
        self._tools: Dict[str, Callable] = {}
        self._schemas: Dict[str, Dict[str, Any]] = {}

    def register_tool(self, name: str, schema: Dict[str, Any], func: Callable):
        self._tools[name] = func
        self._schemas[name] = schema
        logger.info(f"Registered MCP tool: '{name}' with standard schema definitions.")

    def get_tool(self, name: str) -> Callable:
        return self._tools.get(name)

    def list_tools(self) -> Dict[str, Dict[str, Any]]:
        return self._schemas
