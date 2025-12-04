# Module 5: Analytics & Insights (90 minutes)

Welcome to Module 5! Learn how to analyze patterns, detect issues, and generate actionable recommendations.

**What you'll learn**:
- ✅ Running analytics on event data
- ✅ Detecting performance bottlenecks
- ✅ Identifying recurring failures
- ✅ Cost analysis and projections
- ✅ Generating insight reports

**Prerequisites**: Complete [Module 4: Monitoring Setup](./04-monitoring-setup.md)

---

## Analytics Engine Overview

The analytics engine processes historical event data to find patterns:

```python
from src.observability.analytics_engine import get_analytics_engine

# Get engine
engine = get_analytics_engine()

# Analyze events
patterns = engine.analyze_events(event_list)

# Results: List of Pattern objects
for pattern in patterns:
    print(f"{pattern.severity}: {pattern.description}")
```

---

## Pattern Types

### 1. Bottleneck Detection

Finds agents that are significantly slower than average:

```python
# Pattern detected:
{
    "pattern_type": "bottleneck",
    "severity": "high",
    "description": "refactor-agent is 5x slower than average",
    "evidence": {
        "agent": "refactor-agent",
        "avg_duration_ms": 15000,
        "baseline_avg_ms": 3000,
        "slowdown_factor": 5.0
    },
    "recommendation": "Optimize refactor-agent or split into smaller tasks"
}
```

### 2. Recurring Failures

Identifies agents that fail frequently:

```python
# Pattern detected:
{
    "pattern_type": "recurring_failure",
    "severity": "critical",
    "description": "test-engineer fails 40% of the time",
    "evidence": {
        "agent": "test-engineer",
        "failures": 4,
        "total_invocations": 10,
        "failure_rate": 0.4
    },
    "recommendation": "Investigate test-engineer failures immediately"
}
```

### 3. Inefficient Operations

Detects operations with poor performance:

```python
# Pattern detected:
{
    "pattern_type": "inefficient_operation",
    "severity": "medium",
    "description": "File 'config.py' read 15 times",
    "evidence": {
        "operation": "Read",
        "file": "config.py",
        "count": 15
    },
    "recommendation": "Cache config.py contents to reduce disk I/O"
}
```

---

## Cost Analysis

### Running Cost Analysis

```python
from src.observability.analytics_engine import get_analytics_engine

engine = get_analytics_engine()

# Analyze costs from event data
cost_analysis = engine.analyze_costs(event_list)

print(f"Total cost: ${cost_analysis.total_cost:.2f}")
print(f"Total tokens: {cost_analysis.total_tokens:,}")
print(f"Projected monthly: ${cost_analysis.projected_monthly_cost:.2f}")

print("\nMost expensive agents:")
for agent, cost in cost_analysis.most_expensive_agents:
    print(f"  {agent}: ${cost:.2f}")
```

### Cost Analysis Output

```python
CostAnalysis(
    total_cost=4.50,
    total_tokens=150000,
    cost_by_agent={
        "doc-writer": 2.10,      # 47% of cost
        "refactor-agent": 1.80,  # 40% of cost
        "test-engineer": 0.60    # 13% of cost
    },
    most_expensive_agents=[
        ("doc-writer", 2.10),
        ("refactor-agent", 1.80)
    ],
    projected_monthly_cost=3240.00  # $4.50/day * 720 hours
)
```

---

## Insight Generation

### Creating Insights from Patterns

```python
from src.observability.insight_engine import get_insight_engine

# Get engines
analytics_engine = get_analytics_engine()
insight_engine = get_insight_engine()

# Analyze events
patterns = analytics_engine.analyze_events(events)
cost_analysis = analytics_engine.analyze_costs(events)

# Generate insights
insights = insight_engine.generate_insights(
    patterns=patterns,
    cost_analysis=cost_analysis
)

# Review insights by priority
for insight in insights:
    print(f"[{insight.priority.name}] {insight.title}")
    print(f"  {insight.description}")
    print(f"  → {insight.recommendation}")
    print()
```

### Insight Priority Levels

- **CRITICAL**: Immediate action required (failures, severe bottlenecks)
- **HIGH**: Important optimizations (cost savings, performance)
- **MEDIUM**: Nice-to-have improvements
- **LOW**: Minor optimizations

---

## Generating Reports

### Markdown Report Generation

```python
# Generate comprehensive report
report = insight_engine.generate_report(
    insights=insights,
    title="Weekly Performance Analysis"
)

# Save to file
markdown = insight_engine.generate_markdown_report(report)
with open('performance_report.md', 'w') as f:
    f.write(markdown)

print(f"Report saved: {report.total_insights} insights")
print(f"  Critical: {report.critical_count}")
print(f"  High: {report.high_count}")
print(f"  Medium: {report.medium_count}")
```

### Sample Report Output

