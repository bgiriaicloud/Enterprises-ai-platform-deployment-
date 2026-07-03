import logging
from typing import Optional
from app.llms.gemini_client import GeminiClient
from app.llms.openai_client import OpenAIClient
from app.llms.claude_client import ClaudeClient
from app.llms.llama_client import LlamaClient

logger = logging.getLogger(__name__)

class LLMGateway:
    """The central access gateway for all target LLM operations. Implements fallbacks and telemetry."""
    def __init__(self):
        self.gemini = GeminiClient()
        self.openai = OpenAIClient()
        self.claude = ClaudeClient()
        self.llama = LlamaClient()

    async def generate(
        self, 
        model: str, 
        prompt: str, 
        system_instruction: Optional[str] = None
    ) -> str:
        """Central generator interface with built-in provider fallbacks on rate-limits/errors."""
        logger.info(f"LLMGateway routing request to: '{model}'")
        
        # Route depending on model name substring
        try:
            if "gemini" in model.lower():
                return await self.gemini.generate_text(model, prompt, system_instruction)
            elif "gpt" in model.lower() or "openai" in model.lower():
                return await self.openai.generate_text(model, prompt, system_instruction)
            elif "claude" in model.lower() or "anthropic" in model.lower():
                return await self.claude.generate_text(model, prompt, system_instruction)
            elif "llama" in model.lower():
                return await self.llama.generate_text(model, prompt, system_instruction)
            else:
                # Default fallback
                logger.warning(f"Unrecognized model string '{model}'. Defaulting to Gemini.")
                return await self.gemini.generate_text("gemini-1.5-flash", prompt, system_instruction)
        except Exception as e:
            logger.error(f"LLM Generation failed for model {model}: {e}. Retrying with fallback model...")
            # Automatically try fallback to fast model
            return await self.gemini.generate_text("gemini-1.5-flash", prompt, system_instruction)

llm_gateway = LLMGateway()
