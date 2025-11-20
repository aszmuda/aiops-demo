# Quick Start Guide

Get the AIOps Demo system up and running quickly.

## Prerequisites

- Python 3.12+ installed
- `uv` package manager installed ([Installation guide](https://github.com/astral-sh/uv))
- Llama Stack server running (default: http://localhost:8321)

## Backend Setup

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Install Dependencies

```bash
uv sync
```

This will install all required Python packages.

### 3. Configure Environment

```bash
cp env.template .env
```

Edit `.env` file with your configuration:

```bash
# Required: Llama Stack URL
LLAMA_STACK_URL=http://localhost:8321

# Optional: Customize these as needed
DATABASE_PATH=./data/event_store.db
MODEL_NAME=qwen3/qwen3-8b-vllm
TOOL_GROUPS=mcp::aap
API_HOST=0.0.0.0
API_PORT=8000
```

### 4. Start Backend Server

```bash
uv run python run.py
```

Or using uvicorn directly:

```bash
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The backend API will be available at: **http://localhost:8000**

### 5. Verify Backend

Open your browser to http://localhost:8000/health or use curl:

```bash
curl http://localhost:8000/health
```

You should see:

```json
{
  "status": "healthy",
  "llama_stack_url": "http://localhost:8321"
}
```

## Testing the Backend

### Submit an Event

```bash
curl -X POST http://localhost:8000/events \
  -H "Content-Type: application/json" \
  -d '{
    "id": "evt_001",
    "error": "High CPU usage",
    "hostname": "server-01",
    "message": "CPU usage exceeded 90% threshold"
  }'
```

Response:

```json
{
  "status": "accepted",
  "event_id": "evt_001",
  "database_id": 1,
  "session_id": "agent_session_...",
  "message": "Event accepted and processing asynchronously"
}
```

### List Events

```bash
curl http://localhost:8000/events
```

### Get Specific Event

```bash
curl http://localhost:8000/events/1
```

### Get Conversation

Use the `session_id` from the event response:

```bash
curl http://localhost:8000/conversations/{session_id}
```

## Frontend Setup

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Dependencies

```bash
uv sync
```

This will install all required packages from `pyproject.toml`.

### 3. Configure Environment (Optional)

```bash
cp env.template .env
```

Edit `.env` if your backend is not at the default URL:

```bash
BACKEND_API_URL=http://localhost:8000
```

### 4. Start Frontend Server

```bash
uv run streamlit run app.py
```

Or using the run script:

```bash
./run.sh
```

The frontend will be available at: **http://localhost:8501**

### 5. Verify Frontend

The page should load and show:
- Backend connection status in the sidebar
- Empty events table (if no events exist yet)

## Using the Frontend

### View Events

1. Events are automatically loaded from the backend
2. Click "🔄 Refresh Events" to reload

### Analyze Conversations

1. Select a row in the events table (check the "Select" box)
2. The conversation for that event will appear below
3. View:
   - User input and assistant responses
   - Thought process steps
   - Tool executions
   - Flow diagram of the decision process

## Common Issues

### Issue: "Connection to llama-stack failed"

**Solution:** Ensure Llama Stack server is running at the configured URL.

```bash
# Check if llama-stack is running
curl http://localhost:8321/health
```

### Issue: "Module not found" errors

**Solution:** Ensure you're in the correct directory and dependencies are installed:

**Backend:**
```bash
cd backend
uv sync
```

**Frontend:**
```bash
cd frontend
uv sync
```

### Issue: "Database locked" error

**Solution:** Close any other connections to the SQLite database or delete the database file:

```bash
rm backend/data/event_store.db
```

The database will be recreated on next startup.

### Issue: "Port already in use"

**Solution:** Change the port in your `.env` file:

```bash
API_PORT=8001
```

## Development Tips

### Auto-reload on Code Changes

Use the `--reload` flag with uvicorn:

```bash
uv run uvicorn app.main:app --reload
```

### View API Documentation

FastAPI provides automatic API documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Check Agent Configuration

On startup, check the console output:

```
Agent initialized successfully: unique_agent_id
Initializing agent with tool groups: ['mcp::aap']
```

### Monitor Logs

Watch for processing updates in the console where the server is running.

## Next Steps

1. **Read the Documentation**
   - [Main README](./README.md)
   - [Backend README](./backend/README.md)
   - [Architecture Guide](./backend/ARCHITECTURE.md)

2. **Customize Agent Behavior**
   - [Agent Instructions Guide](./backend/AGENT_INSTRUCTIONS_GUIDE.md)
   - [MCP Tools Guide](./backend/MCP_TOOLS_GUIDE.md)

3. **Explore API Features**
   - [Conversations API Guide](./backend/CONVERSATIONS_API.md)

4. **Understand Project Structure**
   - [Project Structure](./PROJECT_STRUCTURE.md)

## Support

For issues and questions:
- Check the component-specific README files
- Review the architecture documentation
- Examine conversation logs for debugging
- Check llama-stack server logs

## Quick Reference

### Backend Commands

```bash
# From project root
cd backend

# Install dependencies
uv sync

# Run server (development)
uv run python run.py

# Run server (with auto-reload)
uv run uvicorn app.main:app --reload

# Create/update .env
cp env.template .env
```

### Frontend Commands

```bash
# From project root
cd frontend

# Install dependencies
uv sync

# Run frontend
uv run streamlit run app.py

# Or use run script
./run.sh

# Create/update .env
cp env.template .env
```

### API Endpoints

- `POST /events` - Submit event
- `GET /events` - List events
- `GET /events/{id}` - Get event
- `GET /agent-turn-flow/{event_id}` - Get agent turn flow
- `GET /health` - Health check
- `GET /docs` - API documentation

### Configuration Files

- `backend/.env` - Backend environment configuration
- `backend/pyproject.toml` - Backend dependencies (uv-managed)
- `frontend/.env` - Frontend environment configuration
- `frontend/pyproject.toml` - Frontend dependencies (uv-managed)
- `.gitignore` - Git ignore rules

Happy coding! 🚀

