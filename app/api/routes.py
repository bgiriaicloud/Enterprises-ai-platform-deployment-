import uuid
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.schemas.request import WorkflowRequest, ApprovalRequest
from app.schemas.response import WorkflowResponse, HealthResponse, AgentResponse
from app.api.dependencies import get_current_user, get_db_session
from app.supervisor.workflow_manager import WorkflowManager
from app.supervisor.human_approval import ApprovalRegistry

from app.api.authentication import router as auth_router

logger = logging.getLogger(__name__)
router = APIRouter()
router.include_router(auth_router)

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Retrieve system microservices health metrics."""
    return HealthResponse(status="healthy", message="All systems nominal.")

@router.post("/agent/execute", response_model=WorkflowResponse, status_code=status.HTTP_202_ACCEPTED)
async def execute_agent_workflow(
    payload: WorkflowRequest,
    current_user = Depends(get_current_user)
):
    """Trigger a stateful multi-agent cooperative graph execution task."""
    logger.info(f"User {current_user.id} initiated task: {payload.prompt}")
    
    # Generate unified workflow trace tracking ID
    workflow_id = str(uuid.uuid4())
    
    # Dispatch workflow execution in supervisor manager
    workflow_manager = WorkflowManager()
    asyncio_task = workflow_manager.dispatch_async(
        workflow_id=workflow_id,
        user_id=current_user.id,
        prompt=payload.prompt,
        config_override=payload.config
    )
    
    return WorkflowResponse(
        workflow_id=workflow_id,
        status="running",
        message="Workflow execution dispatched asynchronously."
    )

@router.get("/workflows/{workflow_id}", response_model=WorkflowResponse)
async def get_workflow_status(
    workflow_id: str,
    current_user = Depends(get_current_user)
):
    """Fetch real-time snapshot parameters for a specific workflow thread."""
    manager = WorkflowManager()
    state = await manager.get_workflow_state(workflow_id)
    if not state:
        raise HTTPException(status_code=404, detail="Workflow trace thread not found.")
    return WorkflowResponse(
        workflow_id=workflow_id,
        status=state.get("status", "unknown"),
        steps=state.get("steps", []),
        output=state.get("output"),
        message="Workflow execution snapshot retrieved successfully."
    )

@router.post("/workflows/{workflow_id}/approve")
async def register_human_approval(
    workflow_id: str,
    payload: ApprovalRequest,
    current_user = Depends(get_current_user)
):
    """Receive and commit manual intervention approvals from administrators."""
    registry = ApprovalRegistry()
    success = await registry.submit_decision(
        workflow_id=workflow_id,
        approved=payload.approved,
        comments=payload.comments,
        operator_id=current_user.id
    )
    if not success:
        raise HTTPException(
            status_code=400, 
            detail="Workflow thread is not waiting for manual approval or has expired."
        )
    return {"status": "success", "message": "Manual review checkpoint committed."}
