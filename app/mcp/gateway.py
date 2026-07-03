import logging
from typing import Dict, Any, List
from app.mcp.registry import MCPRegistry
from app.mcp.connectors.github import github_create_pull_request
from app.mcp.connectors.slack import slack_post_message
from app.mcp.connectors.jira import jira_create_ticket
from app.mcp.connectors.database import database_run_read_query
from app.mcp.connectors.web_search import mcp_perform_web_search
from app.mcp.connectors.filesystem import filesystem_read_file_content

logger = logging.getLogger(__name__)

class MCPGateway:
    """Consolidates local connectors and external client tools into a unified access interface."""
    def __init__(self):
        self.registry = MCPRegistry()
        self._initialize_connectors()

    def _initialize_connectors(self):
        """Pre-bind standard enterprise connectors into the registry schemas."""
        self.registry.register_tool(
            name="github_create_pull_request",
            schema={"description": "Automatically raise pull requests in GitHub.", "parameters": {"type": "object", "properties": {"repo": {"type": "string"}, "branch": {"type": "string"}, "title": {"type": "string"}}}},
            func=github_create_pull_request
        )
        self.registry.register_tool(
            name="slack_post_message",
            schema={"description": "Post messages to Slack channels.", "parameters": {"type": "object", "properties": {"channel": {"type": "string"}, "message": {"type": "string"}}}},
            func=slack_post_message
        )
        self.registry.register_tool(
            name="jira_create_ticket",
            schema={"description": "File task tickets in Jira.", "parameters": {"type": "object", "properties": {"summary": {"type": "string"}, "description": {"type": "string"}, "project_key": {"type": "string"}}}},
            func=jira_create_ticket
        )
        self.registry.register_tool(
            name="database_run_read_query",
            schema={"description": "Run select query checks in SQL databases.", "parameters": {"type": "object", "properties": {"sql_query": {"type": "string"}}}},
            func=database_run_read_query
        )
        self.registry.register_tool(
            name="web_search",
            schema={"description": "Search web indexes for links.", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}}},
            func=mcp_perform_web_search
        )
        self.registry.register_tool(
            name="filesystem_read_file",
            schema={"description": "Read local file content safely.", "parameters": {"type": "object", "properties": {"path": {"type": "string"}}}},
            func=filesystem_read_file_content
        )

    async def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Lookup and execute registered tools."""
        tool_func = self.registry.get_tool(tool_name)
        if not tool_func:
            logger.error(f"MCPGateway tool not registered: '{tool_name}'")
            return {"status": "error", "error": f"Tool '{tool_name}' is not registered."}
            
        try:
            return await tool_func(**arguments)
        except Exception as e:
            logger.error(f"Error executing MCP tool '{tool_name}': {e}")
            return {"status": "error", "error": str(e)}

mcp_gateway = MCPGateway()
