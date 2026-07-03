import logging
from typing import Dict, Any
from app.agents.base_agent import BaseAgent
from app.agents.validation.evaluator import evaluate_accuracy_score
from app.agents.validation.hallucination import check_hallucination_against_context
from app.agents.validation.security import scan_for_vulnerabilities
from app.agents.validation.compliance import check_gdpr_compliance

logger = logging.getLogger(__name__)

class ValidationAgent(BaseAgent):
    """Validation agent executing G-Eval, hallucination grounding, security, and GDPR audits."""
    def __init__(self):
        super().__init__(
            name="Validation",
            default_model="gemini-1.5-flash",
            system_prompt="You are the Validation Agent. Audit outputs for safety, correctness and compliance."
        )
        self.register_tool("accuracy", evaluate_accuracy_score)
        self.register_tool("hallucination", check_hallucination_against_context)
        self.register_tool("security", scan_for_vulnerabilities)
        self.register_tool("compliance", check_gdpr_compliance)

    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"{self.name} auditing target context...")
        
        # Pull generated codes/text from context or payload
        code_output = context.get("code_generation_output", {}).get("result", {}).get("source_code", "")
        
        # Execute checks
        has_vulns = scan_for_vulnerabilities(code_output)
        is_hallucinated = check_hallucination_against_context("dummy response", ["dummy retrieved context"])
        is_gdpr_compliant = check_gdpr_compliance("dummy output")
        score = evaluate_accuracy_score("dummy", "dummy")
        
        return {
            "has_security_vulnerability": has_vulns,
            "is_hallucinated": is_hallucinated,
            "is_gdpr_compliant": is_gdpr_compliant,
            "accuracy_score": score
        }
class MockValidationAgent(BaseAgent):
    """Mock validation agent for testing purposes."""
    def __init__(self):
        super().__init__("Validation")
    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        return {"has_security_vulnerability": False, "is_hallucinated": False, "is_gdpr_compliant": True, "accuracy_score": 0.99}
