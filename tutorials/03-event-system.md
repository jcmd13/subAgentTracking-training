# Module 3: Event System Deep Dive (45 minutes)

Welcome to Module 3! Now you'll learn advanced event system techniques and best practices.

**What you'll learn**:
- ✅ Creating custom event types
- ✅ Event payload design patterns
- ✅ Publishing patterns (fire-and-forget, wait-for-completion)
- ✅ Writing robust event handlers
- ✅ Error handling in events
- ✅ Best practices

**Prerequisites**: Complete [Module 2: Basic Concepts](./02-basic-concepts.md)

---

## Creating Custom Event Types

### Standard Event Types

The system provides these built-in types:
- `WORKFLOW_STARTED` / `WORKFLOW_COMPLETED`
- `AGENT_INVOKED` / `AGENT_COMPLETED` / `AGENT_FAILED`
- `TOOL_USED`
- `ERROR_OCCURRED`

### Custom Event Types

Create your own for domain-specific events:

```python
# Define custom event types
FEATURE_REQUEST_RECEIVED = "FEATURE_REQUEST_RECEIVED"
CODE_REVIEW_STARTED = "CODE_REVIEW_STARTED"
DEPLOYMENT_TRIGGERED = "DEPLOYMENT_TRIGGERED"
PERFORMANCE_THRESHOLD_EXCEEDED = "PERFORMANCE_THRESHOLD_EXCEEDED"

# Use them like any other event
event = Event(
    event_type=FEATURE_REQUEST_RECEIVED,
    timestamp=datetime.utcnow(),
    payload={
        "request_id": "FR-12345",
        "feature": "dark_mode",
        "priority": "high",
        "requested_by": "user@example.com"
    }
)
```

**Naming conventions**:
- Use UPPER_SNAKE_CASE
- Use past tense ("STARTED", "COMPLETED", not "START", "COMPLETE")
- Be specific ("CODE_REVIEW_STARTED" not "REVIEW")

---

## Event Payload Design Patterns

### Pattern 1: Identification

Always include unique identifiers:

```python
payload = {
    "agent": {"name": "test-engineer", "id": "agent-123"},  # Who
    "workflow_id": "wf-001",  # What workflow
    "session_id": "session-20251126"  # What session
}
```

### Pattern 2: Metrics

Include measurable data for analytics:

```python
payload = {
    "duration_ms": 2500,  # How long
    "tokens": 3000,  # How much processed
    "cost": 0.09,  # How much spent
    "lines_changed": 42  # How much affected
}
```

### Pattern 3: Context

Provide enough context for debugging:

```python
payload = {
    "invoked_by": "orchestrator",  # Who triggered
    "reason": "Implement authentication",  # Why
    "input_files": ["config.py", "auth.py"],  # What input
    "output_files": ["tests/test_auth.py"]  # What output
}
```

### Pattern 4: Error Information

For failure events, include debugging info:

```python
payload = {
    "error": "ValueError: Invalid configuration",
    "error_type": "ValueError",
    "stack_trace": traceback.format_exc(),
    "attempted_fix": "Reverted to default config",
    "fix_successful": True
}
```

---

## Publishing Patterns

### Fire-and-Forget

Most common - publish and continue immediately:

```python
# Publish event (don't wait for handlers)
await bus.publish(event)

# Continue with next task
result = do_next_thing()
```

### Wait for Handlers

Sometimes you need to ensure handlers complete:

```python
# Publish and wait
await bus.publish(event)

# Give handlers time to process
await asyncio.sleep(0.1)

# Now proceed
```

### Batch Publishing

Publish multiple events efficiently:

```python
events = [
    Event(...),
    Event(...),
    Event(...)
]

# Publish all
for event in events:
    await bus.publish(event)

# Or publish concurrently
await asyncio.gather(*[bus.publish(e) for e in events])
```

---

## Writing Robust Event Handlers

### Basic Handler

```python
async def handle_agent_completed(event: Event):
    """Handle agent completion events."""
    agent_name = event.payload['agent']['name']
    duration = event.payload['duration_ms']
    print(f"{agent_name} completed in {duration}ms")
```

### Handler with Error Handling

