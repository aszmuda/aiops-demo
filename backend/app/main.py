"""FastAPI application with event notification and conversation endpoints."""
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db, EventStore, init_db
from app.models import (
    EventNotification,
    EventStoreResponse,
    EventStoreListResponse,
    AgentTurnFlowResponse,
)
from app.llama_integration import (
    initialize_agent,
    process_event_with_agent,
    get_agent_turn_flow,
    get_agent_id,
)


# Initialize database on startup
init_db()

app = FastAPI(
    title="AIOps Demo API",
    description="Event notification management with llama-stack integration",
    version="0.1.0",
)


@app.on_event("startup")
async def startup_event():
    """Initialize the agent on application startup."""
    result = await initialize_agent()
    if result.get("status") == "error":
        print(f"Warning: Failed to initialize agent: {result.get('error')}")
    else:
        print(f"Agent initialized successfully: {result.get('agent_id')}")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AIOps Demo API",
        "version": "0.1.0",
        "endpoints": {
            "POST /events": "Submit event notification",
            "GET /events": "List all events",
            "GET /events/{event_id}": "Get specific event",
            "GET /agent-turn-flow/{event_id}": "Get agent turn flow for event",
        },
    }


@app.post("/events", response_model=dict, status_code=201)
async def create_event(
    event: EventNotification,
    db: Session = Depends(get_db),
):
    """
    Receive event notifications and store them in the database.
    Creates a new session using the shared agent for each event.
    Returns immediately while agent processes asynchronously.
    """
    # First, store event in database with pending status
    db_event = EventStore(
        event_id=event.id,
        error=event.error,
        hostname=event.hostname,
        message=event.message,
        sessionid=None,  # Will be updated after session creation
        status="pending",
    )
    
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    
    # Process event with the shared agent (creates session, returns immediately)
    agent_response = await process_event_with_agent(event.model_dump(), db_event.id)
    
    # Update session_id in database
    if agent_response.get("session_id"):
        db_event.sessionid = agent_response.get("session_id")
        db_event.status = "processing"
        db.commit()
        db.refresh(db_event)
    
    return {
        "status": "accepted",
        "event_id": event.id,
        "database_id": db_event.id,
        "session_id": agent_response.get("session_id"),
        "message": "Event accepted and processing asynchronously",
    }


@app.get("/events", response_model=List[EventStoreListResponse])
async def list_events(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """
    Retrieve all events from the event_store table.
    Note: The large turn_response field is excluded from list responses for performance.
    Use GET /events/{event_id} to retrieve the full event including turn_response.
    """
    events = db.query(EventStore).offset(skip).limit(limit).all()
    return events


@app.get("/events/{event_id}", response_model=EventStoreResponse)
async def get_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve a specific event by its database ID.
    """
    event = db.query(EventStore).filter(EventStore.id == event_id).first()
    
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    return event


@app.get("/agent-turn-flow/{event_id}", response_model=AgentTurnFlowResponse)
async def get_turn_flow(event_id: int):
    """
    Retrieve agent turn flow for a given event_id from database.
    Returns event_id and content as JSON string containing turn response.
    """
    content = await get_agent_turn_flow(event_id)
    
    return AgentTurnFlowResponse(
        event_id=event_id,
        content=content,
    )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "llama_stack_url": settings.llama_stack_url}


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True,
    )

