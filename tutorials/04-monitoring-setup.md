# Module 4: Real-Time Monitoring Setup (90 minutes)

Welcome to Module 4! Now you'll learn how to monitor multi-agent workflows in real-time using the observability platform.

**What you'll learn**:
- ✅ Starting the WebSocket server
- ✅ Connecting to the real-time monitor
- ✅ Using the browser dashboard
- ✅ Filtering events in real-time
- ✅ Understanding metrics aggregation
- ✅ Reading rolling window statistics

**Prerequisites**: Complete [Module 3: Event System](./03-event-system.md)

---

## Overview: The Monitoring Stack

```
┌─────────────────────────────────────────────────────────┐
│                   BROWSER DASHBOARD                     │
│  Charts │ Live Events │ Metrics │ Workflows             │
└──────────────────┬──────────────────────────────────────┘
                   │ WebSocket (ws://localhost:8765)
┌──────────────────▼──────────────────────────────────────┐
│              REAL-TIME MONITOR                          │
│  - WebSocket server                                     │
│  - Client connection management                         │
│  - Event filtering and streaming                        │
└──────────────────┬──────────────────────────────────────┘
                   │ Subscribes to events
┌──────────────────▼──────────────────────────────────────┐
│                  EVENT BUS                              │
│  All events flow through here                           │
└──────────────────┬──────────────────────────────────────┘
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
┌─────────────────┐  ┌─────────────────┐
│ METRICS         │  │ ANALYTICS       │
│ AGGREGATOR      │  │ ENGINE          │
│                 │  │                 │
│ Rolling windows │  │ Pattern         │
│ (1m, 5m, 15m)   │  │ detection       │
└─────────────────┘  └─────────────────┘
```

---

## Part 1: Initializing the Observability Platform

### The Simple Way

```python
from src.observability import initialize_observability

# Initialize everything with defaults
components = initialize_observability(
    websocket_port=8765,      # WebSocket server port
    dashboard_port=8080,      # Dashboard HTTP server
    start_dashboard=True,     # Start dashboard automatically
    auto_subscribe=True       # Auto-subscribe to event bus
)

# Components created:
# - components['monitor'] = RealTimeMonitor
# - components['aggregator'] = MetricsAggregator
# - components['dashboard'] = DashboardServer (if start_dashboard=True)
```

### Starting the WebSocket Server

```python
import asyncio

# Get monitor from components
monitor = components['monitor']

# Start WebSocket server (async operation)
await monitor.start()

print("WebSocket server running on ws://localhost:8765")
print("Dashboard available at http://localhost:8080")

# Keep server running
try:
    while True:
        await asyncio.sleep(1)
except KeyboardInterrupt:
    # Cleanup
    await monitor.stop()
```

### Complete Example

```python
import asyncio
from src.observability import initialize_observability, shutdown_observability

async def main():
    # Initialize
    components = initialize_observability(
        websocket_port=8765,
        dashboard_port=8080,
        start_dashboard=True
    )

    # Start WebSocket server
    monitor = components['monitor']
    await monitor.start()

    print("Observability platform running!")
    print("- WebSocket: ws://localhost:8765")
    print("- Dashboard: http://localhost:8080")
    print("Press Ctrl+C to stop")

    try:
        # Keep running
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        await monitor.stop()
        shutdown_observability()

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Part 2: Understanding the Dashboard

### Opening the Dashboard

Once the servers are running:

1. Open browser: `http://localhost:8080`
2. You'll see the dashboard with several sections:

