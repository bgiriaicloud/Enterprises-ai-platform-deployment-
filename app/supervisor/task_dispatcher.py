import logging
from typing import Dict, Any
from app.schemas.workflow import AgentTask
# Lazy-loaded agents imports or helper lookups
from app.agents.planner.planner_agent import PlannerAgent
from app.agents.research.research_agent import ResearchAgent
from app.agents.retrieval.retrieval_agent import RetrievalAgent
from app.agents.analysis.analysis_agent import AnalysisAgent
from app.agents.code_generation.code_agent import CodeAgent
from app.agents.validation.validation_agent import ValidationAgent

logger = logging.getLogger(__name__)

class TaskDispatcher:
    """Dispatches assigned workflow items to corresponding specialized agents and formats results."""
    def __init__(self):
        # Instantiate agents registry mapping
        self.agents_registry = {
            "planner": PlannerAgent(),
            "research": ResearchAgent(),
            "retrieval": RetrievalAgent(),
            "analysis": AnalysisAgent(),
            "code_generation": CodeAgent(),
            "validation": ValidationAgent()
        }

    async def dispatch_task(self, task: AgentTask, context: Dict[str, Any]) -> Dict[str, Any]:
        """Dispatch task execution payload to the targeted agent runtime."""
        agent_key = task.assigned_agent
        if agent_key not in self.agents_registry:
            logger.error(f"Agent registry missing handler: '{agent_key}'")
            return {"error": f"Assigned agent handler '{agent_key}' not found in registry."}

        agent_instance = self.agents_registry[agent_key]
        logger.info(f"Routing task '{task.task_id}' to agent '{agent_instance.name}'...")
        
        try:
            # Trigger corresponding specialized agent execution hook
            result = await agent_instance.run(task.description, context)
            return {"status": "success", "result": result}
        except Exception as e:
            logger.error(f"Agent execution thread exception '{agent_key}': {e}")
            return {"status": "error", "error": str(e)}
class MockDispatcher:
    """Mock dispatcher for testing without loading deep agent logic."""
    async def dispatch_task(self, task: AgentTask, context: Dict[str, Any]) -> Dict[str, Any]:
        return {"status": "success", "result": f"Mock output for {task.assigned_agent}"}
