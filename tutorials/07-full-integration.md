# Module 7: Full Integration (90 minutes)

Welcome to the final module! Learn to integrate the complete observability platform into real projects.

**What you'll learn**:
- ✅ Integrating into existing projects
- ✅ Best practices for production
- ✅ Performance optimization
- ✅ Security considerations
- ✅ Real-world examples

**Prerequisites**: Complete [Module 6: Fleet Monitoring](./06-fleet-monitoring.md)

---

## Integration Checklist

### Step 1: Add to Project

```bash
# Option 1: Copy files
cp -r subAgentTracking/src/core /path/to/your/project/src/
cp -r subAgentTracking/src/observability /path/to/your/project/src/

# Option 2: Git submodule (future)
git submodule add <url> subAgentTracking

# Option 3: Install as package (future)
pip install subagent-tracking
```

### Step 2: Initialize in Your Code

```python
# In your main application file
import asyncio
from src.observability import initialize_observability, shutdown_observability

async def main():
    # Initialize observability platform
    components = initialize_observability(
        websocket_port=8765,
        dashboard_port=8080,
        start_dashboard=True,
        auto_subscribe=True
    )

    # Start WebSocket server
    monitor = components['monitor']
    await monitor.start()

    # Your application code here
    try:
        await run_your_app()
    finally:
        # Cleanup
        await monitor.stop()
        shutdown_observability()

if __name__ == "__main__":
    asyncio.run(main())
```

### Step 3: Publish Events

```python
from src.core.event_bus import Event, get_event_bus
from src.core.event_types import AGENT_INVOKED, AGENT_COMPLETED
from datetime import datetime

async def your_agent_function():
    bus = get_event_bus()

    # Publish invocation event
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "my-agent", "id": "agent-123"},
            "invoked_by": "user",
            "reason": "Process request"
        }
    ))

    # Do your work
    result = await do_work()

    # Publish completion event
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "my-agent", "id": "agent-123"},
            "duration_ms": 2500,
            "tokens": 3000,
            "cost": 0.09
        }
    ))

    return result
```

---

## Best Practices

### 1. Event Publishing

**Do**:
```python
# ✅ Use trace_id to link related events
await bus.publish(Event(
    event_type=AGENT_INVOKED,
    timestamp=datetime.utcnow(),
    payload={...},
    trace_id=workflow_id,      # Links events together
    session_id=session_id      # Groups by session
))
```

**Don't**:
```python
# ❌ Don't skip trace_id
await bus.publish(Event(
    event_type=AGENT_INVOKED,
    timestamp=datetime.utcnow(),
    payload={...}
    # Missing trace_id - can't track workflow!
))
```

### 2. Error Handling

**Do**:
```python
# ✅ Always publish failure events
try:
    result = await risky_operation()
except Exception as e:
    await bus.publish(Event(
        event_type=AGENT_FAILED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "my-agent", "id": "agent-123"},
            "error": str(e),
            "error_type": type(e).__name__
        }
    ))
    raise
```

### 3. Performance Monitoring

**Do**:
```python
# ✅ Track actual performance
start_time = datetime.utcnow()
result = await do_work()
end_time = datetime.utcnow()

duration_ms = (end_time - start_time).total_seconds() * 1000

await bus.publish(Event(
    event_type=AGENT_COMPLETED,
    timestamp=end_time,
    payload={
        "agent": {"name": "my-agent", "id": "agent-123"},
        "duration_ms": duration_ms,  # Actual measured time
        "tokens": token_count,
        "cost": calculate_cost(token_count)
    }
))
```

### 4. Resource Tracking

**Do**:
```python
# ✅ Track tokens and costs accurately
def calculate_cost(tokens, model="gpt-4"):
    rates = {
        "gpt-4": 0.00003,  # $0.03 per 1k tokens
        "gpt-3.5": 0.000002
    }
    return tokens * rates.get(model, 0)

await bus.publish(Event(
    event_type=AGENT_COMPLETED,
    timestamp=datetime.utcnow(),
    payload={
        "agent": {...},
        "tokens": actual_token_count,
        "cost": calculate_cost(actual_token_count)
    }
))
```

---

## Production Considerations

### 1. Environment Configuration

```python
import os

# Use environment variables for configuration
WEBSOCKET_PORT = int(os.getenv('WEBSOCKET_PORT', 8765))
DASHBOARD_PORT = int(os.getenv('DASHBOARD_PORT', 8080))
ENABLE_DASHBOARD = os.getenv('ENABLE_DASHBOARD', 'true').lower() == 'true'

components = initialize_observability(
    websocket_port=WEBSOCKET_PORT,
    dashboard_port=DASHBOARD_PORT,
    start_dashboard=ENABLE_DASHBOARD
)
```

### 2. Logging Integration

```python
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Log observability platform status
logger.info("Observability platform initialized")
logger.info(f"WebSocket server: ws://localhost:{WEBSOCKET_PORT}")
logger.info(f"Dashboard: http://localhost:{DASHBOARD_PORT}")
```

### 3. Graceful Shutdown

```python
import signal

async def shutdown(monitor):
    """Graceful shutdown handler."""
    logger.info("Shutting down observability platform...")
    await monitor.stop()
    shutdown_observability()
    logger.info("Shutdown complete")

async def main():
    components = initialize_observability(...)
    monitor = components['monitor']
    await monitor.start()

    # Register shutdown handlers
    loop = asyncio.get_event_loop()
    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(sig, lambda: asyncio.create_task(shutdown(monitor)))

    # Run application
    await run_app()
```

### 4. Security

