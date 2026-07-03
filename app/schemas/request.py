from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class WorkflowRequest(BaseModel):
    """Payload validating task executions triggered from the client API."""
    prompt: str = Field(..., description="High-level goal instructions for the multi-agent cooperative graph.")
    config: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Override configurations parameters (such as top_p, temperature or model versions).")

class ApprovalRequest(BaseModel):
    """Payload validating human manual checkpoint approvals."""
    approved: bool = Field(..., description="Decision true for proceed, false for cancel/rollback.")
    comments: Optional[str] = Field("", description="Administrator feedback comments detailing instructions.")
