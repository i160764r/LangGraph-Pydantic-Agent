from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

class RefundRequest(BaseModel):
    """Payload requiring human approval."""
    customer_id: str = Field(description="Unique customer ID")
    amount: float = Field(description="Refund amount requested")
    reason: str = Field(description="Reason for refund")
    approved: Optional[bool] = Field(default=None, description="Human decision flag")

class State(BaseModel):
    """LangGraph state structure."""
    messages: List[Dict[str, Any]] = []
    pending_refund: Optional[RefundRequest] = None
    status: str = "active"
