"""
AIOps Demo - Streamlit Frontend
Event visualization and conversation analysis interface
"""
import streamlit as st
import requests
import json
import pandas as pd
import plotly.graph_objects as go
from typing import Dict, List, Any, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://localhost:8000")

# Page configuration
st.set_page_config(
    page_title="AIOps Demo - Event Analysis",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .event-table {
        font-size: 14px;
    }
    .user-message {
        background-color: #e3f2fd;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 4px solid #2196F3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 4px solid #9C27B0;
    }
    .thought-step {
        background-color: #fff3e0;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
        border-left: 3px solid #FF9800;
    }
    .tool-execution {
        background-color: #e8f5e9;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
        border-left: 3px solid #4CAF50;
    }
    .stDataFrame {
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)


def fetch_events() -> Optional[List[Dict[str, Any]]]:
    """Fetch events from the backend API."""
    try:
        response = requests.get(f"{BACKEND_API_URL}/events")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Failed to fetch events: {e}")
        return None


def fetch_agent_turn_flow(event_id: int) -> Optional[Dict[str, Any]]:
    """Fetch agent turn flow for a given event_id."""
    try:
        response = requests.get(f"{BACKEND_API_URL}/agent-turn-flow/{event_id}")
        response.raise_for_status()
        data = response.json()
        # Parse the JSON string in the content field
        content = json.loads(data["content"])
        return content
    except requests.RequestException as e:
        st.error(f"Failed to fetch agent turn flow: {e}")
        return None
    except json.JSONDecodeError as e:
        st.error(f"Failed to parse turn flow data: {e}")
        return None


def display_events_table(events: List[Dict[str, Any]]) -> Optional[int]:
    """Display events in a Streamlit table and return selected event ID."""
    if not events:
        st.warning("No events found.")
        return None
    
    # Convert to DataFrame with only required columns
    df = pd.DataFrame(events)
    display_columns = ['id', 'event_id', 'error', 'message', 'hostname', 'status']
    
    # Filter to only show available columns
    available_columns = [col for col in display_columns if col in df.columns]
    df_display = df[available_columns].copy()
    
    # Add a selection column
    df_display.insert(0, 'Select', False)
    
    # Display the dataframe with selection
    st.subheader("📊 Events")
    
    # Use data editor for selection
    edited_df = st.data_editor(
        df_display,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Select": st.column_config.CheckboxColumn(
                "Select",
                help="Select event to view AI agent execution flow",
                default=False,
            ),
            "id": st.column_config.NumberColumn("ID", width="small"),
            "event_id": st.column_config.TextColumn("Event ID"),
            "error": st.column_config.TextColumn("Error"),
            "message": st.column_config.TextColumn("Message"),
            "hostname": st.column_config.TextColumn("Hostname"),
            "status": st.column_config.TextColumn("Status"),
        },
        disabled=["id", "event_id", "error", "message", "hostname", "status"],
    )
    
    # Find selected row
    selected_rows = edited_df[edited_df['Select'] == True]
    if not selected_rows.empty:
        # Get the first selected row's database ID
        selected_index = selected_rows.index[0]
        return df.iloc[selected_index]['id']
    
    return None


