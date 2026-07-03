import logging
from abc import ABC, abstractmethod
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    """Abstract base class representing standard properties, capabilities and lifecycle of cooperative agents."""
    def __init__(self, name: str, default_model: str = "gemini-1.5-flash", system_prompt: str = ""):
        self.name = name
        self.default_model = default_model
        self.system_prompt = system_prompt
        self.tools: Dict[str, Any] = {}

    def register_tool(self, name: str, func: Any):
        """Bind a capability tool to this agent."""
        self.tools[name] = func
        logger.debug(f"Registered tool '{name}' on agent '{self.name}'")

    @abstractmethod
    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the assigned task with given state contexts. Must be implemented by specialized sub-classes."""
        pass
