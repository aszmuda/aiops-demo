# AIOps Demo - Frontend

> **Note:** This is the frontend component of the AIOps Demo system.  
> See the [main project README](../README.md) for the complete system overview.

A Streamlit-based frontend for visualizing events and analyzing AI assistant conversations.

## Features

### ✅ Event Dashboard
- Display all events from backend API in a clean table
- Show key information: Event ID, Error, Message, Hostname, Status
- Interactive row selection
- Real-time data fetching

### ✅ Conversation Viewer
- Display AI agent conversations for selected events
- Show user inputs and assistant responses
- Visualize thought process steps
- Display tool executions with details

### ✅ Flow Diagram
- Interactive flow visualization using Plotly
- Visual representation of conversation steps
- Color-coded nodes (user, assistant, thought, tool execution)
- Easy-to-follow thought process

### ✅ Backend Integration
- Full REST API integration
- Health status monitoring
- Error handling and user feedback
- Configuration via environment variables

## Technology Stack

- **Streamlit** - Web application framework
- **Requests** - HTTP client for backend API
- **Pandas** - Data manipulation and display
- **Plotly** - Interactive visualizations
- **Python-dotenv** - Environment configuration

## Prerequisites

- Python 3.12+
- `uv` package manager ([Installation guide](https://github.com/astral-sh/uv))
- Backend server running at http://localhost:8000 (default)

## Installation

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies using uv:
```bash
uv sync
```

This will automatically install all required packages specified in `pyproject.toml`.

3. Configure environment (optional):
```bash
cp env.template .env
```

Edit `.env` if your backend is not at default URL:
```bash
BACKEND_API_URL=http://localhost:8000
```

## Usage

### Start the Frontend

```bash
uv run streamlit run app.py
```

The application will open in your browser at: **http://localhost:8501**

### Alternative: Use Run Script

```bash
./run.sh
```

## Using the Application

### 1. View Events

The main page displays all events in a table with:
- Event ID
- Error message
- Description
- Hostname
- Processing status

### 2. Select an Event

Click the checkbox in the "Select" column to view the conversation for that event.

### 3. View Conversation

After selecting an event, you'll see:

**Session Information:**
- Session ID
- Event ID
- Current Status

**Conversation Turns:**
Each turn shows:
- **User Input** - The event information sent to the agent
- **Assistant Output** - The agent's response
- **Thought Steps** - The agent's reasoning process
- **Tool Executions** - Actions taken by the agent (with expandable details)

### 4. Analyze Flow Diagram

The flow diagram at the bottom shows:
- Conversation flow from start to end
- Different node types (user, assistant, thought, tool)
- Sequential processing steps
- Visual representation of the agent's decision-making

## Configuration

### Environment Variables

Create a `.env` file or set environment variables:

```bash
# Backend API URL
BACKEND_API_URL=http://localhost:8000
```

### Backend Connection

The sidebar shows:
- Backend API URL
- Connection status (✅ Online / ❌ Offline)
- Refresh button

## Features in Detail

### Event Table
- Sortable columns
- Interactive selection
- Clean, responsive design
- Shows only essential information

### Conversation Display
- Color-coded message types:
  - 🔵 Blue: User messages
  - 🟣 Purple: Assistant messages
  - 🟠 Orange: Thought steps
  - 🟢 Green: Tool executions

### Flow Diagram
- Interactive Plotly chart
- Zoom and pan capabilities
- Hover for details
- Legend for node types
- Automatic layout based on conversation length

## API Integration

The frontend uses these backend endpoints:

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/events` | GET | Fetch all events |
| `/conversations/{session_id}` | GET | Fetch conversation for event |
| `/health` | GET | Check backend status |

## Troubleshooting

### Backend Connection Failed

**Issue:** Frontend shows "❌ Backend Offline"

**Solution:**
1. Ensure backend is running: `cd ../backend && uv run python run.py`
2. Check backend URL in `.env`
3. Verify backend is accessible: `curl http://localhost:8000/health`

### No Events Displayed

**Issue:** Table is empty

**Solution:**
1. Submit events via backend API (see sidebar for example)
2. Click "🔄 Refresh Events" button
3. Check backend logs for errors

### Conversation Not Loading

**Issue:** Selected event shows no conversation

**Solution:**
1. Ensure event has been processed (status should be "processed")
2. Wait for async processing to complete
3. Check that event has a valid `sessionid`

### Port Already in Use

**Issue:** Streamlit port 8501 is busy

**Solution:**
```bash
uv run streamlit run app.py -- --server.port 8502
```

### Module Not Found

**Issue:** Import errors when running

**Solution:**
```bash
cd frontend
uv sync
```

## Development

### Project Structure

```
frontend/
├── app.py              # Main Streamlit application
├── pyproject.toml      # Python dependencies (uv-managed)
├── .python-version     # Python version specification
├── env.template        # Environment variables template
├── run.sh              # Run script
└── README.md          # This file
```

### Adding Features

The `app.py` file contains:
- `fetch_events()` - API call to get events
- `fetch_conversation()` - API call to get conversation
- `display_events_table()` - Render events table
- `display_conversation()` - Render conversation details
- `display_flow_diagram()` - Render flow visualization
- `create_flow_diagram_figure()` - Create Plotly chart

### Customization

**Change colors:**
Edit the CSS in the `st.markdown()` section at the top of `app.py`.

**Modify table columns:**
Edit `display_columns` in `display_events_table()`.

**Adjust diagram appearance:**
Modify `colors` dictionary in `create_flow_diagram_figure()`.

## Related Documentation

- [Main Project README](../README.md)
- [Backend Documentation](../backend/README.md)
- [Quick Start Guide](../QUICKSTART.md)
- [Project Structure](../PROJECT_STRUCTURE.md)

## Package Management

This frontend uses **uv** for fast, reliable package management:

- Dependencies defined in `pyproject.toml`
- Lock file automatically managed by uv
- Python version specified in `.python-version`
- Compatible with standard Python tools

### Adding Dependencies

```bash
# Add a new package
uv add package-name

# Add a development dependency
uv add --dev package-name
```

## Support

For issues and questions:
- Check backend is running and accessible
- Review backend logs for API errors
- Ensure all dependencies are installed: `uv sync`
- Verify environment configuration

