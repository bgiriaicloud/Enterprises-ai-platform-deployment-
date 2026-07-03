import logging
import hashlib
import time
from typing import Dict, Any

logger = logging.getLogger(__name__)

class ImmutableAuditLog:
    """Maintains a sequential, cryptographically hashed audit record for admin actions."""
    def __init__(self):
        self._last_hash = "0" * 64

    def commit_audit_record(self, operator_id: str, action: str, details: Dict[str, Any]) -> str:
        """Create and hash chain an audit log entry."""
        timestamp = time.time()
        raw_payload = f"{timestamp}|{operator_id}|{action}|{details}|{self._last_hash}"
        
        # Calculate SHA-256 hash chaining
        current_hash = hashlib.sha256(raw_payload.encode("utf-8")).hexdigest()
        
        # Log auditable security events
        logger.info(
            f"SECURE AUDIT RECORD: [{operator_id}] executed [{action}] | "
            f"Hash: {current_hash} | ChainParent: {self._last_hash}"
        )
        
        self._last_hash = current_hash
        return current_hash

audit_log = ImmutableAuditLog()
