import logging
from app.graph.state import AgentGraphState

logger = logging.getLogger(__name__)

class ConditionalEdges:
    """Implements dynamic routing forks and loops based on output validation and guardrail rules."""
    
    @staticmethod
    def route_after_validation(state: AgentGraphState) -> str:
        """Route to next state depending on the validation result."""
        logger.info(f"Conditional Edge Router: Evaluating output for workflow: {state.workflow_id}")
        
        # Check validation output payload
        val_output = state.validation_output or {}
        val_result = val_output.get("result", {})
        
        # Check for errors, security violations or hallucinations
        has_violations = val_result.get("is_hallucinated", False) or val_result.get("has_security_vulnerability", False)
        
        if has_violations:
            # Check loop counter to prevent infinite recursion
            loop_count = sum(1 for step in state.history if step.get("to_node") == "planner")
            if loop_count < 2:
                logger.warning(
                    f"⚠️ Validation checks failed! Violations found. "
                    f"Routing workflow BACK to 'planner' for corrective actions. Loop Count: {loop_count}"
                )
                state.logs.append("Validation failed. Routed back to Planner for corrections.")
                return "planner"
            else:
                logger.error("❌ Critical: Maximum correction loops breached. Terminating with failure.")
                state.errors.append("Validation failed repeatedly. Execution terminated.")
                state.status = "failed"
                return "end"
                
        logger.info("✅ Validation succeeded. Routing workflow to terminal 'end' state.")
        state.status = "completed"
        return "end"
