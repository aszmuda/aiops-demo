# Frontend Implementation Guide

## Overview

The AIOps Demo frontend is a **Streamlit** application that provides an interactive interface for viewing events and analyzing AI agent conversations.

## Key Features Implemented

### ✅ 1. Event Table Display

- **API Integration:** Fetches events from `GET /events` endpoint
- **Display Columns:** event_id, error, message, hostname, status
- **Interactive Selection:** Click checkbox to select a row
- **Data Formatting:** Clean, responsive table using Streamlit data editor
- **Auto-refresh:** Manual refresh button to reload events

### ✅ 2. Row Selection

- **Single Selection:** Only one event can be selected at a time
- **Visual Feedback:** Checkbox column for easy selection
- **State Management:** Selected event triggers conversation loading
- **Disabled Columns:** Data columns are read-only, only Select is editable

### ✅ 3. Conversation Retrieval

- **API Integration:** Calls `GET /conversations/{session_id}` when row selected
- **JSON Parsing:** Parses the JSON string in the `content` field
- **Error Handling:** Graceful handling of missing/invalid conversations
- **Loading States:** Spinner shown while fetching data

### ✅ 4. Conversation Display

The conversation is presented in a structured, easy-to-read format:

#### User Input Message
- Displayed in blue boxes
- Shows the event information sent to the agent
- Clearly labeled with 👤 icon

#### Assistant Output Message
- Displayed in purple boxes
- Shows the agent's response
- Clearly labeled with 🤖 icon

#### Thought Steps
- Each thought/inference step shown in orange boxes
- Labeled with 💭 icon
- Shows the agent's reasoning process
- Displayed sequentially

#### Tool Executions
- Shown in green boxes
- Labeled with 🔧 icon and tool name
- Expandable details showing:
  - Tool input parameters
  - Tool output results
- JSON formatted for readability

### ✅ 5. Session Metadata

Displays at the top of conversation view:
- **Session ID:** Unique identifier for the conversation
- **Event ID:** Associated event
- **Status:** Current processing status

### ✅ 6. Flow Diagram

Interactive visualization of the conversation flow:

**Node Types:**
- 🟢 **Start/End** - Green nodes for flow boundaries
- 🔵 **User** - Blue nodes for user inputs
- 🟣 **Assistant** - Purple nodes for assistant responses
- 🟠 **Thought** - Orange nodes for reasoning steps
- 🔵 **Tool** - Cyan nodes for tool executions

**Features:**
- **Interactive:** Zoom, pan, hover for details
- **Legend:** Shows node types
- **Auto-layout:** Vertical flow, adjusts to conversation length
- **Sequential:** Clear flow from start to end
- **Visual Clarity:** Color-coded for easy understanding

## Technical Implementation

### Architecture

```
Frontend (Streamlit)
    ↓
API Client (requests)
    ↓
Backend REST API
    ↓
[Events] [Conversations]
```

### Key Functions

#### `fetch_events()`
- Makes GET request to `/events`
- Returns list of event dictionaries
- Handles connection errors

#### `fetch_conversation(session_id)`
- Makes GET request to `/conversations/{session_id}`
- Parses JSON string from `content` field
- Returns conversation dictionary

#### `display_events_table(events)`
- Converts events to Pandas DataFrame
- Filters to required columns
- Uses `st.data_editor` for selection
- Returns selected event's database ID

#### `display_conversation(conversation, event)`
- Renders session metadata
- Iterates through turns
- Displays user inputs, assistant outputs
- Shows thought steps and tool executions
- Calls flow diagram function

#### `display_flow_diagram(turns)`
- Extracts nodes and edges from turns
- Creates flow structure
- Calls Plotly figure creation

#### `create_flow_diagram_figure(nodes, edges)`
- Creates Plotly graph objects
- Defines node colors by type
- Creates scatter traces for nodes
- Creates line traces for edges
- Returns interactive figure

### Styling

Custom CSS provides:
- **Color-coded messages:** Different backgrounds for different message types
- **Rounded corners:** Modern, clean appearance
- **Border accents:** Left borders for visual separation
- **Responsive design:** Works on different screen sizes
- **Readable fonts:** Appropriate sizes and spacing

### State Management

Streamlit's built-in state management handles:
- Selected row tracking
- API response caching
- Page reloading on data changes
- Component state preservation

