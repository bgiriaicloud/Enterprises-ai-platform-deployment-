import logging
from typing import Dict, Any
from app.agents.base_agent import BaseAgent
from app.agents.planner.planner_prompt import PLANNER_SYSTEM_INSTRUCTION
from app.agents.planner.planner_tools import rewrite_query, analyze_parameters
from app.llms.gateway import llm_gateway

logger = logging.getLogger(__name__)

class PlannerAgent(BaseAgent):
    """Planner agent decomposing enterprise-grade tasks and configuring workflows."""
    def __init__(self):
        super().__init__(
            name="Planner",
            default_model="gemini-1.5-flash",
            system_prompt=PLANNER_SYSTEM_INSTRUCTION
        )
        self.register_tool("rewrite_query", rewrite_query)
        self.register_tool("analyze_parameters", analyze_parameters)

    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"{self.name} processing: '{task_description}'")
        
        # Call query rewriting tool
        optimized_query = rewrite_query(task_description)
        params = analyze_parameters(context)
        
        # Invoke LLM Gateway
        prompt = f"Optimize and map parameters for task: '{optimized_query}'\nRules: {params}"
        response = await llm_gateway.generate(
            model=self.default_model,
            prompt=prompt,
            system_instruction=self.system_prompt
        )
        
        return {
            "optimized_query": optimized_query,
            "params": params,
            "llm_planning_output": response
        }
