from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from datetime import datetime

class ToolDefinition(BaseModel):
    """Payload representing a registered executable tool or Model Context Protocol schema."""
    name: str = Field(..., description="Actionable command identifier of the tool.")
    description: str = Field(..., description="Details of when and how the supervisor or agent should invoke this function.")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="JSON Schema defining expected arguments, type properties, and constraints.")

class AgentMetadata(BaseModel):
    """Comprehensive attributes tracking specific specialized agent properties."""
    name: str = Field(..., description="Identified agent system name.")
    version: str = Field("1.0.0", description="SemVer version tag of the agent's logic/prompt set.")
    description: str = Field(..., description="Summary details describing system scope and functions.")
    system_prompt_template: str = Field(..., description="The blueprint system instructions template utilized by the runtime model.")
    tools: List[ToolDefinition] = Field(default_factory=list, description="Array of registered functional capabilities available.")

class RetryConfig(BaseModel):
    """Failure fallback execution specifications for agent processing loops."""
    max_attempts: int = Field(3, description="Maximum execution attempt loops before error propagation.")
    backoff_factor: float = Field(2.0, description="Multiplier factor governing exponential delay backoff intervals.")
    initial_delay_seconds: float = Field(1.0, description="Starting pause before performing the first retry loop.")

class AgentConfig(BaseModel):
    """Dynamic operational configuration parameters controlling agent executions."""
    model_name: str = Field("gemini-1.5-pro", description="LLM router target backbone configuration key.")
    temperature: float = Field(0.2, description="Closer to zero values promote deterministic results, higher values boost creativity.")
    max_iterations: int = Field(10, description="Safety recursion boundary limit avoiding infinite thought loops.")
    timeout_seconds: int = Field(120, description="Overall task duration hard timeout constraint.")
    retry_policy: RetryConfig = Field(default_factory=RetryConfig, description="Failure retry policy configurations.")

class AgentMessage(BaseModel):
    """A standard trace logging a single interactive communication loop in an execution stream."""
    sender: str = Field(..., description="Identifier name of the sender entity (e.g. user, supervisor, code_agent).")
    recipient: str = Field(..., description="Identified target addressable system or coordinator model.")
    content: str = Field(..., description="Raw text, thoughts, or serialized structure contents of the turn.")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Context details containing metrics, tool_call_id, or token usage.")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Time index capturing message creation.")