**Don't expose WebSocket/Dashboard publicly**:
```python
# ✅ Bind to localhost only (not accessible from outside)
components = initialize_observability(
    websocket_host="localhost",  # Not 0.0.0.0!
    websocket_port=8765
)
```

**Use firewall for production**:
```bash
# Only allow localhost connections
sudo ufw deny 8765
sudo ufw deny 8080
```

---

## Real-World Example: API Server

```python
"""
Example: FastAPI server with observability
"""
from fastapi import FastAPI
from datetime import datetime
import asyncio
from src.core.event_bus import Event, get_event_bus
from src.core.event_types import WORKFLOW_STARTED, WORKFLOW_COMPLETED, AGENT_INVOKED, AGENT_COMPLETED
from src.observability import initialize_observability, shutdown_observability

app = FastAPI()

# Global observability components
observability_components = None

@app.on_event("startup")
async def startup():
    """Initialize observability on startup."""
    global observability_components

    observability_components = initialize_observability(
        websocket_port=8765,
        dashboard_port=8080,
        start_dashboard=True
    )

    monitor = observability_components['monitor']
    await monitor.start()

    print("✅ Observability platform started")

@app.on_event("shutdown")
async def shutdown_app():
    """Cleanup on shutdown."""
    if observability_components:
        monitor = observability_components['monitor']
        await monitor.stop()
        shutdown_observability()

    print("✅ Observability platform stopped")

@app.post("/process")
async def process_request(data: dict):
    """Process request with full observability."""
    bus = get_event_bus()
    workflow_id = f"request-{datetime.utcnow().timestamp()}"

    # Workflow started
    await bus.publish(Event(
        event_type=WORKFLOW_STARTED,
        timestamp=datetime.utcnow(),
        payload={"workflow_id": workflow_id, "endpoint": "/process"},
        trace_id=workflow_id
    ))

    # Agent 1: Validate
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "validator", "id": "v1"},
            "invoked_by": "api",
            "reason": "Validate input"
        },
        trace_id=workflow_id
    ))

    # Do validation
    start = datetime.utcnow()
    validation_result = validate_data(data)
    end = datetime.utcnow()

    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=end,
        payload={
            "agent": {"name": "validator", "id": "v1"},
            "duration_ms": (end - start).total_seconds() * 1000,
            "tokens": 100,
            "cost": 0.003
        },
        trace_id=workflow_id
    ))

    # Agent 2: Process
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "processor", "id": "p1"},
            "invoked_by": "api",
            "reason": "Process data"
        },
        trace_id=workflow_id
    ))

    start = datetime.utcnow()
    result = await process_data(data)
    end = datetime.utcnow()

    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=end,
        payload={
            "agent": {"name": "processor", "id": "p1"},
            "duration_ms": (end - start).total_seconds() * 1000,
            "tokens": 500,
            "cost": 0.015
        },
        trace_id=workflow_id
    ))

    # Workflow completed
    await bus.publish(Event(
        event_type=WORKFLOW_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={"workflow_id": workflow_id},
        trace_id=workflow_id
    ))

    return {"result": result}

def validate_data(data):
    # Validation logic
    return True

async def process_data(data):
    # Processing logic
    await asyncio.sleep(0.1)
    return {"status": "success"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---

## Performance Optimization

### 1. Batch Event Publishing

```python
# For high-throughput scenarios
events = []

# Collect events
for item in large_dataset:
    events.append(Event(...))

# Publish in batch
await asyncio.gather(*[bus.publish(e) for e in events])
```

### 2. Sampling

```python
# Sample events in high-traffic scenarios
import random

if random.random() < 0.1:  # 10% sampling
    await bus.publish(event)
```

### 3. Async Everything

```python
# ✅ Use async file operations
import aiofiles

async def save_report(report):
    async with aiofiles.open('report.md', 'w') as f:
        await f.write(report)

# ❌ Don't block the event loop
def save_report_blocking(report):
    with open('report.md', 'w') as f:  # Blocks!
        f.write(report)
```

---

## Exercise 7

Complete the final integration exercise:

```bash
python exercises/exercise_06_integration.py
```

This exercise walks you through integrating the full platform into a simulated project.

---

## 🎯 Module 7 Success Criteria

- [ ] Can integrate observability into existing projects
- [ ] Understand production best practices
- [ ] Can configure for different environments
- [ ] Know security considerations
- [ ] Can optimize for performance

---

## 🎓 Training Complete!

Congratulations! You've completed all 7 modules of the SubAgent Tracking System training.

**What you've learned**:
1. ✅ Installation and project setup
2. ✅ Event-driven architecture fundamentals
3. ✅ Event system deep dive
4. ✅ Real-time monitoring and dashboards
5. ✅ Analytics and insight generation
6. ✅ Fleet monitoring and optimization
7. ✅ Production integration and best practices

---

## 🚀 Next Steps

### 1. Hands-On Project

Apply everything you learned:

```bash
cd refactoring-project
cat README.md
```

Refactor legacy code while adding complete observability.

### 2. Reference Materials

- **Glossary**: `resources/glossary.md` - Technical term definitions
- **Troubleshooting**: `resources/troubleshooting.md` - Common issues
- **Best Practices**: `resources/best-practices.md` - Production tips

### 3. Real Projects

Integrate the observability platform into your own projects!

---

## 📚 Additional Resources

- Main project documentation: `../subAgentTracking/README.md`
- API reference: `../subAgentTracking/.claude/PHASE_3_FINAL_SUMMARY.md`
- Examples: `../subAgentTracking/examples/`
- Tests: `../subAgentTracking/tests/`

---

**Thank you for completing this training!** 🎉

You're now equipped to build observable multi-agent systems with comprehensive tracking, analytics, and insights.