```
┌─────────────────────────────────────────────────────────┐
│            SubAgent Tracking Dashboard                  │
├─────────────────────────────────────────────────────────┤
│ Status: ● Connected    Events: 42    Active Agents: 3  │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  📊 METRICS                    📈 LIVE EVENTS          │
│  ┌─────────────────────┐      ┌───────────────────┐   │
│  │ Events/sec: 12.5    │      │ AGENT_INVOKED     │   │
│  │ Agents/min: 8       │      │ test-engineer     │   │
│  │ Tokens/sec: 450     │      │ 2 seconds ago     │   │
│  │ Cost/hr: $2.40      │      ├───────────────────┤   │
│  └─────────────────────┘      │ TOOL_USED         │   │
│                               │ Write config.py   │   │
│  📉 PERFORMANCE               │ 5 seconds ago     │   │
│  ┌─────────────────────┐      └───────────────────┘   │
│  │ Avg Duration: 2.3s  │                               │
│  │ P95 Duration: 5.1s  │      🔍 ACTIVE WORKFLOWS      │
│  │ P99 Duration: 8.2s  │      ┌───────────────────┐   │
│  └─────────────────────┘      │ wf-001 (3 agents) │   │
│                               │ wf-002 (1 agent)  │   │
│  💰 COST TRACKING             └───────────────────┘   │
│  ┌─────────────────────┐                               │
│  │ Total: $4.50        │                               │
│  │ This Hour: $2.40    │                               │
│  │ Projected/Day: $57  │                               │
│  └─────────────────────┘                               │
└─────────────────────────────────────────────────────────┘
```

### Dashboard Sections Explained

**1. Status Bar**
- Connection status (Connected/Disconnected)
- Total events received
- Number of active agents

**2. Metrics Panel**
- Real-time throughput (events/sec, agents/min)
- Resource usage (tokens/sec, cost/hr)

**3. Performance Panel**
- Average agent duration
- Percentiles (P95, P99) for identifying slow agents

**4. Cost Tracking**
- Cumulative cost
- Current hour spending
- Projected daily cost

**5. Live Events Stream**
- Most recent events in real-time
- Auto-scrolling feed

**6. Active Workflows**
- Currently running workflows
- Agent count per workflow

---

## Part 3: Event Filtering

### Why Filter?

In a busy system, you might see hundreds of events per second. Filtering helps you focus on what matters.

### Client-Side Filtering

```python
from src.observability import get_realtime_monitor
from src.observability.realtime_monitor import EventFilter, FilterType

# Get monitor
monitor = get_realtime_monitor()

# Create filter: Only AGENT_COMPLETED events
filter1 = EventFilter(
    filter_type=FilterType.INCLUDE,
    event_types=["AGENT_COMPLETED"]
)

# Create filter: Exclude TOOL_USED events
filter2 = EventFilter(
    filter_type=FilterType.EXCLUDE,
    event_types=["TOOL_USED"]
)

# Apply filter when client connects
# (This is usually done automatically by dashboard)
```

### Dashboard Filtering

In the browser dashboard:

```
Filters: [AGENT_INVOKED ✓] [AGENT_COMPLETED ✓] [TOOL_USED ✗]
         [Show All] [Clear Filters]
```

Click event types to toggle visibility.

---

## Part 4: Metrics Aggregation

### What Are Rolling Windows?

The metrics aggregator calculates statistics over time windows:
- **1-minute window**: Last 60 seconds
- **5-minute window**: Last 5 minutes
- **15-minute window**: Last 15 minutes

As time passes, old data slides out and new data slides in.

**Visual representation**:
```
Time:  09:00  09:01  09:02  09:03  09:04  09:05
       ├─────┼─────┼─────┼─────┼─────┼─────┤

1-min  [─────]
window        [─────]
                    [─────]
                          [─────]
                                [─────]

5-min  [─────────────────────────────]
window       [─────────────────────────────]
```

### Querying Metrics

```python
from src.observability import get_metrics_aggregator, WindowSize

# Get aggregator
aggregator = get_metrics_aggregator()

# Get 1-minute statistics
stats_1m = aggregator.get_stats(WindowSize.ONE_MINUTE)

print(f"Events in last minute: {stats_1m.total_events}")
print(f"Events per second: {stats_1m.events_per_second:.2f}")
print(f"Agents active: {stats_1m.agents_active}")
print(f"Average duration: {stats_1m.avg_agent_duration_ms:.0f}ms")
print(f"P95 duration: {stats_1m.p95_agent_duration_ms:.0f}ms")
print(f"Total tokens: {stats_1m.total_tokens:,}")
print(f"Total cost: ${stats_1m.total_cost:.2f}")

# Get all windows at once
all_stats = aggregator.get_all_stats()
for window_size, snapshot in all_stats.items():
    print(f"\n{window_size}s window:")
    print(f"  Events: {snapshot.total_events}")
    print(f"  Tokens: {snapshot.total_tokens:,}")
    print(f"  Cost: ${snapshot.total_cost:.2f}")
```

