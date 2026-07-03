import asyncio
import logging
import random
from typing import Callable, Any, Coroutine

logger = logging.getLogger(__name__)

class AgentRetryHandler:
    """Implements exponential backoff with jitter and fallback mechanisms for robust LLM/Agent execution."""
    def __init__(self, max_retries: int = 3, base_delay: float = 1.0, max_delay: float = 10.0):
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay

    async def execute_with_retry(
        self, 
        func: Callable[..., Coroutine[Any, Any, Any]], 
        *args, 
        fallback_func: Callable[..., Coroutine[Any, Any, Any]] | None = None,
        **kwargs
    ) -> Any:
        """Execute a coroutine with backoff. Attempts fallback on ultimate failure."""
        attempt = 0
        while True:
            try:
                return await func(*args, **kwargs)
            except Exception as e:
                attempt += 1
                logger.warning(
                    f"Execution attempt {attempt} failed for '{func.__name__}': {e}. "
                    f"Retrying..."
                )
                
                if attempt >= self.max_retries:
                    logger.error(f"Execution reached maximum retries ({self.max_retries}).")
                    if fallback_func:
                        logger.info("Executing fallback strategy handler...")
                        try:
                            return await fallback_func(*args, **kwargs)
                        except Exception as fe:
                            logger.error(f"Fallback strategy also failed: {fe}")
                            raise fe
                    raise e
                
                # Exponential backoff with random full jitter
                delay = min(self.max_delay, self.base_delay * (2 ** attempt))
                jittered_delay = delay * (0.5 + random.random() * 0.5)
                logger.info(f"Backing off for {jittered_delay:.2f} seconds before retrying...")
                await asyncio.sleep(jittered_delay)
