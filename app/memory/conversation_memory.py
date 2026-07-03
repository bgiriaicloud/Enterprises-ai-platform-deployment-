import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class ConversationMemory:
    """Manages short-term conversation context histories (messages list)."""
    def __init__(self):
        # Maps session_id -> list of message dictionaries
        self._history: Dict[str, List[Dict[str, Any]]] = {}

    def add_message(self, session_id: str, role: str, content: str):
        if session_id not in self._history:
            self._history[session_id] = []
        self._history[session_id].append({"role": role, "content": content})
        logger.debug(f"Added session message: {session_id} [{role}]")

    def get_messages(self, session_id: str) -> List[Dict[str, Any]]:
        return self._history.get(session_id, [])

    def clear(self, session_id: str):
        self._history.pop(session_id, None)
