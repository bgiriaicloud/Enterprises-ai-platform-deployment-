import time
import logging
from fastapi import HTTPException, status
from app.database.redis import redis_client
from app.utils.config import settings

logger = logging.getLogger(__name__)

class RedisTokenBucketRateLimiter:
    """Redis-backed rate limiter executing standard token-bucket traffic restriction logic."""
    def __init__(self, tokens_per_minute: int = 60):
        self.capacity = tokens_per_minute
        self.refill_rate = tokens_per_minute / 60.0  # Tokens per second

    async def is_allowed(self, client_id: str) -> bool:
        """Evaluate if the given client is authorized to request resources or is rate-limited."""
        # Check if Redis is connected
        if not redis_client:
            logger.warning("Redis is not configured. Rate limiting bypassed.")
            return True
            
        key_bucket = f"rate_limit:bucket:{client_id}"
        key_last_refill = f"rate_limit:last_refill:{client_id}"
        now = time.time()
        
        # Multi-command pipeline transaction execution
        pipe = redis_client.pipeline()
        pipe.get(key_bucket)
        pipe.get(key_last_refill)
        results = await pipe.execute()
        
        stored_tokens = float(results[0]) if results[0] is not None else float(self.capacity)
        last_refill = float(results[1]) if results[1] is not None else now
        
        # Calculate refill
        elapsed = max(0.0, now - last_refill)
        refilled_tokens = stored_tokens + (elapsed * self.refill_rate)
        current_tokens = min(float(self.capacity), refilled_tokens)
        
        if current_tokens >= 1.0:
            current_tokens -= 1.0
            
            # Commit new bucket states back to Redis cache
            pipe = redis_client.pipeline()
            pipe.set(key_bucket, current_tokens, ex=60)
            pipe.set(key_last_refill, now, ex=60)
            await pipe.execute()
            return True
            
        return False

    async def check_rate_limit(self, client_id: str):
        """Standard helper raises HTTPException if the client has breached usage limits."""
        allowed = await self.is_allowed(client_id)
        if not allowed:
            logger.warning(f"Rate limit breached for user context: {client_id}")
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded. Please wait before executing further actions."
            )

rate_limiter = RedisTokenBucketRateLimiter(tokens_per_minute=settings.RATE_LIMIT_TOKENS_PER_MINUTE)
async def check_global_rate_limit(request_user_id: str = "anonymous"):
    await rate_limiter.check_rate_limit(request_user_id)
