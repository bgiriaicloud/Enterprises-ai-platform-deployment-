import logging
from typing import Dict, Any
from app.agents.base_agent import BaseAgent
from app.agents.code_generation.terraform import generate_terraform_module
from app.agents.code_generation.kubernetes import generate_kubernetes_manifest
from app.agents.code_generation.python import generate_python_service
from app.agents.code_generation.testing import generate_pytest_suite

logger = logging.getLogger(__name__)

class CodeAgent(BaseAgent):
    """Code agent generating clean python classes, terraform structures, and pytest configurations."""
    def __init__(self):
        super().__init__(
            name="CodeGeneration",
            default_model="gemini-1.5-flash",
            system_prompt="You are the Code Generation Agent. Output clean, documented and formatted code files."
        )
        self.register_tool("terraform", generate_terraform_module)
        self.register_tool("kubernetes", generate_kubernetes_manifest)
        self.register_tool("python", generate_python_service)
        self.register_tool("testing", generate_pytest_suite)

    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"{self.name} processing: '{task_description}'")
        
        # Simulating conditional template generation based on task descriptions
        python_code = generate_python_service("PaymentService")
        test_code = generate_pytest_suite("payment")
        manifest = generate_kubernetes_manifest("payment-api", 8080)
        
        return {
            "source_code": python_code,
            "test_suite": test_code,
            "kubernetes_manifest": manifest
        }
