import logging
import asyncio
from typing import Dict, Any, Optional
from app.database.redis import redis_client

logger = logging.getLogger(__name__)

class ApprovalRegistry:
    """Manages critical checkpoint suspensions requiring human administrator review."""
    def __init__(self):
        # Maps workflow_id -> asyncio.Event to await human decision
        self.pending_events: Dict[str, asyncio.Event] = {}
        # Maps workflow_id -> decision payload
        self.decisions_registry: Dict[str, Dict[str, Any]] = {}

    async def request_approval(self, workflow_id: str, prompt_message: str) -> bool:
        """Suspend execution of a workflow thread and await manual decision trigger."""
        logger.info(f"Workflow '{workflow_id}' requested human intervention approval. Prompt: '{prompt_message}'")
        
        # Register a synchronization Event
        event = asyncio.Event()
        self.pending_events[workflow_id] = event
        
        # Push notification or write state to Redis if applicable
        if redis_client:
            try:
                key = f"workflow_approval:{workflow_id}"
                await redis_client.set(key, json.dumps({"workflow_id": workflow_id, "prompt": prompt_message, "status": "pending"}), ex=3600)
            except Exception as e:
                logger.warning(f"Failed caching approval state to Redis: {e}")
                
        # Suspend thread and wait for set() call
        try:
            # We can timeout or wait indefinitely. Let's wait for up to 10 minutes (600s)
            await asyncio.wait_for(event.wait(), timeout=600.0)
            decision = self.decisions_registry.get(workflow_id, {"approved": False})
            logger.info(f"Approval received for workflow '{workflow_id}': Approved={decision.get('approved')}")
            return decision.get("approved", False)
        except asyncio.TimeoutError:
            logger.error(f"Manual approval request timed out for workflow: '{workflow_id}'")
            return False
        finally:
            # Clean up synchronization entries
            self.pending_events.pop(workflow_id, None)
            self.decisions_registry.pop(workflow_id, None)

    async def submit_decision(self, workflow_id: str, approved: bool, comments: str, operator_id: str) -> bool:
        """Submit administrator decision, caching inputs and releasing the execution lock."""
        event = self.pending_events.get(workflow_id)
        if not event:
            logger.warning(f"No active approval lock found for workflow: {workflow_id}")
            return False
            
        self.decisions_registry[workflow_id] = {
            "approved": approved,
            "comments": comments,
            "operator_id": operator_id
        }
        
        # Signal suspension release
        event.set()
        
        # Clean up Redis records
        if redis_client:
            try:
                await redis_client.delete(f"workflow_approval:{workflow_id}")
            except Exception as e:
                logger.error(f"Error purging approval cache: {e}")
                
        return True
