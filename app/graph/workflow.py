import logging
from typing import Dict, Any, Callable, Awaitable
from app.graph.state import AgentGraphState
from app.graph.nodes import GraphNodes
from app.graph.conditional_edges import ConditionalEdges

logger = logging.getLogger(__name__)

class CompiledStateGraph:
    """Simulates a LangGraph compiled execution state machine orchestrating nodes and router transits."""
    def __init__(self):
        self.nodes_impl = GraphNodes()
        # Define transitions map
        self.nodes: Dict[str, Callable[[AgentGraphState], Awaitable[AgentGraphState]]] = {
            "planner": self.nodes_impl.execute_planner,
            "research": self.nodes_impl.execute_research,
            "retrieval": self.nodes_impl.execute_retrieval,
            "analysis": self.nodes_impl.execute_analysis,
            "code_generation": self.nodes_impl.execute_code_generation,
            "validation": self.nodes_impl.execute_validation
        }

    async def execute(self, state: AgentGraphState) -> AgentGraphState:
        """Traverse nodes dynamically using state parameters and routing edges."""
        logger.info(f"Initiating state graph traversal for workflow ID: {state.workflow_id}")
        
        # Standard sequential flow leading to validation and conditional edge branching
        sequence = ["planner", "research", "retrieval", "analysis", "code_generation", "validation"]
        
        current_idx = 0
        while current_idx < len(sequence):
            current_node = sequence[current_idx]
            
            # Execute node
            node_func = self.nodes[current_node]
            state = await node_func(state)
            
            # Check for errors
            if state.status == "failed" or state.errors:
                logger.error(f"Execution failed inside node '{current_node}'. Stopping graph.")
                state.status = "failed"
                return state
                
            current_idx += 1

        # Evaluate conditional routing after validation
        next_node = ConditionalEdges.route_after_validation(state)
        
        if next_node == "planner":
            # Re-execute loop once
            logger.info("Executing correction loop starting back from planner node...")
            state = await self.nodes["planner"](state)
            state = await self.nodes["code_generation"](state)
            state = await self.nodes["validation"](state)
            
            # Final validation check
            final_route = ConditionalEdges.route_after_validation(state)
            if final_route == "planner":
                state.status = "failed"
                
        return state