## User Experience Flow

```
1. User opens app
   ↓
2. Events loaded from backend
   ↓
3. Events displayed in table
   ↓
4. User selects a row
   ↓
5. Conversation loaded for that event's session
   ↓
6. Conversation displayed with:
   - User inputs
   - Assistant responses
   - Thought steps
   - Tool executions
   ↓
7. Flow diagram shown at bottom
   ↓
8. User can zoom/pan diagram for details
```

## Configuration

### Environment Variables

```bash
BACKEND_API_URL=http://localhost:8000
```

### Defaults

- Backend URL: `http://localhost:8000`
- Frontend Port: `8501` (Streamlit default)
- Theme: Streamlit default theme

## Error Handling

### Backend Offline
- Shows red ❌ indicator in sidebar
- Displays error message
- Provides troubleshooting hints

### No Events
- Shows info message
- Provides example curl command
- Suggests checking backend

### Missing Conversation
- Shows warning message
- Explains possible reasons (processing not complete)
- Allows user to retry

### Invalid Data
- Catches JSON parsing errors
- Shows user-friendly error messages
- Logs technical details

## Performance Considerations

### API Calls
- Only fetches events on page load or manual refresh
- Conversation loaded only when row selected
- No polling or real-time updates (intentional for simplicity)

### Data Processing
- Pandas for efficient table manipulation
- JSON parsing only when needed
- Lazy loading of conversations

### Visualization
- Plotly creates efficient, interactive charts
- SVG rendering for crisp graphics
- Reasonable height limits based on content

## Future Enhancements (Optional)

### Potential Additions
- **Search/Filter:** Search events by keyword
- **Sort:** Click columns to sort
- **Pagination:** Handle large event lists
- **Export:** Download conversation as JSON/PDF
- **Real-time:** Auto-refresh with WebSocket
- **Multi-select:** Compare multiple conversations
- **Statistics:** Dashboard with metrics
- **Dark Mode:** Theme toggle

### Not Needed For MVP
- Authentication (uses backend's security)
- Database (stateless, fetches from API)
- Complex state management (Streamlit handles it)
- Build process (Python runs directly)

## Testing

### Manual Testing Checklist

- [ ] Events load and display correctly
- [ ] Row selection works
- [ ] Conversation loads for selected event
- [ ] All conversation elements display
- [ ] Flow diagram renders
- [ ] Backend offline shows error
- [ ] No events shows helpful message
- [ ] Refresh button works
- [ ] Sidebar shows correct status

### Test Scenarios

1. **Happy Path:** Select event → View conversation → See flow
2. **No Events:** Empty table with helpful message
3. **Backend Down:** Error indicators and messages
4. **Processing Event:** Event with status "processing" selected
5. **Multiple Turns:** Conversation with many turns displays well

## Deployment

### Local Development
```bash
cd frontend
uv sync
uv run streamlit run app.py
```

### Production Options

**Option 1: Streamlit Cloud**
- Free hosting for public apps
- Connect GitHub repository
- Automatic deployments

**Option 2: Docker**
```dockerfile
FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

**Option 3: Traditional Server**
- Install Python and dependencies
- Run with systemd service
- Use nginx reverse proxy

## Troubleshooting

### Common Issues

**Port in use:**
```bash
uv run streamlit run app.py -- --server.port 8502
```

**Module not found:**
```bash
uv sync
```

**Backend not connecting:**
1. Check backend is running: `cd ../backend && uv run python run.py`
2. Verify `BACKEND_API_URL` in `.env`
3. Test with `curl http://localhost:8000/health`

**Dependencies out of sync:**
```bash
cd frontend
uv sync
```

**Styling not applying:**
- Streamlit may cache CSS
- Hard refresh browser (Ctrl+Shift+R)
- Restart Streamlit app: `uv run streamlit run app.py`

## Summary

The Streamlit frontend successfully implements all required features:
- ✅ Event table with backend API integration
- ✅ Row selection functionality
- ✅ Conversation retrieval by session_id
- ✅ Structured conversation display
- ✅ User input and assistant output presentation
- ✅ Thought steps visualization
- ✅ Tool execution details
- ✅ Flow diagram of agent's decision process

The implementation is clean, maintainable, and provides an excellent user experience for analyzing AI agent conversations.

