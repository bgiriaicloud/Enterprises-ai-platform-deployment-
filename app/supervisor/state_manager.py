import json
import logging
from typing import Dict, Any, Optional
from app.database.redis import redis_client

logger = logging.getLogger(__name__)

class StateManager:
    """Manages reading, writing, and synchronization of active multi-agent execution graphs using Redis."""
    def __init__(self):
        self.in_memory_backup: Dict[str, Dict[str, Any]] = {}

    async def save_state(self, workflow_id: str, state: Dict[str, Any]):
        """Write execution state parameters asynchronously to state databases."""
        # Always write to in-memory backup
        self.in_memory_backup[workflow_id] = state
        
        # Write to Redis if configured
        if redis_client:
            try:
                key = f"workflow_state:{workflow_id}"
                serialized = json.dumps(state)
                # Keep states cached for 24 hours
                await redis_client.set(key, serialized, ex=86400)
                logger.debug(f"Saved state to Redis for workflow_id: {workflow_id}")
            except Exception as e:
                logger.warning(f"Failed writing execution state to Redis: {e}. Defaulting to in-memory store.")

    async def get_state(self, workflow_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve stored state snapshot for a specific active workflow thread."""
        if redis_client:
            try:
                key = f"workflow_state:{workflow_id}"
                data = await redis_client.get(key)
                if data:
                    return json.loads(data)
            except Exception as e:
                logger.warning(f"Error reading execution state from Redis: {e}. Falling back to memory.")
                
        return self.in_memory_backup.get(workflow_id)

    async def clear_state(self, workflow_id: str):
        """Clean up finished state caches."""
        self.in_memory_backup.pop(workflow_id, None)
        if redis_client:
            try:
                key = f"workflow_state:{workflow_id}"
                await redis_client.delete(key)
            except Exception as e:
                logger.error(f"Error purging state cache: {e}")
                
state_manager = StateManager()
