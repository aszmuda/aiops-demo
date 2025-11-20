# Agent Turn Flow API Guide

## Overview

The `/agent-turn-flow/{event_id}` endpoint retrieves the agent turn flow for a specific event from the database and returns it as a structured JSON string.

## Endpoint

```
GET /agent-turn-flow/{event_id}
```

## Response Format

```json
{
  "event_id": integer,
  "content": "JSON string"
}
```

The `content` field contains a JSON-encoded string with the complete turn response data from the database.

## Example Request

```bash
curl http://localhost:8000/agent-turn-flow/1
```

## Example Response

```json
{
  "event_id": 1,
  "content": "{
    \"session_id\": \"agent_session_abc123\",
    \"session_name\": \"event_evt_001\",
    \"turns\": [
      {
        \"turn_id\": \"turn_1\",
        \"input_messages\": [
          {
            \"role\": \"user\",
            \"content\": \"New system event received: CPU usage high on server-01\"
          }
        ],
        \"output_message\": {
          \"role\": \"assistant\",
          \"content\": \"I'll analyze this issue...\"
        },
        \"steps\": [
          {
            \"step_type\": \"inference\",
            \"model_response\": \"...\"
          },
          {
            \"step_type\": \"tool_execution\",
            \"tool_name\": \"aap_create_incident\",
            \"tool_input\": {...},
            \"tool_output\": {...}
          }
        ]
      }
    ],
    \"metadata\": {...}
  }"
}
```

## Parsing the Response

To use the turn flow data, parse the `content` field as JSON:

### Python Example

```python
import json
import requests

# Get agent turn flow by event_id
response = requests.get("http://localhost:8000/agent-turn-flow/1")
data = response.json()

# Parse the content string
turn_flow_data = json.loads(data["content"])

# Access turn flow details
session_id = turn_flow_data["session_id"]
turns = turn_flow_data["turns"]

for turn in turns:
    print(f"Turn {turn['turn_id']}:")
    for step in turn.get("steps", []):
        if step["step_type"] == "tool_execution":
            print(f"  Tool: {step['tool_name']}")
            print(f"  Input: {step['tool_input']}")
            print(f"  Output: {step['tool_output']}")
```

### JavaScript Example

```javascript
// Get agent turn flow by event_id
const response = await fetch('http://localhost:8000/agent-turn-flow/1');
const data = await response.json();

// Parse the content string
const turnFlowData = JSON.parse(data.content);

// Access turn flow details
const turns = turnFlowData.turns;

turns.forEach(turn => {
  console.log(`Turn ${turn.turn_id}:`);
  turn.steps?.forEach(step => {
    if (step.step_type === 'tool_execution') {
      console.log(`  Tool: ${step.tool_name}`);
      console.log(`  Input:`, step.tool_input);
      console.log(`  Output:`, step.tool_output);
    }
  });
});
```

## Content Structure

The `content` JSON string typically includes:

### Session Information
- `session_id` - Unique session identifier
- `session_name` - Human-readable session name
- `started_at` - Session start timestamp
- `metadata` - Additional session metadata

### Turns Array
Each turn represents one interaction cycle:

- `turn_id` - Unique turn identifier
- `input_messages` - Array of input messages (user prompts)
- `output_message` - Agent's response message
- `steps` - Detailed execution steps

### Steps Array
Each step represents an action taken by the agent:

#### Inference Step
```json
{
  "step_type": "inference",
  "model_response": "Agent's reasoning and response"
}
```

#### Tool Execution Step
```json
{
  "step_type": "tool_execution",
  "tool_name": "aap_create_incident",
  "tool_input": {
    "hostname": "server-01",
    "error": "High CPU"
  },
  "tool_output": {
    "incident_id": "INC001",
    "status": "created"
  }
}
```

## Error Responses

### Event Not Found
```json
{
  "event_id": 999,
  "content": "{
    \"error\": \"Event not found\",
    \"event_id\": 999,
    \"status\": \"not_found\"
  }"
}
```

### Turn Response Not Available
```json
{
  "event_id": 1,
  "content": "{
    \"error\": \"Turn response not yet available\",
    \"event_id\": 1,
    \"session_id\": \"agent_session_abc123\",
    \"status\": \"processing\",
    \"message\": \"Processing may still be in progress\"
  }"
}
```

### General Error
```json
{
  "event_id": 1,
  "content": "{
    \"error\": \"Database error\",
    \"event_id\": 1,
    \"status\": \"error\"
  }"
}
```

## Use Cases

### 1. Debugging Event Processing
View the complete agent reasoning and tool calls for an event.

### 2. Audit Trail
Track what actions the agent took for compliance and review.

### 3. Analytics
Analyze agent performance and tool usage patterns.

### 4. UI Display
Parse and display turn flow in a web interface.

### 5. Integration Testing
Verify agent behavior and tool execution in tests.

## Data Source

The turn flow data is retrieved from the `event_store` database table:
- When an event is processed, the agent's turn response is stored in the `turn_response` column
- This endpoint retrieves and returns that stored data
- No external API calls to llama-stack are made

## Related Endpoints

- `POST /events` - Create event and trigger agent processing
- `GET /events` - List all events with their IDs
- `GET /events/{event_id}` - Get event details including session_id and turn_response
- `GET /agent-turn-flow/{event_id}` - Get agent turn flow by event ID

## Tips

1. **Always parse the content**: The `content` field is a JSON string, not an object
2. **Handle errors**: Check for `error` field in parsed content
3. **Check status**: Ensure event status is "processed" before expecting turn_response
4. **Cache responses**: Turn flow data doesn't change once processing is complete
5. **Pretty print**: Use `json.loads()` with `indent` for readable output

## Performance

- **Fast**: Data retrieved from local database, not external API
- **Reliable**: No network dependencies or external service calls
- **Cached**: Turn response stored permanently in database
- **Efficient**: Single database query per request

