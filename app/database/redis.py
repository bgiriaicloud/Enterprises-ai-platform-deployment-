import logging
import redis.asyncio as aioredis
from app.utils.config import settings

logger = logging.getLogger(__name__)

def initialize_redis_client() -> aioredis.Redis | None:
    """Create async Redis client with connection pool configurations."""
    if not settings.REDIS_URL:
        logger.warning("REDIS_URL environment variable is empty. Caches are bypassed.")
        return None
        
    try:
        logger.info(f"Connecting to Redis pool: '{settings.REDIS_URL}'")
        client = aioredis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True,
            max_connections=50
        )
        return client
    except Exception as e:
        logger.error(f"Redis initialization failed: {e}")
        return None

redis_client = initialize_redis_client()
