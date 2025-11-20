# AIOps Demo - Project Structure

## Overview

The AIOps Demo project is organized into two main components: **Backend** and **Frontend**.

## Directory Structure

```
aiops-demo/
├── backend/                          # Python FastAPI backend
│   ├── app/                          # Application source code
│   │   ├── __init__.py              # Package initialization
│   │   ├── config.py                # Configuration management
│   │   ├── database.py              # Database models and setup
│   │   ├── llama_integration.py     # Llama Stack integration
│   │   ├── main.py                  # FastAPI application
│   │   └── models.py                # Pydantic models
│   ├── .python-version              # Python version specification
│   ├── AGENT_INSTRUCTIONS_GUIDE.md  # Agent customization guide
│   ├── ARCHITECTURE.md              # Technical architecture documentation
│   ├── CONVERSATIONS_API.md         # Conversation API guide
│   ├── env.template                 # Environment variables template
│   ├── MCP_TOOLS_GUIDE.md          # MCP tools integration guide
│   ├── pyproject.toml              # Python dependencies
│   ├── README.md                   # Backend documentation
│   └── run.py                      # Application entry point
│
├── frontend/                        # Streamlit frontend application
│   ├── app.py                      # Main Streamlit application
│   ├── requirements.txt            # Python dependencies
│   ├── env.template                # Environment variables template
│   ├── run.sh                      # Run script
│   ├── package.json                # Package metadata
│   └── README.md                   # Frontend documentation
│
├── .gitignore                      # Git ignore rules
├── PROJECT_STRUCTURE.md            # This file
└── README.md                       # Main project documentation
```

## Component Details

### Backend (`/backend`)

**Purpose:** Provides REST API for event management and AI-powered analysis.

**Key Files:**
- `app/main.py` - FastAPI application with all endpoints
- `app/llama_integration.py` - Integration with llama-stack for AI analysis
- `app/database.py` - SQLAlchemy models and database setup
- `app/config.py` - Environment-based configuration
- `app/models.py` - Pydantic models for API validation
- `run.py` - Application entry point

**Documentation:**
- `README.md` - Getting started, API reference, configuration
- `ARCHITECTURE.md` - System architecture and design patterns
- `AGENT_INSTRUCTIONS_GUIDE.md` - How to customize AI agent behavior
- `MCP_TOOLS_GUIDE.md` - MCP tools integration and configuration
- `CONVERSATIONS_API.md` - Conversation retrieval API guide

**Configuration:**
- `env.template` - Template for environment variables
- `.python-version` - Python version (3.12)
- `pyproject.toml` - Python dependencies managed by uv

