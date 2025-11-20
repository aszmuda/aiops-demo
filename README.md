# AIOps Demo

A comprehensive event notification management system with AI-powered analysis and automation capabilities.

## Project Structure

This project consists of two main components:

```
aiops-demo/
├── backend/          # FastAPI backend with llama-stack integration
├── frontend/         # Frontend application (coming soon)
└── README.md         # This file
```

## Components

### Backend

The backend is a FastAPI application that:
- Receives and stores event notifications
- Integrates with llama-stack for AI-powered event analysis
- Supports MCP (Model Context Protocol) tools for automation
- Provides REST API endpoints for event and conversation management
- Uses SQLite for persistent storage

**Technologies:**
- Python 3.12+
- FastAPI
- llama-stack-client
- SQLAlchemy
- SQLite

**[View Backend Documentation →](./backend/README.md)**

### Frontend

Streamlit-based web application for visualizing events and analyzing AI conversations.

**Technologies:**
- Python 3.12+
- uv (package manager)
- Streamlit
- Pandas
- Plotly

**Features:**
- Interactive event table with row selection
- Conversation visualization with thought process
- Tool execution display
- Flow diagram of agent decision-making
- Real-time backend API integration
- Fast dependency management with uv

**[View Frontend Documentation →](./frontend/README.md)**

## Quick Start

### Backend

```bash
cd backend
uv sync
cp env.template .env
# Edit .env with your configuration
uv run python run.py
```

The backend API will be available at `http://localhost:8000`

### Frontend

```bash
cd frontend
uv sync
cp env.template .env
# Edit .env if needed (default: http://localhost:8000)
uv run streamlit run app.py
```

The frontend will be available at `http://localhost:8501`

## Features

### Event Management
- REST API for receiving event notifications
- Persistent storage in SQLite database
- Automatic timestamp tracking
- Status tracking (pending → processing → processed)

### AI-Powered Analysis
- Llama-stack integration with ReAct agents
- Configurable agent instructions via environment variables
- Asynchronous event processing
- Session-based conversation tracking

### MCP Tools Integration
- Support for multiple tool groups (AAP, ServiceNow, websearch, etc.)
- Configurable via environment variables
- Extensible architecture for custom tools

### API Endpoints

- `POST /events` - Submit event notifications
- `GET /events` - List all events
- `GET /events/{event_id}` - Get specific event
- `GET /agent-turn-flow/{event_id}` - Retrieve agent turn flow
- `GET /health` - Health check

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                   Client/Frontend                    │
└───────────────────────┬─────────────────────────────┘
                        │ HTTP REST API
┌───────────────────────▼─────────────────────────────┐
│                  FastAPI Backend                     │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────┐ │
│  │   Event API  │  │  Conv API    │  │  Database │ │
│  └──────┬───────┘  └──────┬───────┘  └─────┬─────┘ │
│         │                  │                 │       │
│  ┌──────▼──────────────────▼─────────────────▼────┐ │
│  │        Llama Integration Layer                  │ │
│  │  - ReAct Agent (global, persistent)            │ │
│  │  - Session Management                          │ │
│  │  - Asynchronous Processing                     │ │
│  └──────────────────────┬──────────────────────────┘ │
└─────────────────────────┼──────────────────────────┘
                          │
┌─────────────────────────▼──────────────────────────┐
│              Llama Stack Server                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │     LLM      │  │  MCP Tools   │  │ Sessions │ │
│  │   (Qwen3)    │  │  (AAP, etc.) │  │  Store   │ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
└────────────────────────────────────────────────────┘
```

## Configuration

All configuration is managed via environment variables. See each component's documentation for details:

- [Backend Configuration](./backend/README.md#configuration)
- [Frontend Configuration](./frontend/README.md#configuration) _(coming soon)_

## Development

### Prerequisites

- Python 3.12+
- uv package manager ([Installation guide](https://github.com/astral-sh/uv))
- Llama Stack server running at http://localhost:8321 (default)

### Setup

1. Clone the repository
2. Set up the backend (see [backend/README.md](./backend/README.md))
3. Set up the frontend (see [frontend/README.md](./frontend/README.md))

## Documentation

### Backend Documentation

- [README](./backend/README.md) - Getting started and API reference
- [ARCHITECTURE](./backend/ARCHITECTURE.md) - Technical architecture and design
- [MCP_TOOLS_GUIDE](./backend/MCP_TOOLS_GUIDE.md) - MCP tools integration guide
- [AGENT_INSTRUCTIONS_GUIDE](./backend/AGENT_INSTRUCTIONS_GUIDE.md) - Customizing agent behavior
- [AGENT_TURN_FLOW_API](./backend/AGENT_TURN_FLOW_API.md) - Agent turn flow API usage guide

### Frontend Documentation

- [README](./frontend/README.md) - Coming soon

## Use Cases

1. **Automated Incident Management**
   - Receive system events
   - AI analyzes and creates incidents
   - Automated remediation via AAP

2. **Event Correlation**
   - Track related events
   - Analyze patterns
   - Suggest proactive measures

3. **Audit and Compliance**
   - Complete conversation history
   - Tool execution tracking
   - Timestamp audit trail

4. **Integration Testing**
   - Verify automation workflows
   - Test AI decision-making
   - Validate tool integrations

## Contributing

Contributions are welcome! Please ensure:
- Code follows existing style
- Documentation is updated
- Tests are included (when applicable)

## License

[Add your license here]

## Support

For issues and questions:
- Check component-specific documentation
- Review architecture documentation
- Check conversation logs for debugging