```python
async def handle_agent_completed(event: Event):
    """Handle agent completion with error handling."""
    try:
        agent = event.payload.get('agent', {})
        agent_name = agent.get('name', 'unknown')
        duration = event.payload.get('duration_ms', 0)

        # Log to database
        await save_to_db(agent_name, duration)

        # Update metrics
        metrics.record(agent_name, duration)

    except KeyError as e:
        logger.error(f"Missing expected payload field: {e}")
    except Exception as e:
        logger.error(f"Error handling event: {e}")
        # Don't let handler errors crash the system!
```

### Handler with Validation

```python
async def handle_agent_completed(event: Event):
    """Handle agent completion with payload validation."""

    # Validate required fields
    required_fields = ['agent', 'duration_ms', 'tokens', 'cost']
    for field in required_fields:
        if field not in event.payload:
            logger.warning(f"Event missing field: {field}")
            return  # Skip invalid events

    # Validate data types
    if not isinstance(event.payload['duration_ms'], (int, float)):
        logger.warning("duration_ms must be numeric")
        return

    # Process valid event
    # ... rest of handler logic
```

---

## Error Handling Best Practices

### 1. Never Let Handlers Crash

```python
async def safe_handler(event: Event):
    """Always wrap handler logic in try/except."""
    try:
        # Handler logic here
        process_event(event)
    except Exception as e:
        # Log error but don't crash
        logger.error(f"Handler error: {e}")
```

### 2. Publish Error Events

```python
async def risky_operation(event: Event):
    """Publish error events for failures."""
    try:
        result = perform_operation()
    except Exception as e:
        # Publish error event for observability
        await bus.publish(Event(
            event_type=ERROR_OCCURRED,
            timestamp=datetime.utcnow(),
            payload={
                "original_event": event.event_type,
                "error": str(e),
                "error_type": type(e).__name__
            }
        ))
        raise  # Re-raise if needed
```

### 3. Use Default Values

```python
# Safe payload access with defaults
agent_name = event.payload.get('agent', {}).get('name', 'unknown')
duration = event.payload.get('duration_ms', 0)
tokens = event.payload.get('tokens', 0)
```

---

## Event Bus Best Practices

### 1. Subscribe Early

```python
# Subscribe before publishing events
bus = get_event_bus()
bus.subscribe(AGENT_COMPLETED, my_handler)

# Now start publishing
await bus.publish(event)
```

### 2. Unsubscribe When Done

```python
# Subscribe
bus.subscribe(AGENT_COMPLETED, temp_handler)

# Use handler
# ...

# Unsubscribe when no longer needed
bus.unsubscribe(AGENT_COMPLETED, temp_handler)
```

### 3. Use Type-Specific Handlers

```python
# Don't create one handler for all events
bus.subscribe("*", generic_handler)  # ❌ Avoid

# Create specific handlers
bus.subscribe(AGENT_INVOKED, handle_invoked)  # ✅ Good
bus.subscribe(AGENT_COMPLETED, handle_completed)
bus.subscribe(AGENT_FAILED, handle_failed)
```

---

## Real-World Examples

### Example 1: Monitoring Agent Performance

```python
# Track slow agents
async def monitor_slow_agents(event: Event):
    """Alert if agent is too slow."""
    if event.event_type == AGENT_COMPLETED:
        duration = event.payload.get('duration_ms', 0)
        agent_name = event.payload.get('agent', {}).get('name')

        # Alert if > 10 seconds
        if duration > 10000:
            await bus.publish(Event(
                event_type="PERFORMANCE_ALERT",
                timestamp=datetime.utcnow(),
                payload={
                    "agent": agent_name,
                    "duration_ms": duration,
                    "threshold_ms": 10000,
                    "severity": "warning"
                }
            ))

# Subscribe
bus.subscribe(AGENT_COMPLETED, monitor_slow_agents)
```

### Example 2: Cost Tracking

```python
# Track cumulative cost
class CostTracker:
    def __init__(self):
        self.total_cost = 0.0

    async def track_cost(self, event: Event):
        """Track total spending."""
        if event.event_type == AGENT_COMPLETED:
            cost = event.payload.get('cost', 0.0)
            self.total_cost += cost

            # Alert if over budget
            if self.total_cost > 100.0:
                await bus.publish(Event(
                    event_type="BUDGET_EXCEEDED",
                    timestamp=datetime.utcnow(),
                    payload={
                        "total_cost": self.total_cost,
                        "budget": 100.0
                    }
                ))

# Use
tracker = CostTracker()
bus.subscribe(AGENT_COMPLETED, tracker.track_cost)
```

