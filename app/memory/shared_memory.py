import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class SharedMemoryManager:
    """Provides key-value synchronization across specialized agents collaborating on a task."""
    def __init__(self):
        self._store: Dict[str, Any] = {}

    def write(self, key: str, value: Any):
        self._store[key] = value
        logger.debug(f"SharedMemory update: key='{key}'")

    def read(self, key: str) -> Optional[Any]:
        return self._store.get(key)

    def delete(self, key: str):
        self._store.pop(key, None)
