import logging
from typing import Any, Optional
from app.database.redis import redis_client

logger = logging.getLogger(__name__)

class RedisCacheManager:
    """Convenience cache layer wrapper around Redis key-value pools."""
    @staticmethod
    async def get(key: str) -> Optional[str]:
        if redis_client:
            try:
                return await redis_client.get(key)
            except Exception as e:
                logger.error(f"RedisCache get error: {e}")
        return None

    @staticmethod
    async def set(key: str, value: str, ex_seconds: int = 3600):
        if redis_client:
            try:
                await redis_client.set(key, value, ex=ex_seconds)
            except Exception as e:
                logger.error(f"RedisCache set error: {e}")