**Technology Stack:**
- FastAPI (REST API framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- llama-stack-client (AI integration)
- Pydantic (Data validation)
- uvicorn (ASGI server)

### Frontend (`/frontend`)

**Purpose:** User interface for event visualization and conversation analysis.

**Status:** ✅ Implemented

**Key Files:**
- `app.py` - Main Streamlit application
- `pyproject.toml` - Python dependencies (uv-managed)
- `.python-version` - Python version specification
- `env.template` - Environment configuration template
- `run.sh` - Shell script to start the application

**Features:**
- Interactive event table with row selection
- Conversation visualization with structured display
- Thought process and tool execution display
- Interactive flow diagram using Plotly
- Real-time backend API integration
- Health status monitoring

**Documentation:**
- `README.md` - Frontend documentation and setup guide

**Configuration:**
- `env.template` - Environment variables (Backend API URL)

**Technology Stack:**
- Streamlit (Web framework)
- Requests (HTTP client)
- Pandas (Data manipulation)
- Plotly (Interactive visualizations)
- Python-dotenv (Environment management)

## Shared Resources

### Root Level Files

**`.gitignore`**
- Comprehensive ignore rules for both Python and Node.js
- Excludes virtual environments, node_modules, build artifacts, etc.

**`README.md`**
- Main project documentation
- Overview of both components
- Quick start guide
- Architecture diagram

**`PROJECT_STRUCTURE.md`** (this file)
- Detailed project organization
- Component descriptions
- File and directory purposes

## Development Workflow

### Backend Development

```bash
cd backend
uv sync                    # Install dependencies
cp env.template .env       # Configure environment
uv run python run.py       # Start backend server
```

Backend runs at: `http://localhost:8000`

### Frontend Development

```bash
cd frontend
uv sync                          # Install dependencies
cp env.template .env             # Configure (optional)
uv run streamlit run app.py      # Start frontend server
```

Frontend runs at: `http://localhost:8501`

## Data Flow

```
┌──────────┐
│ Frontend │ (Coming Soon)
└────┬─────┘
     │ HTTP REST
     ▼
┌────────────────────────────────────┐
│ Backend (FastAPI)                  │
│  - Event Management API            │
│  - Conversation API                │
└────┬─────────────────┬─────────────┘
     │                 │
     │ Database        │ Llama Stack API
     ▼                 ▼
┌─────────┐    ┌──────────────────┐
│ SQLite  │    │ Llama Stack      │
│ Events  │    │ - AI Agent       │
│ Storage │    │ - MCP Tools      │
└─────────┘    │ - Conversations  │
               └──────────────────┘
```

## Adding New Features

### Backend Feature

1. Add endpoint in `backend/app/main.py`
2. Add business logic in appropriate module
3. Add database model if needed in `backend/app/database.py`
4. Add Pydantic models in `backend/app/models.py`
5. Update documentation

### Frontend Feature

1. Add functionality in `frontend/app.py`
2. Update API integration functions if needed
3. Add new visualization components
4. Update styling (CSS in markdown)
5. Update documentation

## Configuration Management

### Backend Configuration

Location: `backend/.env`

Key variables:
- `LLAMA_STACK_URL` - Llama Stack server URL
- `DATABASE_PATH` - SQLite database path
- `MODEL_NAME` - AI model name
- `TOOL_GROUPS` - MCP tool groups
- `AGENT_INSTRUCTIONS` - AI agent behavior
- `API_HOST`, `API_PORT` - Server configuration

### Frontend Configuration

Location: `frontend/.env`

Variables:
- `BACKEND_API_URL` - Backend API URL (default: http://localhost:8000)

## Testing

### Backend Tests (Future)

```bash
cd backend
pytest                    # Run tests
pytest --cov=app         # With coverage
```

### Frontend Tests (Future)

```bash
cd frontend
pytest                   # Run tests (when added)
pytest --cov=app        # With coverage
```

## Deployment

### Backend Deployment

Options:
- Docker container
- Cloud platforms (AWS, GCP, Azure)
- Traditional servers with systemd

### Frontend Deployment

Options:
- Static hosting (Netlify, Vercel)
- CDN distribution
- Traditional web servers

## Dependencies

### Backend Dependencies

Managed in `backend/pyproject.toml`:
- fastapi
- uvicorn
- llama-stack-client
- python-dotenv
- sqlalchemy
- pydantic
- pydantic-settings

### Frontend Dependencies

Managed in `frontend/pyproject.toml` via uv:
- streamlit
- requests
- pandas
- plotly
- python-dotenv

## Environment Separation

### Development
- Local backend on port 8000
- Local frontend on port 3000
- Development database
- Verbose logging

### Production
- Deployed backend
- Deployed frontend
- Production database
- Optimized logging
- Security hardening

## Version Control

### Git Workflow

```
main                     # Production-ready code
├── backend/            # Backend changes
└── frontend/           # Frontend changes
```

### Best Practices

- Keep backend and frontend changes in separate commits when possible
- Update documentation with code changes
- Test both components together before merging

## Support and Documentation

- Backend: See `backend/README.md`
- Frontend: See `frontend/README.md`
- Main: See root `README.md`
- Architecture: See `backend/ARCHITECTURE.md`
- API Guides: See individual guide files in `backend/`

