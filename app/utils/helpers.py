import uuid
from datetime import datetime, timezone

def generate_uuid() -> str:
    """Convenience string UUID generator."""
    return str(uuid.uuid4())

def get_current_utc_iso() -> str:
    """Format UTC datetime parameters into standardized string formats."""
    return datetime.now(timezone.utc).isoformat()