### Cumulative Statistics

Track totals across all time:

```python
# Get all-time cumulative stats
cumulative = aggregator.get_cumulative_stats()

print(f"Total events (all time): {cumulative['total_events']}")
print(f"Total tokens (all time): {cumulative['total_tokens']:,}")
print(f"Total cost (all time): ${cumulative['total_cost']:.2f}")
```

---

## Part 5: Monitoring a Live Workflow

### Complete Example

Let's monitor a realistic workflow in real-time:

```python
import asyncio
from datetime import datetime
from src.core.event_bus import Event, get_event_bus
from src.core.event_types import (
    WORKFLOW_STARTED, WORKFLOW_COMPLETED,
    AGENT_INVOKED, AGENT_COMPLETED, TOOL_USED
)
from src.observability import (
    initialize_observability,
    shutdown_observability,
    get_observability_stats
)

async def simulate_workflow():
    """Simulate a multi-agent workflow."""
    bus = get_event_bus()
    workflow_id = "wf-demo-001"

    # Start workflow
    await bus.publish(Event(
        event_type=WORKFLOW_STARTED,
        timestamp=datetime.utcnow(),
        payload={
            "workflow_id": workflow_id,
            "task": "Implement authentication feature"
        },
        trace_id=workflow_id
    ))

    # Agent 1: config-architect
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "config-architect", "id": "agent-1"},
            "invoked_by": "orchestrator",
            "reason": "Configure auth system"
        },
        trace_id=workflow_id
    ))

    await asyncio.sleep(1)

    await bus.publish(Event(
        event_type=TOOL_USED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "config-architect", "id": "agent-1"},
            "tool": "Write",
            "details": {"file": "auth_config.py", "lines": 45}
        },
        trace_id=workflow_id
    ))

    await asyncio.sleep(1)

    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "config-architect", "id": "agent-1"},
            "duration_ms": 2000,
            "tokens": 1500,
            "cost": 0.045
        },
        trace_id=workflow_id
    ))

    # Agent 2: test-engineer (parallel with agent 3)
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "test-engineer", "id": "agent-2"},
            "invoked_by": "orchestrator",
            "reason": "Test auth implementation"
        },
        trace_id=workflow_id
    ))

    # Agent 3: doc-writer (parallel with agent 2)
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "doc-writer", "id": "agent-3"},
            "invoked_by": "orchestrator",
            "reason": "Document auth API"
        },
        trace_id=workflow_id
    ))

    await asyncio.sleep(2)

    # Both complete
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "test-engineer", "id": "agent-2"},
            "duration_ms": 2000,
            "tokens": 2000,
            "cost": 0.06
        },
        trace_id=workflow_id
    ))

    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "doc-writer", "id": "agent-3"},
            "duration_ms": 2000,
            "tokens": 3000,
            "cost": 0.09
        },
        trace_id=workflow_id
    ))

    # Workflow complete
    await bus.publish(Event(
        event_type=WORKFLOW_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "workflow_id": workflow_id,
            "total_duration_ms": 4000,
            "total_cost": 0.195
        },
        trace_id=workflow_id
    ))


async def main():
    """Run monitoring demo."""
    print("Starting observability platform...\n")

    # Initialize
    components = initialize_observability(
        websocket_port=8765,
        dashboard_port=8080,
        start_dashboard=True
    )

    # Start WebSocket server
    monitor = components['monitor']
    await monitor.start()

    print("✅ Observability platform running!")
    print(f"   WebSocket: ws://localhost:8765")
    print(f"   Dashboard: http://localhost:8080")
    print()
    print("Open the dashboard in your browser to watch events in real-time!")
    print()

    input("Press Enter to start workflow simulation...")

    # Simulate workflow
    print("\nSimulating workflow...")
    await simulate_workflow()

    # Wait for events to process
    await asyncio.sleep(1)

    # Get statistics
    print("\n" + "="*70)
    print("STATISTICS")
    print("="*70)

    stats = get_observability_stats()

    if stats['metrics']['cumulative']:
        cumulative = stats['metrics']['cumulative']
        print(f"\nCumulative Stats:")
        print(f"  Total events: {cumulative['total_events']}")
        print(f"  Total tokens: {cumulative['total_tokens']:,}")
        print(f"  Total cost: ${cumulative['total_cost']:.3f}")

    if '60' in stats['metrics']['windows']:
        window_1m = stats['metrics']['windows']['60']
        print(f"\n1-Minute Window:")
        print(f"  Events: {window_1m['total_events']}")
        print(f"  Events/sec: {window_1m['events_per_second']:.2f}")
        print(f"  Agents active: {window_1m['agents_active']}")
        print(f"  Agents completed: {window_1m['agents_completed']}")
        print(f"  Avg duration: {window_1m['avg_agent_duration_ms']:.0f}ms")

    print("\n" + "="*70)
    print("\nPress Ctrl+C to stop servers")

    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        await monitor.stop()
        shutdown_observability()
        print("✅ Stopped")

if __name__ == "__main__":
    asyncio.run(main())
```

