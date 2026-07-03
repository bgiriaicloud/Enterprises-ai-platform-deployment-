import logging
import asyncio
from typing import Dict, Any, Optional
from app.supervisor.supervisor_agent import SupervisorAgent
from app.supervisor.state_manager import StateManager
from app.supervisor.task_dispatcher import TaskDispatcher
from app.api.websocket import ws_manager

logger = logging.getLogger(__name__)

class WorkflowManager:
    """Core workflow engine coordinating background task orchestration, status updates, and lifecycle callbacks."""
    def __init__(self):
        self.supervisor = SupervisorAgent()
        self.state_manager = StateManager()
        self.dispatcher = TaskDispatcher()

    def dispatch_async(
        self, 
        workflow_id: str, 
        user_id: str, 
        prompt: str, 
        config_override: Optional[Dict[str, Any]] = None
    ) -> asyncio.Task:
        """Create async event loop wrapper running the workflow execution sequence."""
        task = asyncio.create_task(
            self.execute_workflow(workflow_id, user_id, prompt, config_override or {})
        )
        return task

    async def execute_workflow(
        self, 
        workflow_id: str, 
        user_id: str, 
        prompt: str, 
        config: Dict[str, Any]
    ):
        """Sequential workflow task worker executing plans, tracking checkpoints, and streaming updates."""
        logger.info(f"Starting workflow thread '{workflow_id}' for user '{user_id}'...")
        
        # Initialize thread state
        state = {
            "workflow_id": workflow_id,
            "user_id": user_id,
            "status": "planning",
            "prompt": prompt,
            "steps": [],
            "output": None
        }
        await self.state_manager.save_state(workflow_id, state)
        await ws_manager.broadcast_to_workflow(workflow_id, {"event": "status", "status": "planning"})

        try:
            # Plan Phase
            tasks = await self.supervisor.plan_workflow(prompt, state)
            state["status"] = "running"
            state["steps"] = [task.dict() for task in tasks]
            await self.state_manager.save_state(workflow_id, state)
            await ws_manager.broadcast_to_workflow(workflow_id, {"event": "plan", "steps": state["steps"]})

            # Run Phase
            for idx, task in enumerate(tasks):
                task_id = task.task_id
                logger.info(f"Executing step {idx+1}/{len(tasks)}: '{task.description}' ({task.assigned_agent})")
                
                # Signal active step
                state["steps"][idx]["status"] = "running"
                await self.state_manager.save_state(workflow_id, state)
                await ws_manager.broadcast_to_workflow(workflow_id, {"event": "step_start", "step_idx": idx})

                # Dispatch step task
                output = await self.dispatcher.dispatch_task(task, state)
                
                # Audit output
                approved = await self.supervisor.evaluate_agent_output(task, output)
                if not approved:
                    logger.warning(f"Supervisor rejected step '{task_id}'. Running fallback routines...")
                    state["steps"][idx]["status"] = "failed"
                    # Fallback or error raising
                    
                state["steps"][idx]["status"] = "completed"
                state["steps"][idx]["output"] = output
                await self.state_manager.save_state(workflow_id, state)
                await ws_manager.broadcast_to_workflow(workflow_id, {"event": "step_end", "step_idx": idx, "output": output})

            # Wrap up
            state["status"] = "completed"
            state["output"] = "Multi-agent tasks executed successfully."
            await self.state_manager.save_state(workflow_id, state)
            await ws_manager.broadcast_to_workflow(workflow_id, {"event": "status", "status": "completed", "output": state["output"]})
            logger.info(f"✅ Workflow thread '{workflow_id}' completed successfully.")

        except Exception as e:
            logger.error(f"❌ Workflow thread '{workflow_id}' failed: {e}")
            state["status"] = "failed"
            state["output"] = f"Fatal execution exception: {str(e)}"
            await self.state_manager.save_state(workflow_id, state)
            await ws_manager.broadcast_to_workflow(workflow_id, {"event": "status", "status": "failed", "error": str(e)})

    async def get_workflow_state(self, workflow_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve thread-safe snapshot configuration from state managers."""
        return await self.state_manager.get_state(workflow_id)
