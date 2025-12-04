# Best Practices - SubAgent Tracking System

Production-ready guidelines for using the observability platform effectively.

---

## Event Publishing

### Use Meaningful Event Types

**✅ Good**:
```python
# Specific, descriptive event types
AGENT_INVOKED
AGENT_COMPLETED
FEATURE_DEPLOYMENT_STARTED
CODE_REVIEW_COMPLETED
```

**❌ Avoid**:
```python
# Too generic
EVENT
THING_HAPPENED
ACTION
```

---

### Include Complete Context

**✅ Good**:
```python
await bus.publish(Event(
    event_type=AGENT_INVOKED,
    timestamp=datetime.utcnow(),
    payload={
        "agent": {"name": "test-engineer", "id": "agent-123"},
        "invoked_by": "orchestrator",
        "reason": "Run integration tests",
        "input_files": ["tests/test_auth.py"],
        "environment": "staging"
    },
    trace_id=workflow_id,  # Link to workflow
    session_id=session_id  # Group by session
))
```

**❌ Avoid**:
```python
await bus.publish(Event(
    event_type=AGENT_INVOKED,
    timestamp=datetime.utcnow(),
    payload={"agent": "test-engineer"}  # Missing context!
))
```

---

### Always Use Trace IDs

**✅ Good**:
```python
# Generate workflow ID once
workflow_id = f"wf-{uuid.uuid4()}"

# Use same trace_id for all related events
await bus.publish(Event(..., trace_id=workflow_id))
await bus.publish(Event(..., trace_id=workflow_id))
await bus.publish(Event(..., trace_id=workflow_id))

# Now you can query all events for this workflow!
```

**❌ Avoid**:
```python
# No trace_id - can't link events together
await bus.publish(Event(...))  # Lost in the void
```

---

### Measure Actual Performance

**✅ Good**:
```python
start_time = datetime.utcnow()

# Do work
result = await perform_task()

end_time = datetime.utcnow()
duration_ms = (end_time - start_time).total_seconds() * 1000

await bus.publish(Event(
    event_type=AGENT_COMPLETED,
    timestamp=end_time,
    payload={
        "agent": {...},
        "duration_ms": duration_ms,  # Actual measured time
        "tokens": actual_token_count,
        "cost": calculate_cost(actual_token_count)
    }
))
```

**❌ Avoid**:
```python
# Estimated/guessed values
await bus.publish(Event(
    event_type=AGENT_COMPLETED,
    payload={
        "duration_ms": 5000,  # Guess?
        "tokens": 1000,       # Estimate?
        "cost": 0.03          # ???
    }
))
```

---

### Publish Failure Events

**✅ Good**:
```python
try:
    result = await risky_operation()
    await bus.publish(Event(event_type=AGENT_COMPLETED, ...))
except Exception as e:
    # Publish failure event for observability
    await bus.publish(Event(
        event_type=AGENT_FAILED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {...},
            "error": str(e),
            "error_type": type(e).__name__,
            "stack_trace": traceback.format_exc()
        }
    ))
    raise  # Re-raise after publishing
```

**❌ Avoid**:
```python
try:
    result = await risky_operation()
except Exception as e:
    # Failure is invisible to observability system!
    pass
```

---

## Event Handlers

### Always Handle Errors

**✅ Good**:
```python
async def robust_handler(event: Event):
    """Handle events with error protection."""
    try:
        # Validate payload
        if 'agent' not in event.payload:
            logger.warning("Event missing 'agent' field")
            return

        # Process event
        await process_event(event)

    except Exception as e:
        # Log but don't crash
        logger.error(f"Handler error: {e}", exc_info=True)
        # System continues running!
```

**❌ Avoid**:
```python
async def fragile_handler(event: Event):
    """Unprotected handler."""
    # No try/except - exceptions propagate!
    agent = event.payload['agent']  # KeyError crashes handler
    await process_event(event)
```

---

### Use Specific Subscriptions

**✅ Good**:
```python
# Subscribe to specific event types
bus.subscribe(AGENT_INVOKED, handle_invocation)
bus.subscribe(AGENT_COMPLETED, handle_completion)
bus.subscribe(AGENT_FAILED, handle_failure)

# Each handler is focused and efficient
```

**❌ Avoid**:
```python
# Catch-all handler
bus.subscribe("*", handle_everything)

# Now handle_everything gets ALL events (slow, unfocused)
```

---

### Validate Payload

**✅ Good**:
```python
async def validated_handler(event: Event):
    """Validate before processing."""
    # Check required fields
    required = ['agent', 'duration_ms', 'tokens']
    for field in required:
        if field not in event.payload:
            logger.warning(f"Missing field: {field}")
            return

    # Validate types
    if not isinstance(event.payload['duration_ms'], (int, float)):
        logger.warning("duration_ms must be numeric")
        return

    # Safe to process
    await process_valid_event(event)
```

