import logging
from typing import Dict, Any
from app.graph.state import AgentGraphState
from app.supervisor.task_dispatcher import TaskDispatcher
from app.schemas.workflow import AgentTask

logger = logging.getLogger(__name__)

class GraphNodes:
    """Wrapper encapsulating execution nodes acting as vertices in the state graph machine."""
    def __init__(self):
        self.dispatcher = TaskDispatcher()

    async def execute_planner(self, state: AgentGraphState) -> AgentGraphState:
        logger.info(f"Node: 'planner' active in workflow: {state.workflow_id}")
        state.current_node = "planner"
        task = AgentTask(task_id="planner_task", assigned_agent="planner", description=state.prompt, status="running")
        output = await self.dispatcher.dispatch_task(task, state.dict())
        state.planner_output = output
        state.logs.append("Planner node executed successfully.")
        return state

    async def execute_research(self, state: AgentGraphState) -> AgentGraphState:
        logger.info(f"Node: 'research' active in workflow: {state.workflow_id}")
        state.current_node = "research"
        task = AgentTask(task_id="research_task", assigned_agent="research", description="Search knowledge systems.", status="running")
        output = await self.dispatcher.dispatch_task(task, state.dict())
        state.research_output = output
        state.logs.append("Research node executed successfully.")
        return state

    async def execute_retrieval(self, state: AgentGraphState) -> AgentGraphState:
        logger.info(f"Node: 'retrieval' active in workflow: {state.workflow_id}")
        state.current_node = "retrieval"
        task = AgentTask(task_id="retrieval_task", assigned_agent="retrieval", description="Semantic DB search.", status="running")
        output = await self.dispatcher.dispatch_task(task, state.dict())
        state.retrieval_output = output
        state.logs.append("Retrieval node executed successfully.")
        return state

    async def execute_analysis(self, state: AgentGraphState) -> AgentGraphState:
        logger.info(f"Node: 'analysis' active in workflow: {state.workflow_id}")
        state.current_node = "analysis"
        task = AgentTask(task_id="analysis_task", assigned_agent="analysis", description="Run dataframe analytical steps.", status="running")
        output = await self.dispatcher.dispatch_task(task, state.dict())
        state.analysis_output = output
        state.logs.append("Analysis node executed successfully.")
        return state

    async def execute_code_generation(self, state: AgentGraphState) -> AgentGraphState:
        logger.info(f"Node: 'code_generation' active in workflow: {state.workflow_id}")
        state.current_node = "code_generation"
        task = AgentTask(task_id="code_gen_task", assigned_agent="code_generation", description="Generate deployment templates.", status="running")
        output = await self.dispatcher.dispatch_task(task, state.dict())
        state.code_generation_output = output
        state.logs.append("Code Generation node executed successfully.")
        return state

    async def execute_validation(self, state: AgentGraphState) -> AgentGraphState:
        logger.info(f"Node: 'validation' active in workflow: {state.workflow_id}")
        state.current_node = "validation"
        task = AgentTask(task_id="validation_task", assigned_agent="validation", description="Execute guardrail and hallucination checks.", status="running")
        output = await self.dispatcher.dispatch_task(task, state.dict())
        state.validation_output = output
        state.logs.append("Validation node executed successfully.")
        return state
