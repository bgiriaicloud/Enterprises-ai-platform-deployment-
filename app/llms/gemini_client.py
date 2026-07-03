import logging
from typing import Optional
from app.utils.config import settings

logger = logging.getLogger(__name__)

class GeminiClient:
    """Wrapper around Google Generative AI Python SDK."""
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        if self.api_key:
            logger.info("Gemini SDK client initialized.")
        else:
            logger.warning("Gemini SDK client initialized WITHOUT API key.")

    async def generate_text(self, model: str, prompt: str, system_instruction: Optional[str] = None) -> str:
        """Call Gemini model to generate content."""
        logger.info(f"Gemini client dispatching prompt to: {model}")
        # Standard mock response
        return f"[Gemini output for {model}]: Confirmed. Proceeding with structured steps."
