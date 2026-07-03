import logging
from app.graph.state import AgentGraphState

logger = logging.getLogger(__name__)

class GraphEdges:
    """Manages simple transitional edges and telemetry between vertices in the state graph."""
    
    @staticmethod
    def transition_telemetry(from_node: str, to_node: str, state: AgentGraphState):
        """Standard trace logger executing on edge transition."""
        logger.info(
            f"Edge Transition: '{from_node}' ──> '{to_node}' | "
            f"Workflow ID: {state.workflow_id} | "
            f"Logs count: {len(state.logs)}"
        )
        # Record history snapshots
        state.history.append({
            "from_node": from_node,
            "to_node": to_node,
            "current_logs": list(state.logs)
        })
