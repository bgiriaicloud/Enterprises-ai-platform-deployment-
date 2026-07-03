from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class AgentGraphState(BaseModel):
    """The state container passed between execution nodes of the multi-agent graph."""
    workflow_id: str = Field(..., description="The unique session correlation trace identifier.")
    user_id: str = Field(..., description="The executing administrator credentials reference.")
    prompt: str = Field(..., description="The original high-level enterprise user query.")
    
    # Stateful trace elements
    current_node: str = Field("start", description="The current active execution vertex label.")
    history: List[Dict[str, Any]] = Field(default_factory=list, description="Chronological record of state updates and decisions.")
    logs: List[str] = Field(default_factory=list, description="Internal execution telemetry messages.")
    
    # Agent execution outputs
    planner_output: Optional[Dict[str, Any]] = None
    research_output: Optional[Dict[str, Any]] = None
    retrieval_output: Optional[Dict[str, Any]] = None
    analysis_output: Optional[Dict[str, Any]] = None
    code_generation_output: Optional[Dict[str, Any]] = None
    validation_output: Optional[Dict[str, Any]] = None
    
    # Global state attributes
    status: str = Field("running", description="Global execution trace status: running, failed, completed.")
    errors: List[str] = Field(default_factory=list, description="Collection of exceptions encountered during traversal.")
