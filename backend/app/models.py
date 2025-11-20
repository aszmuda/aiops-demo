"""Pydantic models for API request/response validation."""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class EventNotification(BaseModel):
    """Event notification request model."""
    
    id: str
    error: Optional[str] = None
    hostname: Optional[str] = None
    message: Optional[str] = None


class EventStoreResponse(BaseModel):
    """Event store response model."""
    
    id: int
    event_id: str
    error: Optional[str] = None
    hostname: Optional[str] = None
    message: Optional[str] = None
    sessionid: Optional[str] = None
    status: Optional[str] = None
    turn_response: Optional[str] = None  # JSON string of turn response
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class EventStoreListResponse(BaseModel):
    """Event store list response model (excludes large turn_response field)."""
    
    id: int
    event_id: str
    error: Optional[str] = None
    hostname: Optional[str] = None
    message: Optional[str] = None
    sessionid: Optional[str] = None
    status: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class AgentTurnFlowResponse(BaseModel):
    """Agent turn flow response model."""
    
    event_id: int
    content: str  # JSON string containing turn response data

