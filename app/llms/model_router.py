import logging

logger = logging.getLogger(__name__)

class ModelRouter:
    """Evaluates task context parameters to dynamically route requests to optimal model families."""
    
    @staticmethod
    def select_model(task_type: str) -> str:
        """Selects optimal model depending on query complexity tags."""
        logger.info(f"ModelRouter routing task type: '{task_type}'")
        
        # Simple routing rules matching enterprise templates
        if task_type in ["planning", "complex_reasoning", "validation"]:
            return "gemini-1.5-pro"
        elif task_type in ["coding", "code_generation"]:
            return "claude-3-5-sonnet"
        
        # Fallback to standard fast models
        return "gemini-1.5-flash"
