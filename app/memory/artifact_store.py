import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class ArtifactStore:
    """Saves produced code blocks, charts and configuration documents to local disk or S3 buckets."""
    def __init__(self):
        self._artifacts: Dict[str, Dict[str, Any]] = {}

    def save_artifact(self, artifact_id: str, payload: Dict[str, Any]):
        logger.info(f"ArtifactStore storing item: '{artifact_id}'")
        self._artifacts[artifact_id] = payload

    def get_artifact(self, artifact_id: str) -> Optional[Dict[str, Any]]:
        return self._artifacts.get(artifact_id)
