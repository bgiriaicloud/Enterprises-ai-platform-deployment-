import pytest
from app.schemas.workflow import AgentTask
from app.supervisor.task_dispatcher import TaskDispatcher

@pytest.mark.asyncio
async def test_task_dispatcher_routing():
    """Verify that the TaskDispatcher resolves agent keys and triggers run loops successfully."""
    dispatcher = TaskDispatcher()
    
    # Create test task targeting 'planner' agent
    task = AgentTask(
        task_id="test_task_001",
        assigned_agent="planner",
        description="Write an execution blueprint.",
        status="pending"
    )
    context = {"workflow_id": "test_001", "prompt": "Mock prompt info"}
    
    result = await dispatcher.dispatch_task(task, context)
    
    assert result is not None
    assert "status" in result
    assert result["status"] == "success"
    assert "result" in result

@pytest.mark.asyncio
async def test_task_dispatcher_unregistered_agent():
    """Verify that dispatcher handles requests to run unregistered agents gracefully with error responses."""
    dispatcher = TaskDispatcher()
    task = AgentTask(
        task_id="test_task_002",
        assigned_agent="unregistered_agent_name",
        description="Do some work.",
        status="pending"
    )
    
    result = await dispatcher.dispatch_task(task, {})
    assert result["status"] == "error" or "error" in result
