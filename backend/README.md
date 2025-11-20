# AIOps Demo - Backend

> **Note:** This is the backend component of the AIOps Demo system.  
> See the [main project README](../README.md) for the complete system overview.

A FastAPI backend application for event notification management with llama-stack integration.

## Features

- **Event Notification Management**: REST API endpoints to receive and store event notifications
- **SQLite Database**: Persistent storage for event data
- **Llama Stack Integration**: Shared ReAct agent initialized once on startup and reused for all event processing
- **MCP Tools Support**: Configurable tool groups via environment variables for agent capabilities
- **Asynchronous Processing**: Fast API responses with background agent processing
- **Conversation Retrieval**: Access conversation history by session ID
- **Environment Configuration**: Configurable via `.env` file

## Requirements

- Python 3.12+
- uv package manager
- Llama Stack server running (default: http://localhost:8321)

## Installation

1. Install dependencies using uv:
```bash
uv sync
```

2. Create a `.env` file (or copy from `env.template`):
```bash
LLAMA_STACK_URL=http://localhost:8321
DATABASE_PATH=./data/event_store.db
MODEL_NAME=qwen3/qwen3-8b-vllm
TOOL_GROUPS=mcp::aap
AGENT_INSTRUCTIONS=You are a helpful assistant analyzing system events...
API_HOST=0.0.0.0
API_PORT=8000
```

## Usage

Run the application:
```bash
uv run python -m app.main
```

Or using uvicorn directly:
```bash
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## API Endpoints

### POST /events
Submit an event notification. **Returns immediately** while agent processes the event asynchronously.

**Request Body:**
```json
{
  "id": "string",
  "error": "string",
  "hostname": "string",
  "message": "string"
}
```

**Response:**
```json
{
  "status": "accepted",
  "event_id": "string",
  "database_id": 123,
  "session_id": "string",
  "message": "Event accepted and processing asynchronously"
}
```

**Status Flow:**
- `pending` → Event received and stored
- `processing` → Session created, agent analyzing
- `processed` → Agent completed analysis
- `error` → Processing failed

### GET /events
List all events from the event_store table.

**Query Parameters:**
- `skip`: Number of records to skip (default: 0)
- `limit`: Maximum number of records to return (default: 100)

**Note:** The `turn_response` field is excluded from list responses for performance (it can contain large JSON data). Use `GET /events/{event_id}` to retrieve the full event including the turn_response.

### GET /events/{event_id}
Retrieve a specific event by its database ID (includes the full `turn_response` field).

### GET /agent-turn-flow/{event_id}
Retrieve agent turn flow for a given event ID from database.

**Response:**
```json
{
  "event_id": 1,
  "content": "{\"turns\": [...], \"session_info\": {...}}"
}
```

Note: `content` is a JSON string containing the turn response data stored in the database after agent processing.

### GET /health
Health check endpoint.

## Database Schema

The `event_store` table contains:
- `id`: Integer (primary key, auto-increment)
- `event_id`: String (from notification)
- `error`: String
- `hostname`: String
- `message`: String
- `sessionid`: String (unique session ID for each event)
- `status`: String (pending → processing → processed/error)
- `turn_response`: String (JSON string of agent turn response)
- `created_at`: DateTime (timestamp when event was created)
- `updated_at`: DateTime (automatically updated when row is modified)

## Configuration

All configuration is managed via environment variables in the `.env` file:

- `LLAMA_STACK_URL`: URL of the llama-stack server
- `DATABASE_PATH`: Path to SQLite database file
- `API_HOST`: API server host
- `API_PORT`: API server port
- `MODEL_NAME`: Model name for llama-stack agent (default: qwen3/qwen3-8b-vllm)
- `TOOL_GROUPS`: Comma-separated list of MCP tool groups to enable for the agent
  - Example: `builtin::websearch,mcp::aap,mcp::servicenow`
  - Leave empty to disable tools
- `AGENT_INSTRUCTIONS`: Instructions that define the agent's behavior and workflow
  - Customize to change how the agent analyzes and responds to events
  - Can be updated without code changes

## Architecture

### Agent Lifecycle

The application creates a **single shared agent** when the FastAPI application starts up. This agent is reused for processing all incoming event notifications, providing better performance and resource efficiency compared to creating a new agent for each event.

**Startup Flow:**
1. Application starts → Database initialized
2. Agent created via `initialize_agent()` with llama-stack-client
   - Loads MCP tool groups from environment variables
   - Configures ReAct agent with specified tools
3. Agent stored globally and ready to process events

**Event Processing Flow (Asynchronous):**
1. Event notification received via POST `/events`
2. Event stored in database immediately with status "pending"
3. **New session created** for the event using the shared agent
4. Database updated with session_id and status "processing"
5. **Response returned immediately** to caller (non-blocking)
6. Agent processes turn asynchronously in background
7. After turn completes, database row updated with:
   - Status changed to "processed" (or "error" if failed)
   - Updated timestamp automatically refreshed

**Key Benefits:**
- **Fast API Response**: Endpoint returns immediately without waiting for agent processing
- **Asynchronous Processing**: Agent analysis happens in background
- **One Agent, Multiple Sessions**: Single agent instance handles all events through separate sessions
- **Session Isolation**: Each event gets its own conversation session for tracking
- **Automatic Timestamps**: Database tracks creation and modification times
- **Status Tracking**: Event status shows progression (pending → processing → processed/error)
- **Conversation History**: Each session can be retrieved later via the `/conversations/{session_id}` endpoint

