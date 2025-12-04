# Module 6: Fleet Monitoring (60 minutes)

Welcome to Module 6! Learn to track multi-agent workflows, visualize execution timelines, and detect bottlenecks.

**What you'll learn**:
- ✅ Tracking workflow lifecycles
- ✅ Visualizing execution timelines
- ✅ Detecting parallelization opportunities
- ✅ Finding workflow bottlenecks
- ✅ Fleet-wide statistics

**Prerequisites**: Complete [Module 5: Analytics & Insights](./05-analytics-insights.md)

---

## Fleet Monitor Overview

The fleet monitor tracks all workflows and agents across your entire system:

```python
from src.observability.fleet_monitor import get_fleet_monitor

# Get fleet monitor
fleet = get_fleet_monitor()

# Query workflows
active = fleet.get_active_workflows()
workflow = fleet.get_workflow_state("wf-001")
timeline = fleet.get_workflow_timeline("wf-001")
bottlenecks = fleet.detect_bottlenecks("wf-001")
stats = fleet.get_fleet_statistics()
```

---

## Tracking Workflows

### Workflow Lifecycle

```
WORKFLOW_STARTED
  ↓
AGENTS EXECUTE (invoked → running → completed/failed)
  ↓
WORKFLOW_COMPLETED
```

### Workflow State

```python
# Get workflow state
workflow = fleet.get_workflow_state("wf-001")

print(f"Workflow: {workflow.workflow_id}")
print(f"Status: {workflow.status}")  # 'active' or 'completed'
print(f"Started: {workflow.start_time}")
print(f"Agents: {len(workflow.agents)}")
print(f"Total cost: ${workflow.total_cost:.2f}")
print(f"Total tokens: {workflow.total_tokens:,}")
```

### Active vs Completed

```python
# Get all active workflows
active = fleet.get_active_workflows()
print(f"Active workflows: {len(active)}")

for wf in active:
    print(f"  {wf.workflow_id}: {len(wf.agents)} agents")
```

---

## Execution Timelines

### Visualizing Agent Execution

The timeline shows when each agent started and finished:

```python
# Get timeline
timeline = fleet.get_workflow_timeline("wf-001")

for event in timeline:
    print(f"{event['timestamp']}: {event['type']} - {event.get('agent', 'N/A')}")
```

### Sample Timeline

```
2025-01-26 14:00:00: workflow_start
2025-01-26 14:00:01: agent_start - config-architect
2025-01-26 14:00:03: agent_end - config-architect (2s)
2025-01-26 14:00:04: agent_start - refactor-agent
2025-01-26 14:00:04: agent_start - test-engineer (parallel!)
2025-01-26 14:00:06: agent_end - test-engineer (2s)
2025-01-26 14:00:14: agent_end - refactor-agent (10s) ← Bottleneck!
2025-01-26 14:00:15: workflow_end
```

**Visual timeline**:
```
Time:     0s    2s    4s    6s    8s   10s   12s   14s
          ├─────┼─────┼─────┼─────┼─────┼─────┼─────┤

config    [██]
refactor              [████████████████████████]  ← Bottleneck
test                  [████]

Total workflow duration: 14s
Bottleneck: refactor-agent (10s = 71% of total time)
```

---

## Detecting Bottlenecks

### Bottleneck Types

**1. Slow Agent** - Single agent taking most of the time:
```python
bottleneck = {
    "bottleneck_type": "slow",
    "agent_name": "refactor-agent",
    "duration_ms": 10000,
    "percentage_of_workflow": 71.4,
    "description": "refactor-agent consumed 71% of workflow time"
}
```

**2. Sequential Execution** - Agents running one after another when they could run in parallel:
```python
bottleneck = {
    "bottleneck_type": "sequential",
    "agent_names": ["test-engineer", "doc-writer"],
    "potential_time_savings_ms": 3000,
    "description": "test-engineer and doc-writer could run in parallel"
}
```

### Running Bottleneck Detection

```python
# Detect bottlenecks
bottlenecks = fleet.detect_bottlenecks(
    workflow_id="wf-001",
    threshold_percent=30.0  # Flag if agent uses >30% of total time
)

for bottleneck in bottlenecks:
    print(f"Type: {bottleneck.bottleneck_type}")
    print(f"Description: {bottleneck.description}")
    print(f"Recommendation: {bottleneck.recommendation}")
```

---

## Parallelization Analysis

### Identifying Parallelization Opportunities

```python
# Check if agents ran sequentially
workflow = fleet.get_workflow_state("wf-001")

# Get all agent executions
agents = list(workflow.agents.values())

# Check for overlapping execution times
for i, agent1 in enumerate(agents):
    for agent2 in agents[i+1:]:
        # Do they overlap?
        overlap = (
            agent1.start_time < agent2.end_time and
            agent2.start_time < agent1.end_time
        )
        if not overlap:
            print(f"Opportunity: {agent1.agent_name} and {agent2.agent_name} could run in parallel")
```

---

## Fleet Statistics

### System-Wide Metrics

```python
# Get fleet-wide statistics
stats = fleet.get_fleet_statistics()

print(f"Active workflows: {stats.active_workflows}")
print(f"Completed workflows: {stats.completed_workflows}")
print(f"Total agents run: {stats.total_agents_run}")
print(f"Average agents per workflow: {stats.avg_agents_per_workflow:.1f}")
print(f"Total tokens: {stats.total_tokens:,}")
print(f"Total cost: ${stats.total_cost:.2f}")
```

