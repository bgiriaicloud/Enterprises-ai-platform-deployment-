from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional

class HealthResponse(BaseModel):
    """Payload returning microservice component health metrics."""
    status: str = Field(..., description="System execution status, e.g. healthy.")
    message: str = Field(..., description="Readable status check description.")

class WorkflowResponse(BaseModel):
    """Payload summarizing real-time status and telemetry results of cooperative agent graphs."""
    workflow_id: str = Field(..., description="Unified tracker execution uuid.")
    status: str = Field(..., description="Workflow execution state (e.g. running, completed, failed, waiting_approval).")
    message: str = Field(..., description="Descriptive status of the tracking execution sequence.")
    steps: Optional[List[Dict[str, Any]]] = Field(default=None, description="Aggregated log of completed state execution node segments.")
    output: Optional[Any] = Field(default=None, description="Consolidated final results produced by the cooperative graph nodes.")

class AgentResponse(BaseModel):
    """Structured response detailing registered specialized agent capabilities."""
    name: str = Field(..., description="Unique name identifier of the specialized agent.")
    role: str = Field(..., description="Main system task domain role assigned to this node.")
    capabilities: List[str] = Field(default_factory=list, description="Array of executable enterprise tools and helper bindings available to the agent.")

class TokenResponse(BaseModel):
    """Payload representing a valid JWT authentication response."""
    access_token: str = Field(..., description="Signed cryptographic JWT security access string.")
    token_type: str = Field("bearer", description="Authorization schema distribution mechanism (always bearer).")

class UserSchema(BaseModel):
    """Account payload detailing active user credentials and RBAC capabilities."""
    id: str = Field(..., description="Primary login identification handle.")
    email: str = Field(..., description="Standard administrative contact email.")
    role: str = Field("user", description="Identified role for RBAC routing logic, typically user or admin.")
    is_active: bool = Field(True, description="Account state boolean flag.")