### What You'll See

When you run this:

1. **Terminal**: Server startup messages and statistics
2. **Dashboard**: Real-time event stream showing:
   - Workflow start
   - Agent invocations
   - Tool usage
   - Agent completions
   - Workflow completion
3. **Metrics**: Live updates of throughput and costs
4. **Charts**: Visual representation of activity

---

## Part 6: Understanding Percentiles

### What Are Percentiles?

Percentiles tell you the distribution of values:

- **P50 (median)**: 50% of values are below this
- **P95**: 95% of values are below this
- **P99**: 99% of values are below this

**Example**:
```
Agent durations: [1s, 1s, 2s, 2s, 2s, 3s, 3s, 4s, 8s, 10s]

Avg: 3.6s  (misleading - skewed by 10s outlier)
P50: 2s    (half of agents finish in 2s or less)
P95: 10s   (95% finish in 10s or less)
P99: 10s   (99% finish in 10s or less)
```

**Why P95/P99 matter more than average**:
- Average can be skewed by outliers
- P95 tells you worst-case for most requests
- P99 shows if you have rare slowdowns

### Reading Percentile Metrics

```python
stats = aggregator.get_stats(WindowSize.ONE_MINUTE)

if stats.avg_agent_duration_ms > stats.p95_agent_duration_ms * 0.8:
    print("⚠️  Average is close to P95 - many slow agents!")

if stats.p99_agent_duration_ms > stats.p95_agent_duration_ms * 2:
    print("⚠️  P99 is much higher than P95 - rare extreme slowdowns!")
```

---

## Exercise 4

Practice monitoring with the interactive exercise:

```bash
python exercises/exercise_03_monitoring.py
```

**What you'll do**:
1. Start the observability platform
2. Connect to WebSocket server
3. Simulate workflows and watch in real-time
4. Query metrics from different time windows
5. Understand percentile statistics

---

## 🎯 Module 4 Success Criteria

- [ ] Can initialize the observability platform
- [ ] Can start and stop the WebSocket server
- [ ] Understand the dashboard layout
- [ ] Know how to filter events
- [ ] Understand rolling window metrics
- [ ] Can interpret percentile statistics (P95, P99)

---

## 📝 Key Takeaways

**Monitoring Components**:
- Real-time monitor streams events via WebSocket
- Metrics aggregator calculates rolling statistics
- Dashboard visualizes everything in browser

**Time Windows**:
- 1-minute: Recent short-term trends
- 5-minute: Medium-term patterns
- 15-minute: Longer-term behavior
- Cumulative: All-time totals

**Key Metrics**:
- Throughput: Events/sec, Agents/min
- Performance: Avg, P50, P95, P99 duration
- Resources: Tokens/sec, Cost/hr

**Percentiles**:
- P50 shows typical performance
- P95 shows worst-case for most requests
- P99 reveals rare extreme slowdowns

---

## 🚀 Next Steps

Great work! You can now monitor workflows in real-time.

**Next module**: [Module 5: Analytics & Insights](./05-analytics-insights.md)

**What you'll learn**:
- Running analytics to detect patterns
- Cost analysis and projections
- Performance regression detection
- Generating actionable insights
- Creating insight reports

**Estimated time**: 90 minutes

---

**Ready to continue?** Head to [Module 5: Analytics & Insights](./05-analytics-insights.md)!
