"""Llama Stack integration functions."""
import asyncio
import uuid
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from llama_stack_client import LlamaStackClient, Agent
from llama_stack_client.lib.agents.react.agent import ReActAgent
from llama_stack_client.lib.agents.react.tool_parser import ReActOutput
from app.config import settings


# Global agent instance (initialized on startup)
_agent = None
_client = None
_agent_id = "aiops_event_agent"


def get_llama_client() -> LlamaStackClient:
    """Get or create Llama Stack client."""
    global _client
    if _client is None:
        _client = LlamaStackClient(base_url=settings.llama_stack_url)
    return _client


async def initialize_agent() -> Dict[str, Any]:
    """
    Initialize the Agent once on application startup with MCP tool groups.
    
    Returns:
        Agent initialization response
    """
    global _agent, _agent_id
    
    try:
        client = get_llama_client()
        
        # Get tool groups and instructions from configuration
        tool_groups = settings.get_tool_groups_list()
        
        # Create agent configuration
        agent_config = dict(
            model = settings.model_name,
            tools = tool_groups,
            enable_session_persistence = True,
            instructions = settings.agent_instructions,
            sampling_params = {"strategy": {"type": "greedy", "max_tokens": 4096}},
            response_format = {
                "type": "json_schema",
                "json_schema": ReActOutput.model_json_schema(),
            },
        )
        
        
        _agent = ReActAgent(client, **agent_config)
        _agent_id = _agent.agent_id
        
        return {
            "status": "agent_initialized",
            "agent_id": _agent_id,
            "tool_groups": tool_groups
        }

    except Exception as e:
        return {"status": "error", "error": str(e), "message": "Failed to initialize agent"}


async def _process_turn(
    session_id: str,
    event_message: str,
    db_event_id: int
) -> None:
    """
    Background task to process agent turn and update database after completion.
    
    Args:
        session_id: Session ID for the agent
        event_message: Message to send to the agent
        db_event_id: Database event row ID to update
    """
    global _agent
    
    try:
        # Send turn to the agent (this may take time)
        turn_response = _agent.create_turn(
            messages=[{
                "role": "user",
                "content": event_message
            }],
            session_id=session_id,
            stream=False,
        )
        
        # Convert turn response to JSON string
        turn_response_json = json.dumps(turn_response.to_dict(), default=str)
        
        from app.database import SessionLocal, EventStore
        db = SessionLocal()
        try:
            db_event = db.query(EventStore).filter(EventStore.id == db_event_id).first()
            if db_event:
                db_event.status = "processed"
                db_event.turn_response = turn_response_json
                db.commit()
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error processing turn for session {session_id}: {e}")
        # Try to update status to error
        try:
            from app.database import SessionLocal, EventStore
            db = SessionLocal()
            try:
                db_event = db.query(EventStore).filter(EventStore.id == db_event_id).first()
                if db_event:
                    db_event.status = "error"
                    db.commit()
            finally:
                db.close()
        except Exception as db_error:
            print(f"Error updating database: {db_error}")


async def process_event_with_agent(
    event_data: Dict[str, Any],
    db_event_id: int
) -> Dict[str, Any]:
    """
    Process an event using the existing agent and create a new session.
    Returns immediately after creating session, processes turn asynchronously.
    
    Args:
        event_data: Event notification data containing id, error, hostname, message
        db_event_id: Database event row ID for updating after processing
        
    Returns:
        Agent processing response with session_id
    """
    global _agent, _agent_id
    
    if _agent is None:
        return {"status": "error", "error": "Agent not initialized", "session_id": None}
    
    try:
        # Create a new session for this event
        session_id = _agent.create_session(session_name=f"agent_session_{uuid.uuid4()}")
        
        # Prepare event message for the agent
        event_message = f"""
        New system event received:
        - Error: {event_data.get('error', 'N/A')}
        - Message: {event_data.get('message', 'N/A')}
        - Hostname: {event_data.get('hostname', 'N/A')}
        """
        
        # Create background task to process turn asynchronously
        asyncio.create_task(
            _process_turn(session_id, event_message, db_event_id)
        )
        
        # Return immediately with session_id
        response = {
            "status": "processing",
            "agent_id": _agent_id,
            "session_id": session_id,
            "event_id": event_data.get("id"),
            "message": f"Event session created, processing asynchronously"
        }
        
        return response
    except Exception as e:
        return {"status": "error", "error": str(e), "session_id": None}


async def get_agent_turn_flow(event_id: int) -> str:
    """
    Retrieve agent turn flow for a given event_id from database.
    
    Args:
        event_id: Event store primary key (id)
        
    Returns:
        JSON string containing turn response data
    """
    try:
        from app.database import SessionLocal, EventStore
        db = SessionLocal()
        
        try:
            # Find the event by primary key
            db_event = db.query(EventStore).filter(EventStore.id == event_id).first()
            
            if db_event and db_event.turn_response:
                # Return the stored turn response
                return db_event.turn_response
            elif db_event:
                # Event exists but no turn response yet
                error_response = {
                    "error": "Turn response not yet available",
                    "event_id": event_id,
                    "session_id": db_event.sessionid,
                    "status": db_event.status,
                    "message": "Processing may still be in progress"
                }
                return json.dumps(error_response, indent=2)
            else:
                # No event found with this id
                error_response = {
                    "error": "Event not found",
                    "event_id": event_id,
                    "status": "not_found"
                }
                return json.dumps(error_response, indent=2)
                
        finally:
            db.close()
        
    except Exception as e:
        error_response = {
            "error": str(e),
            "event_id": event_id,
            "status": "error"
        }
        return json.dumps(error_response, indent=2)


def get_agent_id() -> str:
    """Get the global agent ID."""
    return _agent_id

