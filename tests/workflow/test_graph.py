import pytest
from app.graph.state import AgentGraphState
from app.graph.workflow import CompiledStateGraph

@pytest.mark.asyncio
async def test_compiled_state_graph_traversal():
    """Verify that a CompiledStateGraph completely processes a starting state through all nodes."""
    graph = CompiledStateGraph()
    starting_state = AgentGraphState(
        workflow_id="test_workflow_123",
        user_id="admin_user",
        prompt="Synthesize and audit a terraform VPC stack."
    )
    
    # Execute state graph
    final_state = await graph.execute(starting_state)
    
    assert final_state.workflow_id == "test_workflow_123"
    assert final_state.status != "running"
    # Ensure logs contain entries showing nodes were executed
    assert len(final_state.logs) > 0
    assert any("Planner node executed" in log for log in final_state.logs)
    assert any("Validation node executed" in log for log in final_state.logs)
