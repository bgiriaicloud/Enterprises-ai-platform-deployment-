import logging
import psutil
from typing import Dict, Any

logger = logging.getLogger(__name__)

class ResourceMonitor:
    """Retrieves physical system resource allocation snapshots (CPU, RAM)."""
    
    @staticmethod
    def get_system_snapshot() -> Dict[str, Any]:
        cpu_usage = psutil.cpu_percent(interval=None)
        ram_usage = psutil.virtual_memory().percent
        logger.debug(f"ResourceMonitor: CPU={cpu_usage}%, RAM={ram_usage}%")
        return {
            "cpu_percent": cpu_usage,
            "ram_percent": ram_usage,
            "status": "nominal" if ram_usage < 85 else "warning"
        }