### Example 3: Workflow State Machine

```python
# Track workflow state
class WorkflowTracker:
    def __init__(self):
        self.workflows = {}

    async def handle_workflow_event(self, event: Event):
        """Track workflow lifecycle."""
        if event.event_type == WORKFLOW_STARTED:
            workflow_id = event.payload['workflow_id']
            self.workflows[workflow_id] = {
                'status': 'running',
                'started_at': event.timestamp,
                'agents': []
            }

        elif event.event_type == AGENT_INVOKED:
            workflow_id = event.trace_id
            if workflow_id in self.workflows:
                self.workflows[workflow_id]['agents'].append(
                    event.payload['agent']['name']
                )

        elif event.event_type == WORKFLOW_COMPLETED:
            workflow_id = event.payload['workflow_id']
            if workflow_id in self.workflows:
                self.workflows[workflow_id]['status'] = 'completed'
                self.workflows[workflow_id]['completed_at'] = event.timestamp

# Use
tracker = WorkflowTracker()
bus.subscribe(WORKFLOW_STARTED, tracker.handle_workflow_event)
bus.subscribe(AGENT_INVOKED, tracker.handle_workflow_event)
bus.subscribe(WORKFLOW_COMPLETED, tracker.handle_workflow_event)
```

---

## Common Pitfalls and Solutions

### Pitfall 1: Forgetting await

```python
# ❌ Wrong - missing await
bus.publish(event)  # Event not actually published!

# ✅ Correct
await bus.publish(event)
```

### Pitfall 2: Blocking Operations in Handlers

```python
# ❌ Wrong - blocking operation
async def bad_handler(event: Event):
    time.sleep(5)  # Blocks event loop!

# ✅ Correct - use async sleep
async def good_handler(event: Event):
    await asyncio.sleep(5)  # Non-blocking
```

### Pitfall 3: Circular Event Publishing

```python
# ❌ Wrong - infinite loop!
async def handler_a(event: Event):
    await bus.publish(Event(event_type="EVENT_B", ...))

async def handler_b(event: Event):
    await bus.publish(Event(event_type="EVENT_A", ...))

bus.subscribe("EVENT_A", handler_a)
bus.subscribe("EVENT_B", handler_b)
# Publishing EVENT_A triggers handler_a → EVENT_B → handler_b → EVENT_A → ...

# ✅ Solution - add termination condition
async def handler_a(event: Event):
    depth = event.payload.get('depth', 0)
    if depth < 5:  # Limit recursion
        await bus.publish(Event(
            event_type="EVENT_B",
            payload={'depth': depth + 1}
        ))
```

---

## Exercise 3

Practice with the interactive exercise:

```bash
python exercises/exercise_03_event_system.py
```

**What you'll do**:
1. Create custom event types
2. Design event payloads
3. Write error-handling handlers
4. Implement a complete workflow tracker
5. Debug common issues

---

## 🎯 Module 3 Success Criteria

- [ ] Can create custom event types with proper naming
- [ ] Understand payload design patterns (ID, metrics, context, errors)
- [ ] Know when to use fire-and-forget vs wait-for-handlers
- [ ] Can write robust handlers with error handling
- [ ] Understand common pitfalls and solutions

---

## 📝 Key Takeaways

**Event Types**:
- Use standard types when possible
- Create custom types for domain-specific events
- Follow naming conventions (UPPER_SNAKE_CASE, past tense)

**Payloads**:
- Include identifiers (who, what, where)
- Include metrics (duration, tokens, cost)
- Provide context (why, how)
- Add error info for failures

**Handlers**:
- Always use try/except
- Validate payload before processing
- Use defaults for optional fields
- Never block the event loop

**Best Practices**:
- Subscribe early, unsubscribe when done
- Use type-specific handlers
- Publish error events for observability
- Avoid circular event chains

---

## 🚀 Next Steps

Excellent! You now understand the event system deeply.

**Next module**: [Module 4: Real-Time Monitoring Setup](./04-monitoring-setup.md)

**What you'll learn**:
- Starting the WebSocket server
- Connecting to real-time monitor
- Using the browser dashboard
- Filtering events in real-time
- Metrics aggregation

**Estimated time**: 90 minutes

---

**Ready to continue?** Head to [Module 4: Real-Time Monitoring Setup](./04-monitoring-setup.md)!