**❌ Avoid**:
```python
async def unsafe_handler(event: Event):
    """No validation - assumes payload is perfect."""
    duration = event.payload['duration_ms']  # Might not exist!
    # Process...
```

---

## Performance Optimization

### Use Async Operations

**✅ Good**:
```python
# Non-blocking async operations
import aiofiles

async def save_report(report):
    async with aiofiles.open('report.md', 'w') as f:
        await f.write(report)  # Doesn't block event loop

# Concurrent operations
results = await asyncio.gather(
    operation1(),
    operation2(),
    operation3()
)
```

**❌ Avoid**:
```python
# Blocking synchronous operations
def save_report_blocking(report):
    with open('report.md', 'w') as f:
        f.write(report)  # Blocks entire event loop!

# Sequential operations
result1 = await operation1()
result2 = await operation2()  # Waits for operation1
result3 = await operation3()  # Waits for operation2
```

---

### Batch Operations

**✅ Good**:
```python
# Batch event publishing
events = [Event(...) for _ in range(100)]
await asyncio.gather(*[bus.publish(e) for e in events])

# Query once, use many times
stats = aggregator.get_all_stats()  # One query
for window_size, snapshot in stats.items():
    process_window(snapshot)
```

**❌ Avoid**:
```python
# Publish events one by one
for event in events:
    await bus.publish(event)
    await asyncio.sleep(0.1)  # Unnecessary delay!

# Repeated queries
for window_size in [60, 300, 900]:
    stats = aggregator.get_stats(window_size)  # 3 separate queries
    process_window(stats)
```

---

### Sample in High-Traffic Scenarios

**✅ Good**:
```python
import random

# Sample 10% of TOOL_USED events (reduce volume)
if event_type == TOOL_USED:
    if random.random() < 0.1:  # 10% sampling
        await bus.publish(event)
else:
    # Always publish critical events
    await bus.publish(event)
```

**❌ Avoid**:
```python
# Publishing every single event in high-traffic system
for i in range(100000):
    await bus.publish(Event(event_type=TOOL_USED, ...))
# Overwhelms system!
```

---

## Production Deployment

### Use Environment Variables

**✅ Good**:
```python
import os

# Configuration from environment
WEBSOCKET_PORT = int(os.getenv('WEBSOCKET_PORT', 8765))
DASHBOARD_PORT = int(os.getenv('DASHBOARD_PORT', 8080))
ENABLE_DASHBOARD = os.getenv('ENABLE_DASHBOARD', 'true').lower() == 'true'
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

# Use in initialization
components = initialize_observability(
    websocket_port=WEBSOCKET_PORT,
    dashboard_port=DASHBOARD_PORT,
    start_dashboard=ENABLE_DASHBOARD
)
```

**❌ Avoid**:
```python
# Hardcoded configuration
components = initialize_observability(
    websocket_port=8765,  # Can't change without code edit
    dashboard_port=8080,
    start_dashboard=True
)
```

---

### Implement Graceful Shutdown

**✅ Good**:
```python
import signal
import asyncio

async def shutdown(monitor, dashboard):
    """Graceful shutdown handler."""
    logger.info("Received shutdown signal")

    # Stop accepting new connections
    await monitor.stop()

    # Allow in-flight events to complete
    await asyncio.sleep(1)

    # Shutdown observability
    shutdown_observability()

    logger.info("Shutdown complete")

async def main():
    components = initialize_observability(...)
    monitor = components['monitor']
    await monitor.start()

    # Register signal handlers
    loop = asyncio.get_event_loop()
    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(
            sig,
            lambda: asyncio.create_task(shutdown(monitor, components.get('dashboard')))
        )

    await run_app()

if __name__ == "__main__":
    asyncio.run(main())
```

**❌ Avoid**:
```python
# Abrupt shutdown
async def main():
    components = initialize_observability(...)
    monitor = components['monitor']
    await monitor.start()

    await run_app()
    # No cleanup - connections abruptly closed!
```

---

### Configure Logging

**✅ Good**:
```python
import logging

# Structured logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('observability.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Log key events
logger.info("Observability platform initialized")
logger.info(f"WebSocket: ws://localhost:{WEBSOCKET_PORT}")
logger.info(f"Dashboard: http://localhost:{DASHBOARD_PORT}")
```

**❌ Avoid**:
```python
# No logging - silent failures
components = initialize_observability(...)
# If something fails, no way to know!
```

---

### Secure Production Deployments

**✅ Good**:
```python
# Bind to localhost only (not accessible externally)
components = initialize_observability(
    websocket_host="localhost",  # Not 0.0.0.0!
    websocket_port=8765
)

# Use firewall rules
# Only allow internal network access to ports
```

**❌ Avoid**:
```python
# Binding to all interfaces (security risk!)
components = initialize_observability(
    websocket_host="0.0.0.0",  # Accessible from internet!
    websocket_port=8765
)
```

---

## Monitoring and Alerting