def display_agent_turn_flow(turn_flow: Dict[str, Any], event: Dict[str, Any]):
    """Display agent turn flow in structured format."""
    st.subheader("💬 AI Agent Execution Flow")

    
    st.divider()
       
    # Display input messages
    input_messages = turn_flow.get("input_messages", [])
    if input_messages:
        for msg in input_messages:
            if msg.get("role") == "user":
                st.markdown(f"""
                <div class="user-message">
                    <strong>👤 User Input:</strong><br/>
                    {msg.get("content", "No content")}
                </div>
                """, unsafe_allow_html=True)
    
    # Display output message
    output_message = turn_flow.get("output_message", {})
    if output_message:
        content = output_message.get("content", "No content")
        st.markdown(f"""
        <div class="assistant-message">
            <strong>🤖 Assistant Output:</strong><br/>
            {content}
        </div>
        """, unsafe_allow_html=True)
    
    # Display thought steps
    steps = turn_flow.get("steps", [])
    if steps:
        st.markdown("#### 🧠 Thought Process")
        
        thought_steps = []
        tool_executions = []
        
        for step_idx, step in enumerate(steps):
            step_type = step.get("step_type", "unknown")
            
            if step_type == "inference":
                thought_steps.append(step)
                st.markdown(f"""
                <div class="thought-step">
                    <strong>💭 Thought Step {step_idx + 1}:</strong><br/>
                    {step.get("model_response", step.get("content", "No content"))}
                </div>
                """, unsafe_allow_html=True)
            
            elif step_type == "tool_execution":
                tool_executions.append(step)
                tool_name = step.get("tool_name", "Unknown tool")
                tool_input = step.get("tool_input", {})
                tool_output = step.get("tool_output", {})
                
                st.markdown(f"""
                <div class="tool-execution">
                    <strong>🔧 Tool Execution {step_idx + 1}: {tool_name}</strong><br/>
                    <details>
                        <summary>View Details</summary>
                        <strong>Input:</strong><br/>
                        <pre>{json.dumps(tool_input, indent=2)}</pre>
                        <strong>Output:</strong><br/>
                        <pre>{json.dumps(tool_output, indent=2)}</pre>
                    </details>
                </div>
                """, unsafe_allow_html=True)
        
        st.divider()
    
    # Create and display flow diagram
    display_flow_diagram(turn_flow)


def display_flow_diagram(turn_flow: List[Dict[str, Any]]):
    """Display conversation flow as a diagram using Plotly."""
    st.markdown("### 🔄 Thought Process Flow")
    
    # Collect all steps from all turn_flow
    nodes = []
    edges = []
    node_id = 0
    
    # Start node
    nodes.append({
        "id": node_id,
        "label": "Start",
        "type": "start",
        "x": 0,
        "y": 0
    })
    prev_node_id = node_id
    node_id += 1
    
    y_position = 1

    turn_idx = 0
    
    # User input node
    input_messages = turn_flow.get("input_messages", [])
    if input_messages:
        for msg in input_messages:
            if msg.get("role") == "user":
                nodes.append({
                    "id": node_id,
                    "label": f"User Input\n(Turn {turn_idx + 1})",
                    "type": "user",
                    "x": 0,
                    "y": y_position
                })
                edges.append((prev_node_id, node_id))
                prev_node_id = node_id
                node_id += 1
                y_position += 1
    
    # Process steps
    steps = turn_flow.get("steps", [])
    for step_idx, step in enumerate(steps):
        step_type = step.get("step_type", "unknown")
        
        if step_type == "inference":
            label = f"Think\n(Turn {turn_idx + 1}, Step {step_idx + 1})"
            node_type = "thought"
        elif step_type == "tool_execution":
            tool_name = step.get("tool_name", "Tool")
            label = f"{tool_name}\n(Turn {turn_idx + 1})"
            node_type = "tool"
        else:
            label = f"{step_type}\n(Turn {turn_idx + 1})"
            node_type = "other"
        
        nodes.append({
            "id": node_id,
            "label": label,
            "type": node_type,
            "x": 0,
            "y": y_position
        })
        edges.append((prev_node_id, node_id))
        prev_node_id = node_id
        node_id += 1
        y_position += 1
    
    # Output node
    output_message = turn_flow.get("output_message")
    if output_message:
        nodes.append({
            "id": node_id,
            "label": f"Assistant Response\n(Turn {turn_idx + 1})",
            "type": "assistant",
            "x": 0,
            "y": y_position
        })
        edges.append((prev_node_id, node_id))
        prev_node_id = node_id
        node_id += 1
        y_position += 1
    
    # End node
    nodes.append({
        "id": node_id,
        "label": "End",
        "type": "end",
        "x": 0,
        "y": y_position
    })
    edges.append((prev_node_id, node_id))
    
    # Create Plotly figure
    fig = create_flow_diagram_figure(nodes, edges)
    st.plotly_chart(fig, use_container_width=True)


