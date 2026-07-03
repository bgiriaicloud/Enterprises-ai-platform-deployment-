import logging
import json
import sys
from datetime import datetime, timezone

class JSONFormatter(logging.Formatter):
    """Standardized structured logger formatting log entries into parsing-friendly JSON formats."""
    def format(self, record: logging.LogRecord) -> str:
        log_payload = {
            "timestamp": datetime.fromtimestamp(record.created, tz=timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "file": record.pathname,
            "line": record.lineno
        }
        # Include custom correlation ID tags if present
        if hasattr(record, "correlation_id"):
            log_payload["correlation_id"] = record.correlation_id
            
        return json.dumps(log_payload)

def configure_structured_logging(level: str = "INFO"):
    """Binds standard JSON formatter streams to standard stdout outputs."""
    root = logging.getLogger()
    root.setLevel(level)
    
    # Remove existing handlers
    for handler in list(root.handlers):
        root.removeHandler(handler)
        
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JSONFormatter())
    root.addHandler(handler)
    
    logging.info("JSON structured logging configured successfully.")
