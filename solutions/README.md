# Exercise Solutions

Complete solutions for all exercises with explanations.

---

## Exercise 1: Installation Verification

**Expected Output:**
```
✅ Python 3.10+ detected
✅ Virtual environment activated
✅ All packages installed
✅ Core modules imported
✅ Event created and published
✅ Project structure verified

All checks passed! Installation complete.
```

**Common Issues:**
- Missing `(venv)` prefix → Activate virtual environment
- Import errors → Run `pip install -r requirements.txt`
- Wrong directory → Run from `subAgentTracking-training/`

---

## Exercise 2: Creating Your First Event

**Key Concepts Demonstrated:**

1. **Event Creation:**
```python
event = Event(
    event_type="CUSTOM_EVENT",
    timestamp=datetime.utcnow(),
    payload={"message": "Hello!"}
)
```

2. **Publishing:**
```python
bus = get_event_bus()
await bus.publish(event)
```

3. **Subscribing:**
```python
async def handler(event):
    print(f"Received: {event.event_type}")

bus.subscribe("CUSTOM_EVENT", handler)
```

**Expected Learning:**
- Events are messages with type, timestamp, and payload
- Event bus routes messages (pub/sub pattern)
- Multiple handlers can subscribe to same event
- Async/await for non-blocking operations

---

## Exercise 3: Real-Time Monitoring

**Key Concepts:**

1. **Initialize Platform:**
```python
components = initialize_observability(
    websocket_port=8765,
    dashboard_port=8080,
    start_dashboard=True
)
```

2. **Start WebSocket:**
```python
monitor = components['monitor']
await monitor.start()
```

3. **Query Metrics:**
```python
stats = get_observability_stats()
cumulative = stats['metrics']['cumulative']
print(f"Total cost: ${cumulative['total_cost']:.2f}")
```

**Expected Output:**
- WebSocket server running
- Events streaming in real-time
- Metrics updating (events/sec, tokens, cost)
- Percentile statistics (P50, P95, P99)

---

## Exercise 4: Analytics and Insights

**Key Concepts:**

1. **Pattern Detection:**
```python
analytics = get_analytics_engine()
patterns = analytics.analyze_events(events)

# Patterns detected:
# - Bottleneck (slow agent)
# - Recurring failure (flaky agent)
# - Inefficient operation (repeated reads)
```

2. **Cost Analysis:**
```python
cost_analysis = analytics.analyze_costs(events)
print(f"Total: ${cost_analysis.total_cost:.2f}")
print(f"Most expensive: {cost_analysis.most_expensive_agents}")
```

3. **Insight Generation:**
```python
insights = insight_engine.generate_insights(
    patterns=patterns,
    cost_analysis=cost_analysis
)

# Insights prioritized: CRITICAL, HIGH, MEDIUM, LOW
```

**Expected Learning:**
- Analytics detects patterns automatically
- Cost analysis identifies optimization opportunities
- Insights provide actionable recommendations
- Reports document findings

---

## Exercise 5: Fleet Monitoring

**Key Concepts:**

1. **Workflow Tracking:**
```python
fleet = get_fleet_monitor()
workflow = fleet.get_workflow_state("wf-001")
print(f"Duration: {workflow.total_duration_ms}ms")
```

2. **Bottleneck Detection:**
```python
bottlenecks = fleet.detect_bottlenecks("wf-001")
for b in bottlenecks:
    print(f"{b.bottleneck_type}: {b.description}")
```

3. **Parallel vs Sequential:**
```python
# Sequential: agents run one after another
# Duration: 6000ms (2000ms + 2000ms + 2000ms)

# Parallel: agents run simultaneously
# Duration: 2000ms (max of all agents)

# Speedup: 3x faster!
```

**Expected Learning:**
- Track complete workflow lifecycles
- Detect bottlenecks (slow agents, sequential execution)
- Optimize by parallelizing independent agents
- Visualize execution timelines

---

## Exercise 6: Full Integration

**Key Concepts:**

1. **Complete Integration:**
```python
# Initialize everything
components = initialize_observability(...)

# Run workflow with full observability
await bus.publish(Event(WORKFLOW_STARTED, ...))
await bus.publish(Event(AGENT_INVOKED, ...))
await bus.publish(Event(AGENT_COMPLETED, ...))

# Analyze results
stats = get_observability_stats()
```

2. **Capture Issues:**
```python
# Failures automatically tracked
await bus.publish(Event(AGENT_FAILED, ...))

# Bottlenecks automatically detected
# Costs automatically aggregated
# Insights automatically generated
```

**Expected Learning:**
- Complete platform integration
- All components working together
- Automatic issue detection
- Comprehensive metrics and insights

---

## Common Patterns Across All Exercises

### 1. Async/Await Usage

**Always use await:**
```python
# ✅ Correct
await bus.publish(event)
await monitor.start()

# ❌ Wrong
bus.publish(event)  # Returns coroutine, doesn't run!
```

### 2. Error Handling

**Wrap in try/except:**
```python
try:
    await risky_operation()
except Exception as e:
    logger.error(f"Error: {e}")
    # Publish failure event for observability
```

### 3. Event Publishing Pattern

**Always include context:**
```python
await bus.publish(Event(
    event_type=EVENT_TYPE,
    timestamp=datetime.utcnow(),
    payload={
        "agent": {"name": "...", "id": "..."},
        "duration_ms": ...,
        "tokens": ...,
        "cost": ...
    },
    trace_id=workflow_id,  # Important for linking events!
    session_id=session_id
))
```

### 4. Cleanup Pattern

**Always cleanup:**
```python
try:
    await monitor.start()
    # Do work...
finally:
    await monitor.stop()
    shutdown_observability()
```

---

## Troubleshooting Solutions

### Issue: "ModuleNotFoundError"
**Solution:** Activate virtual environment
```bash
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### Issue: "Address already in use"
**Solution:** Use different port
```python
initialize_observability(websocket_port=8766)  # Different port
```

### Issue: Events not appearing
**Solution:** Check auto_subscribe=True
```python
initialize_observability(auto_subscribe=True)  # Must be True!
```

---

## Next Steps After Exercises

1. **Apply to Real Project:**
   - Integrate observability into your own code
   - Track actual workflows
   - Generate real insights

2. **Customize:**
   - Create custom event types
   - Add custom insight templates
   - Extend analytics patterns

3. **Refactoring Project:**
   - Apply everything learned
   - Refactor legacy code
   - Track refactoring progress
   - Generate improvement insights

---

## Quick Reference

**Initialize Platform:**
```python
components = initialize_observability()
monitor = components['monitor']
await monitor.start()
```

**Publish Event:**
```python
await bus.publish(Event(event_type, datetime.utcnow(), payload))
```

**Query Metrics:**
```python
stats = get_observability_stats()
```

**Run Analytics:**
```python
patterns = get_analytics_engine().analyze_events(events)
insights = get_insight_engine().generate_insights(patterns, cost_analysis)
```

**Track Workflow:**
```python
workflow = get_fleet_monitor().get_workflow_state(workflow_id)
bottlenecks = get_fleet_monitor().detect_bottlenecks(workflow_id)
```

---

**You've completed all exercises!** 🎉

Now you're ready for the **Refactoring Project** where you'll apply everything you've learned to real code!
