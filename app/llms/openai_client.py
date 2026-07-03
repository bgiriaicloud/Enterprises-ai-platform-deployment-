import logging
from typing import Optional

logger = logging.getLogger(__name__)

class OpenAIClient:
    """Wrapper around OpenAI API standard client."""
    def __init__(self):
        logger.info("OpenAI API client initialized.")

    async def generate_text(self, model: str, prompt: str, system_instruction: Optional[str] = None) -> str:
        logger.info(f"OpenAI client dispatching prompt to: {model}")
        return f"[OpenAI output for {model}]: Process completed successfully."
