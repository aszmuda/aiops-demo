# MCP Tools Integration Guide

## Overview

This application integrates with llama-stack's Model Context Protocol (MCP) tools, enabling the agent to interact with external systems and services during event analysis.

## Configuration

### Environment Variable

MCP tool groups are configured via the `TOOL_GROUPS` environment variable in your `.env` file:

```bash
# Single tool group
TOOL_GROUPS=mcp::aap

# Multiple tool groups (comma-separated)
TOOL_GROUPS=builtin::websearch,mcp::aap,mcp::servicenow

# No tools (empty)
TOOL_GROUPS=
```

### Tool Group Format

Tool groups follow the format: `<type>::<name>`

- **Type**: `builtin` or `mcp`
- **Name**: Specific tool group identifier

## Available Tool Types

### Built-in Tools

Provided by llama-stack:

- `builtin::websearch` - Web search capabilities
- `builtin::code_interpreter` - Code execution
- `builtin::memory` - Memory/context management

### MCP Tools

Custom integrations via Model Context Protocol:

- `mcp::aap` - Ansible Automation Platform integration
- `mcp::servicenow` - ServiceNow integration  
- `mcp::custom` - Your custom MCP tool servers

## Agent Behavior with Tools

When tools are configured, the ReAct agent can:

1. **Analyze Events**: Use websearch to find similar issues
2. **Create Incidents**: Use AAP to create incident tickets
3. **Launch Automation**: Execute job templates in AAP
4. **Query Systems**: Check status in ServiceNow or other systems
5. **Make Decisions**: Use tool results to determine next actions

## Example Workflow

### Event Processing with AAP Tools

```
1. Event received: "High CPU usage on server-01"
   ↓
2. Agent analyzes the event
   ↓
3. Agent searches for relevant job templates (AAP tool)
   ↓
4. Agent creates incident in AAP
   ↓
5. Agent launches "restart-service" job template
   ↓
6. Agent monitors job execution
   ↓
7. Agent updates event status based on results
```

## Configuration Examples

### Minimal (No Tools)

```bash
TOOL_GROUPS=
```

Agent operates without external tools, relying only on LLM reasoning.

### Basic (Web Search Only)

```bash
TOOL_GROUPS=builtin::websearch
```

Agent can search the web for solutions.

### Full AAP Integration

```bash
TOOL_GROUPS=builtin::websearch,mcp::aap
```

Agent can search for solutions and interact with Ansible Automation Platform.

### Complete Integration

```bash
TOOL_GROUPS=builtin::websearch,mcp::aap,mcp::servicenow
```

Agent has full access to all configured external systems.

## Agent Instructions

The agent is instructed to:

```
1. Analyze the event and identify the issue
2. Determine whether AAP has a job template to solve the issue
3. If found, create an incident using AAP tool call
4. Launch the job template with incident ID and hostname
5. Check status and output to verify issue resolution
```

These instructions guide the agent's use of MCP tools during event processing.

## Verifying Tool Configuration

When the application starts, you'll see a log message:

```
Initializing agent with tool groups: ['builtin::websearch', 'mcp::aap']
```

Or if no tools are configured:

```
No tool groups configured
```

## Troubleshooting

### Tools Not Working

1. **Check llama-stack server**: Ensure tool groups are registered
2. **Verify environment variable**: Check `.env` file has correct syntax
3. **Review logs**: Application startup shows which tools are loaded
4. **Test connectivity**: Ensure llama-stack server is accessible

### Common Issues

**Issue**: Agent doesn't use tools
- **Solution**: Verify tool groups are spelled correctly
- **Solution**: Check llama-stack has tools registered

**Issue**: Tool execution fails
- **Solution**: Ensure external systems (AAP, ServiceNow) are accessible
- **Solution**: Verify credentials are configured in llama-stack

**Issue**: Invalid tool group error
- **Solution**: Check tool group exists in llama-stack configuration
- **Solution**: Remove invalid entries from `TOOL_GROUPS`

## Best Practices

1. **Start Simple**: Begin with no tools, then add incrementally
2. **Test Each Tool**: Verify each tool group works before adding more
3. **Monitor Usage**: Check conversation history to see tool calls
4. **Log Everything**: Enable verbose logging during development
5. **Secure Credentials**: Store tool credentials in llama-stack, not this app

## Advanced Configuration

### Custom MCP Tool Servers

To add custom MCP tools:

1. Configure tool server in llama-stack
2. Register tool group (e.g., `mcp::myservice`)
3. Add to `TOOL_GROUPS` environment variable
4. Update agent instructions if needed

### Tool-Specific Instructions

Modify agent instructions in `app/llama_integration.py` to guide tool usage:

```python
instructions = """
Your custom instructions here that reference specific tools...
"""
```

## API Response

When tools are configured, the agent initialization response includes:

```json
{
  "status": "agent_initialized",
  "agent_id": "unique_agent_id",
  "tool_groups": ["builtin::websearch", "mcp::aap"]
}
```

This confirms which tools are active for the agent.