def create_flow_diagram_figure(nodes: List[Dict], edges: List[tuple]) -> go.Figure:
    """Create a Plotly figure for the flow diagram."""
    # Define colors for different node types
    colors = {
        "start": "#4CAF50",
        "end": "#F44336",
        "user": "#2196F3",
        "assistant": "#9C27B0",
        "thought": "#FF9800",
        "tool": "#00BCD4",
        "other": "#9E9E9E"
    }
    
    # Create edge traces
    edge_x = []
    edge_y = []
    
    for edge in edges:
        from_node = next(n for n in nodes if n["id"] == edge[0])
        to_node = next(n for n in nodes if n["id"] == edge[1])
        
        edge_x.extend([from_node["x"], to_node["x"], None])
        edge_y.extend([from_node["y"], to_node["y"], None])
    
    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        line=dict(width=2, color="#888"),
        hoverinfo="none",
        mode="lines",
        showlegend=False
    )
    
    # Create node traces (one per type for legend)
    node_traces = {}
    
    for node in nodes:
        node_type = node["type"]
        if node_type not in node_traces:
            node_traces[node_type] = {
                "x": [],
                "y": [],
                "text": [],
                "marker": dict(
                    size=30,
                    color=colors.get(node_type, "#9E9E9E"),
                    line=dict(width=2, color="white")
                )
            }
        
        node_traces[node_type]["x"].append(node["x"])
        node_traces[node_type]["y"].append(node["y"])
        node_traces[node_type]["text"].append(node["label"])
    
    # Create scatter traces for each node type
    traces = [edge_trace]
    
    for node_type, trace_data in node_traces.items():
        traces.append(go.Scatter(
            x=trace_data["x"],
            y=trace_data["y"],
            mode="markers+text",
            text=trace_data["text"],
            textposition="middle center",
            textfont=dict(size=10, color="white"),
            name=node_type.capitalize(),
            marker=trace_data["marker"],
            hoverinfo="text"
        ))
    
    # Create figure
    fig = go.Figure(
        data=traces,
        layout=go.Layout(
            showlegend=True,
            hovermode="closest",
            margin=dict(b=20, l=5, r=5, t=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor="rgba(0,0,0,0)",
            height=max(600, len(nodes) * 80)
        )
    )
    
    return fig


def main():
    """Main application function."""
    # Sidebar
    with st.sidebar:
        st.title("🤖 AIOps Demo")
        st.markdown("---")
        
        st.markdown("### 📡 Backend API")
        st.text(BACKEND_API_URL)
        
        # Check backend health
        try:
            health_response = requests.get(f"{BACKEND_API_URL}/health", timeout=2)
            if health_response.status_code == 200:
                st.success("✅ Backend Online")
            else:
                st.error("❌ Backend Error")
        except:
            st.error("❌ Backend Offline")
        
        st.markdown("---")
        
        # Refresh button
        if st.button("🔄 Refresh Events", use_container_width=True):
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📖 Documentation")
        st.markdown("""
        - [Backend API](../backend/README.md)
        - [Project Structure](../PROJECT_STRUCTURE.md)
        - [Quick Start](../QUICKSTART.md)
        """)
    
    # Main content
    st.title("🤖 AIOps Event Analysis Dashboard")
    st.markdown("Monitor events and analyze AI assistant turn flows")
    
    # Fetch and display events
    events = fetch_events()
    
    if events:
        selected_event_id = display_events_table(events)
        
        # If an event is selected, fetch and display conversation
        if selected_event_id:
            # Find the selected event
            selected_event = next((e for e in events if e['id'] == selected_event_id), None)
            
            if selected_event:
                st.markdown("---")
                
                with st.spinner("Loading agent turn flow..."):
                    turn_flow = fetch_agent_turn_flow(selected_event['id'])
                
                if turn_flow:
                    display_agent_turn_flow(turn_flow, selected_event)
                else:
                    st.warning("Could not load agent turn flow data.")
            else:
                st.info("Selected event not found.")
    else:
        st.info("No events available. Submit events via the backend API.")
        
        # Show example curl command
        with st.expander("📝 How to submit an event"):
            st.code(f"""
curl -X POST {BACKEND_API_URL}/events \\
  -H "Content-Type: application/json" \\
  -d '{{
    "id": "evt_001",
    "error": "High CPU usage",
    "hostname": "server-01",
    "message": "CPU usage exceeded 90% threshold"
  }}'
            """, language="bash")


if __name__ == "__main__":
    main()