### Set Up Alerts

**✅ Good**:
```python
async def cost_alert_handler(event: Event):
    """Alert when costs exceed threshold."""
    if event.event_type == AGENT_COMPLETED:
        aggregator = get_metrics_aggregator()
        cumulative = aggregator.get_cumulative_stats()

        if cumulative['total_cost'] > 100.0:
            # Send alert (email, Slack, PagerDuty, etc.)
            await send_alert(
                severity="high",
                message=f"Cost exceeded $100: ${cumulative['total_cost']:.2f}"
            )

bus.subscribe(AGENT_COMPLETED, cost_alert_handler)
```

---

### Monitor Key Metrics

**✅ Good**:
```python
# Periodically check system health
async def health_check():
    while True:
        await asyncio.sleep(60)  # Every minute

        stats = get_observability_stats()

        # Check throughput
        if stats['metrics']['windows']['60']['events_per_second'] < 1.0:
            logger.warning("Low event throughput!")

        # Check for failures
        fleet = get_fleet_monitor()
        fleet_stats = fleet.get_fleet_statistics()
        if fleet_stats.failed_agents > 0:
            logger.error(f"{fleet_stats.failed_agents} agents failed!")

# Run in background
asyncio.create_task(health_check())
```

---

## Testing

### Test Event Handlers

**✅ Good**:
```python
import pytest

@pytest.mark.asyncio
async def test_agent_completed_handler():
    """Test handler processes events correctly."""
    # Create test event
    event = Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "test-agent", "id": "a1"},
            "duration_ms": 2000,
            "tokens": 1000,
            "cost": 0.03
        }
    )

    # Test handler
    result = await my_handler(event)

    # Verify behavior
    assert result is not None
    assert "success" in result
```

---

### Integration Tests

**✅ Good**:
```python
@pytest.mark.asyncio
async def test_full_workflow():
    """Test complete workflow with observability."""
    # Initialize
    components = initialize_observability(auto_subscribe=True)
    fleet = get_fleet_monitor()

    # Simulate workflow
    bus = get_event_bus()
    workflow_id = "test-wf-001"

    await bus.publish(Event(
        event_type=WORKFLOW_STARTED,
        payload={"workflow_id": workflow_id},
        trace_id=workflow_id
    ))

    # ... publish more events ...

    await bus.publish(Event(
        event_type=WORKFLOW_COMPLETED,
        payload={"workflow_id": workflow_id},
        trace_id=workflow_id
    ))

    # Verify tracking
    workflow = fleet.get_workflow_state(workflow_id)
    assert workflow is not None
    assert workflow.status == "completed"

    # Cleanup
    shutdown_observability()
```

---

## Documentation

### Document Custom Event Types

**✅ Good**:
```python
# At top of file
"""
Custom Event Types:

FEATURE_DEPLOYED
    Published when a feature is deployed to production.
    Payload:
        - feature_name (str): Name of deployed feature
        - version (str): Version number
        - environment (str): Target environment
        - deployed_by (str): User who triggered deployment

CODE_REVIEW_COMPLETED
    Published when code review is approved.
    Payload:
        - pull_request_id (str): PR identifier
        - reviewer (str): Reviewer username
        - approved (bool): Whether approved
        - comments (int): Number of review comments
"""

FEATURE_DEPLOYED = "FEATURE_DEPLOYED"
CODE_REVIEW_COMPLETED = "CODE_REVIEW_COMPLETED"
```

---

### Add Type Hints

**✅ Good**:
```python
from typing import List, Dict, Optional

async def process_events(events: List[Event]) -> Dict[str, int]:
    """Process list of events and return statistics.

    Args:
        events: List of Event objects to process

    Returns:
        Dictionary with event type counts
    """
    counts: Dict[str, int] = {}

    for event in events:
        counts[event.event_type] = counts.get(event.event_type, 0) + 1

    return counts
```

---

## Summary Checklist

**Event Publishing**:
- [ ] Use specific event types
- [ ] Include complete context (agent, reason, input/output)
- [ ] Always use trace_id for workflow correlation
- [ ] Measure actual performance (duration, tokens, cost)
- [ ] Publish failure events

**Event Handlers**:
- [ ] Wrap in try/except
- [ ] Validate payload before processing
- [ ] Subscribe to specific event types
- [ ] Use async operations

**Performance**:
- [ ] Use async/await throughout
- [ ] Batch operations when possible
- [ ] Sample events in high-traffic scenarios
- [ ] Monitor memory usage

**Production**:
- [ ] Use environment variables for configuration
- [ ] Implement graceful shutdown
- [ ] Configure structured logging
- [ ] Secure deployments (localhost binding)
- [ ] Set up monitoring and alerts

**Code Quality**:
- [ ] Write tests for handlers
- [ ] Add type hints
- [ ] Document custom event types
- [ ] Follow naming conventions

---

Following these best practices will ensure your observability implementation is robust, performant, and production-ready!
