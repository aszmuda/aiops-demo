# Agent Instructions Configuration Guide

## Overview

The agent's behavior is controlled by instructions provided via the `AGENT_INSTRUCTIONS` environment variable. This allows you to customize how the agent analyzes events and interacts with tools without changing code.

## Configuration

### Environment Variable

Set the `AGENT_INSTRUCTIONS` variable in your `.env` file:

```bash
AGENT_INSTRUCTIONS=Your custom instructions here...
```

### Default Instructions

The default instructions focus on AAP integration:

```
You are a helpful assistant analyzing issues in system events and helping to solve them using AAP.
You are given a system event and you need to analyze it and help to solve the issue as follows:
1. Analyze the event and identify the issue.
2. Determine whether AAP has a job template that can be used to solve the issue.
3. If you find a job template create an incident using AAP tool call.
4. Launch the job template by providing the incident id and hostname from the event to the job template.
5. Check the status and output of the launched job to see if the issue is solved.
```

## Customization Examples

### Example 1: ServiceNow Integration

```bash
AGENT_INSTRUCTIONS=You are an IT operations assistant. When you receive a system event: 1. Analyze the severity and impact. 2. Search ServiceNow for similar incidents. 3. Create a new incident with appropriate priority. 4. If a known solution exists, execute the remediation playbook. 5. Update the incident with results.
```

### Example 2: Multi-System Workflow

```bash
AGENT_INSTRUCTIONS=You are an AIOps assistant managing event remediation. For each event: 1. Classify the issue type and severity. 2. Check if AAP has an automated fix. 3. Create incident in ServiceNow. 4. Execute AAP job template. 5. Monitor job execution. 6. Update ServiceNow incident with results. 7. If unsuccessful, escalate to human operator.
```

### Example 3: Read-Only Analysis

```bash
AGENT_INSTRUCTIONS=You are a system analyst assistant. Analyze system events and provide recommendations: 1. Identify the root cause. 2. Search for similar past incidents. 3. Suggest potential solutions. 4. Recommend relevant documentation. 5. Provide a summary with severity assessment. Do not execute any automated actions.
```

### Example 4: Security Focus

```bash
AGENT_INSTRUCTIONS=You are a security operations assistant. For security events: 1. Assess threat level and potential impact. 2. Check if this matches known attack patterns. 3. Determine if immediate action is required. 4. Create security incident ticket. 5. If critical, execute isolation playbook. 6. Document findings and recommend next steps.
```

### Example 5: Custom Tool Integration

```bash
AGENT_INSTRUCTIONS=You are an operations assistant with access to multiple tools. When handling events: 1. Use websearch to find relevant documentation. 2. Query our monitoring system for related metrics. 3. Check if this is a known issue in our knowledge base. 4. If automated fix available, execute via AAP. 5. Send notification to team channel. 6. Update tracking system.
```

## Best Practices

### 1. Be Specific

**Bad:**
```
Analyze events and fix them.
```

**Good:**
```
For each event: 1. Identify the issue type. 2. Check AAP for automation. 3. Execute fix if available. 4. Report results.
```

### 2. Provide Clear Steps

Structure instructions as numbered steps so the agent follows a logical workflow.

### 3. Mention Available Tools

Reference the tools the agent has access to (AAP, ServiceNow, websearch, etc.).

### 4. Define Success Criteria

Explain what constitutes a successful resolution.

### 5. Handle Errors

Include guidance on what to do if automated actions fail.

## Multi-Line Instructions

### Using .env File

For multi-line instructions in `.env`, write them on a single line:

```bash
AGENT_INSTRUCTIONS=You are an assistant. Step 1: Analyze. Step 2: Fix. Step 3: Report.
```

### Using Quotes

You can use quotes for clarity:

```bash
AGENT_INSTRUCTIONS="You are an assistant. Step 1: Analyze the event. Step 2: Execute fix. Step 3: Report results."
```

### Using External File

For complex instructions, load from a file:

1. Create `agent_instructions.txt`:
```
You are a helpful assistant...
[Your detailed instructions here]
```

2. Load in `.env`:
```bash
AGENT_INSTRUCTIONS=$(cat agent_instructions.txt)
```

## Instruction Components

### 1. Role Definition

Start by defining the agent's role:
```
You are a [type] assistant responsible for [purpose]...
```

### 2. Context

Explain what information the agent receives:
```
You are given system events containing hostname, error message, and severity...
```

### 3. Workflow Steps

Provide clear, numbered steps:
```
1. First do this
2. Then do that
3. Finally do this
```

### 4. Tool Usage

Guide tool usage:
```
Use the AAP tool to create incidents and launch job templates.
```

### 5. Decision Logic

Explain decision criteria:
```
If severity is critical, escalate immediately. Otherwise, attempt automated fix first.
```

### 6. Output Format

Specify how to report results:
```
Always provide a summary including: issue found, action taken, and final status.
```

## Testing Instructions

After changing instructions, test with a sample event:

```bash
curl -X POST http://localhost:8000/events \
  -H "Content-Type: application/json" \
  -d '{
    "id": "test_001",
    "error": "High CPU usage",
    "hostname": "test-server",
    "message": "CPU usage exceeded 90%"
  }'
```

Then retrieve the conversation to see how the agent interpreted the instructions:

```bash
curl http://localhost:8000/conversations/{session_id}
```

## Common Patterns

### Pattern 1: Analyze → Decide → Act

```
1. Analyze the event
2. Decide if automation is appropriate
3. Execute automated action
4. Report results
```

### Pattern 2: Search → Match → Execute

```
1. Search for similar past incidents
2. Match to known solutions
3. Execute the solution
4. Verify success
```

### Pattern 3: Assess → Create → Monitor

```
1. Assess severity and impact
2. Create incident ticket
3. Monitor for resolution
4. Update ticket status
```

## Troubleshooting

### Agent Not Following Instructions

**Issue**: Agent ignores some steps

**Solution**: Make steps more explicit and specific

### Agent Using Wrong Tools

**Issue**: Agent calls incorrect tools

**Solution**: Explicitly name tools in instructions

### Agent Too Verbose

**Issue**: Agent provides too much detail

**Solution**: Add: "Be concise. Provide only essential information."

### Agent Too Brief

**Issue**: Agent doesn't explain reasoning

**Solution**: Add: "Explain your reasoning for each decision."

## Dynamic Instructions

For advanced use cases, instructions can be dynamically updated:

### Option 1: Restart Application

1. Update `AGENT_INSTRUCTIONS` in `.env`
2. Restart the application
3. New agent sessions use updated instructions

### Option 2: Multiple Configurations

Create separate `.env` files for different scenarios:

```bash
# .env.production
AGENT_INSTRUCTIONS=Production instructions...

# .env.development
AGENT_INSTRUCTIONS=Development instructions...

# .env.testing
AGENT_INSTRUCTIONS=Testing instructions...
```

Load the appropriate file on startup.

## Examples by Industry

### IT Operations
Focus on incident management, automation, and monitoring.

### Security Operations
Emphasize threat assessment, containment, and escalation.

### DevOps
Include deployment, rollback, and health checks.

### Cloud Operations
Cover resource management, scaling, and cost optimization.

## Validation

Good instructions should:
- ✅ Be clear and unambiguous
- ✅ Reference available tools
- ✅ Define a logical workflow
- ✅ Handle success and failure cases
- ✅ Specify expected outputs

## Resources

- See `env.template` for the default instructions
- See `MCP_TOOLS_GUIDE.md` for available tools
- See `CONVERSATIONS_API.md` to inspect agent behavior

## Getting Help

If the agent isn't behaving as expected:
1. Review conversation history to see agent's reasoning
2. Verify tool groups are configured correctly
3. Ensure instructions reference correct tool names
4. Test with simpler instructions first
5. Check llama-stack logs for errors