---

## Complete Example

```python
import asyncio
from datetime import datetime, timedelta
from src.core.event_bus import Event, get_event_bus
from src.core.event_types import (
    WORKFLOW_STARTED, WORKFLOW_COMPLETED,
    AGENT_INVOKED, AGENT_COMPLETED
)
from src.observability.fleet_monitor import get_fleet_monitor, initialize_fleet_monitor

async def simulate_workflows():
    """Simulate multiple workflows."""
    bus = get_event_bus()
    now = datetime.utcnow()

    # Workflow 1: Sequential execution (inefficient)
    wf1 = "wf-sequential"
    await bus.publish(Event(
        event_type=WORKFLOW_STARTED,
        timestamp=now,
        payload={"workflow_id": wf1},
        trace_id=wf1
    ))

    # Agent 1
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=1),
        payload={"agent": {"name": "agent-1", "id": "a1"}},
        trace_id=wf1
    ))
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=3),
        payload={
            "agent": {"name": "agent-1", "id": "a1"},
            "duration_ms": 2000,
            "tokens": 1000,
            "cost": 0.03
        },
        trace_id=wf1
    ))

    # Agent 2 (could run in parallel but doesn't)
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=4),
        payload={"agent": {"name": "agent-2", "id": "a2"}},
        trace_id=wf1
    ))
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=6),
        payload={
            "agent": {"name": "agent-2", "id": "a2"},
            "duration_ms": 2000,
            "tokens": 1000,
            "cost": 0.03
        },
        trace_id=wf1
    ))

    await bus.publish(Event(
        event_type=WORKFLOW_COMPLETED,
        timestamp=now + timedelta(seconds=7),
        payload={"workflow_id": wf1, "total_duration_ms": 6000},
        trace_id=wf1
    ))

    # Workflow 2: Parallel execution (efficient)
    wf2 = "wf-parallel"
    await bus.publish(Event(
        event_type=WORKFLOW_STARTED,
        timestamp=now + timedelta(seconds=10),
        payload={"workflow_id": wf2},
        trace_id=wf2
    ))

    # Agents 3 and 4 start at same time
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=11),
        payload={"agent": {"name": "agent-3", "id": "a3"}},
        trace_id=wf2
    ))
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=11),
        payload={"agent": {"name": "agent-4", "id": "a4"}},
        trace_id=wf2
    ))

    # Both complete around same time
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=13),
        payload={
            "agent": {"name": "agent-3", "id": "a3"},
            "duration_ms": 2000,
            "tokens": 1000,
            "cost": 0.03
        },
        trace_id=wf2
    ))
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=13),
        payload={
            "agent": {"name": "agent-4", "id": "a4"},
            "duration_ms": 2000,
            "tokens": 1000,
            "cost": 0.03
        },
        trace_id=wf2
    ))

    await bus.publish(Event(
        event_type=WORKFLOW_COMPLETED,
        timestamp=now + timedelta(seconds=14),
        payload={"workflow_id": wf2, "total_duration_ms": 3000},
        trace_id=wf2
    ))


async def main():
    # Initialize fleet monitor
    fleet = initialize_fleet_monitor(auto_subscribe=True)

    print("Simulating workflows...\n")
    await simulate_workflows()

    await asyncio.sleep(0.5)

    # Analyze workflows
    print("="*70)
    print("FLEET ANALYSIS")
    print("="*70)

    # Fleet statistics
    stats = fleet.get_fleet_statistics()
    print(f"\nFleet Statistics:")
    print(f"  Completed workflows: {stats.completed_workflows}")
    print(f"  Total agents: {stats.total_agents_run}")
    print(f"  Total cost: ${stats.total_cost:.2f}")

    # Analyze workflow 1 (sequential)
    print(f"\nWorkflow 1 (Sequential):")
    wf1 = fleet.get_workflow_state("wf-sequential")
    print(f"  Duration: {wf1.total_duration_ms}ms")
    print(f"  Agents: {len(wf1.agents)}")

    bottlenecks1 = fleet.detect_bottlenecks("wf-sequential", threshold_percent=30.0)
    if bottlenecks1:
        print(f"  Bottlenecks detected:")
        for b in bottlenecks1:
            print(f"    - {b.description}")

    # Analyze workflow 2 (parallel)
    print(f"\nWorkflow 2 (Parallel):")
    wf2 = fleet.get_workflow_state("wf-parallel")
    print(f"  Duration: {wf2.total_duration_ms}ms")
    print(f"  Agents: {len(wf2.agents)}")
    print(f"  Time saved vs sequential: {wf1.total_duration_ms - wf2.total_duration_ms}ms")

    print(f"\n✅ Parallel execution is {wf1.total_duration_ms / wf2.total_duration_ms:.1f}x faster!")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Exercise 6

Practice fleet monitoring:

```bash
python exercises/exercise_05_fleet.py
```

---

## 🎯 Module 6 Success Criteria

- [ ] Can track workflow lifecycles
- [ ] Understand execution timelines
- [ ] Can detect bottlenecks
- [ ] Can identify parallelization opportunities
- [ ] Can query fleet-wide statistics

---

## 🚀 Next Steps

**Next module**: [Module 7: Full Integration](./07-full-integration.md)

Learn to integrate the complete observability platform into real projects.

**Estimated time**: 90 minutes
