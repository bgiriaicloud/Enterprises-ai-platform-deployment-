import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

async def database_run_read_query(sql_query: str) -> Dict[str, Any]:
    """Exposed MCP tool for executing standard SQL select reads on corporate PostgreSQL databases."""
    logger.info(f"MCP Database tool running query: '{sql_query}'")
    return {
        "status": "success", 
        "rows": [{"id": 1, "app_name": "payment-api", "health": "healthy"}], 
        "count": 1
    }