```markdown
# Weekly Performance Analysis

**Generated**: 2025-01-26 14:30:00
**Total Insights**: 8
**Critical**: 1 | **High**: 3 | **Medium**: 3 | **Low**: 1

## Critical Issues

### 🔴 test-engineer High Failure Rate
**Priority**: CRITICAL
**Category**: Reliability

**Description**: test-engineer fails 40% of the time (4 failures in 10 invocations)

**Impact**: Workflow reliability severely impacted

**Recommendation**: Investigate test-engineer failures immediately. Review error logs and fix root cause.

## High Priority Optimizations

### 🟠 refactor-agent Performance Bottleneck
**Priority**: HIGH
**Category**: Performance

**Description**: refactor-agent is 5x slower than average (15s vs 3s baseline)

**Impact**: Significant workflow delays

**Recommendation**: Optimize refactor-agent or split task into smaller subtasks

### 🟠 doc-writer Cost Optimization
**Priority**: HIGH
**Category**: Cost

**Description**: doc-writer accounts for 47% of total cost ($2.10 of $4.50)

**Impact**: High operational costs

**Recommendation**: Reduce doc-writer token usage through summarization or caching
```

---

## Complete Example

```python
import asyncio
from datetime import datetime, timedelta
from src.core.event_bus import Event, get_event_bus
from src.core.event_types import (
    AGENT_INVOKED, AGENT_COMPLETED, AGENT_FAILED
)
from src.observability.analytics_engine import get_analytics_engine
from src.observability.insight_engine import get_insight_engine

async def main():
    # Simulate workflow with issues
    bus = get_event_bus()
    events = []

    now = datetime.utcnow()

    # Agent 1: Fast baseline
    events.append(Event(
        event_type=AGENT_INVOKED,
        timestamp=now,
        payload={"agent": {"name": "config-architect", "id": "a1"}}
    ))
    events.append(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=2),
        payload={
            "agent": {"name": "config-architect", "id": "a1"},
            "duration_ms": 2000,
            "tokens": 1000,
            "cost": 0.03
        }
    ))

    # Agent 2: Bottleneck (very slow)
    events.append(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=3),
        payload={"agent": {"name": "refactor-agent", "id": "a2"}}
    ))
    events.append(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=18),
        payload={
            "agent": {"name": "refactor-agent", "id": "a2"},
            "duration_ms": 15000,  # 15 seconds!
            "tokens": 10000,
            "cost": 0.30
        }
    ))

    # Agent 3: Expensive
    events.append(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=19),
        payload={"agent": {"name": "doc-writer", "id": "a3"}}
    ))
    events.append(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=22),
        payload={
            "agent": {"name": "doc-writer", "id": "a3"},
            "duration_ms": 3000,
            "tokens": 50000,  # Very high!
            "cost": 1.50
        }
    ))

    # Agent 4: Failing frequently
    for i in range(5):
        events.append(Event(
            event_type=AGENT_INVOKED,
            timestamp=now + timedelta(seconds=23+i*2),
            payload={"agent": {"name": "test-engineer", "id": f"a4-{i}"}}
        ))
        # Fail 3 out of 5 times
        if i < 3:
            events.append(Event(
                event_type=AGENT_FAILED,
                timestamp=now + timedelta(seconds=24+i*2),
                payload={
                    "agent": {"name": "test-engineer", "id": f"a4-{i}"},
                    "error": "Test suite failed"
                }
            ))
        else:
            events.append(Event(
                event_type=AGENT_COMPLETED,
                timestamp=now + timedelta(seconds=24+i*2),
                payload={
                    "agent": {"name": "test-engineer", "id": f"a4-{i}"},
                    "duration_ms": 2000,
                    "tokens": 2000,
                    "cost": 0.06
                }
            ))

    # Run analytics
    print("Running analytics...\n")

    analytics_engine = get_analytics_engine()
    insight_engine = get_insight_engine()

    # Detect patterns
    patterns = analytics_engine.analyze_events(events)
    print(f"Detected {len(patterns)} patterns:\n")
    for pattern in patterns:
        print(f"  [{pattern.severity}] {pattern.pattern_type}")
        print(f"     {pattern.description}")

    # Analyze costs
    cost_analysis = analytics_engine.analyze_costs(events)
    print(f"\nCost Analysis:")
    print(f"  Total: ${cost_analysis.total_cost:.2f}")
    print(f"  Projected monthly: ${cost_analysis.projected_monthly_cost:.2f}")
    print(f"  Top spender: {cost_analysis.most_expensive_agents[0]}")

    # Generate insights
    insights = insight_engine.generate_insights(patterns, cost_analysis)
    print(f"\nGenerated {len(insights)} insights\n")

    # Create report
    report = insight_engine.generate_report(insights, title="Demo Analysis")
    markdown = insight_engine.generate_markdown_report(report)

    # Save report
    with open('.claude/training_logs/demo_analysis.md', 'w') as f:
        f.write(markdown)

    print(f"✅ Report saved to .claude/training_logs/demo_analysis.md")
    print(f"   Critical: {report.critical_count}")
    print(f"   High: {report.high_count}")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Exercise 5

Practice analytics with:

```bash
python exercises/exercise_04_analytics.py
```

---

## 🎯 Module 5 Success Criteria

- [ ] Can run analytics on event data
- [ ] Understand different pattern types
- [ ] Can interpret cost analysis
- [ ] Can generate insight reports
- [ ] Understand insight priority levels

---

## 🚀 Next Steps

**Next module**: [Module 6: Fleet Monitoring](./06-fleet-monitoring.md)

Learn to track multi-agent workflows, detect bottlenecks, and optimize execution.

**Estimated time**: 60 minutes
