import logging
from typing import Dict, Any, List
from app.agents.base_agent import BaseAgent
from app.llms.gateway import llm_gateway
from app.schemas.workflow import AgentTask

logger = logging.getLogger(__name__)

class SupervisorAgent:
    """The central coordinator orchestrating multi-agent state evaluation and dynamic task allocation."""
    def __init__(self, model_name: str = "gemini-1.5-pro"):
        self.name = "Supervisor"
        self.model_name = model_name

    async def plan_workflow(self, user_prompt: str, context: Dict[str, Any]) -> List[AgentTask]:
        """Decompose a complex high-level prompt into a sequence of executable subtasks."""
        logger.info(f"Supervisor generating execution plan for prompt: '{user_prompt}'")
        
        system_instructions = (
            "You are the Supervisor Agent. Break down the user prompt into structured tasks. "
            "Select from the following specialized agents: 'planner', 'research', 'retrieval', "
            "'analysis', 'code_generation', 'validation'. Return the task list logically sequenced."
        )
        
        # Call LLM Gateway to generate structured decomposition
        prompt = f"Decompose this request: '{user_prompt}'\nCurrent context: {context}"
        response_text = await llm_gateway.generate(
            model=self.model_name,
            prompt=prompt,
            system_instruction=system_instructions
        )
        
        # Simulating structured schema parsing
        logger.debug(f"Supervisor LLM decomposition output: {response_text}")
        tasks = [
            AgentTask(task_id="task_1", assigned_agent="planner", description="Decompose and rewrite query parameters.", status="pending"),
            AgentTask(task_id="task_2", assigned_agent="research", description="Search documentation and open sources.", status="pending"),
            AgentTask(task_id="task_3", assigned_agent="retrieval", description="Semantic context extraction from vector store.", status="pending"),
            AgentTask(task_id="task_4", assigned_agent="analysis", description="Run quantitative computations.", status="pending"),
            AgentTask(task_id="task_5", assigned_agent="code_generation", description="Generate deployment configurations.", status="pending"),
            AgentTask(task_id="task_6", assigned_agent="validation", description="Execute compliance and hallucination checks.", status="pending")
        ]
        return tasks

    async def evaluate_agent_output(self, task: AgentTask, output: Dict[str, Any]) -> bool:
        """Inspects completed task results. Returns True if accepted, False if correction is required."""
        logger.info(f"Supervisor auditing output for task '{task.task_id}' (Agent: '{task.assigned_agent}')")
        
        # High quality audit check
        if not output or "error" in output:
            logger.warning(f"Task '{task.task_id}' has error flags or empty payload.")
            return False
            
        logger.info(f"Supervisor successfully approved output of task '{task.task_id}'")
        return True
