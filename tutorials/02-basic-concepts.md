# Module 2: Basic Concepts (45 minutes)

Welcome to Module 2! Now that you have the system installed, let's understand the fundamental concepts that make the SubAgent Tracking System work.

**What you'll learn**:
- ✅ What is event-driven architecture?
- ✅ Understanding agents and workflows
- ✅ The event bus pattern
- ✅ Why observability matters
- ✅ How the tracking system works

**Prerequisites**: Complete [Module 1: Installation](./01-installation.md)

---

## 📚 Table of Contents

1. [What is Event-Driven Architecture?](#what-is-event-driven-architecture)
2. [Understanding Agents](#understanding-agents)
3. [Multi-Agent Workflows](#multi-agent-workflows)
4. [The Event Bus Pattern](#the-event-bus-pattern)
5. [Why Observability Matters](#why-observability-matters)
6. [How the Tracking System Works](#how-the-tracking-system-works)
7. [Core Components Overview](#core-components-overview)
8. [Real-World Analogy](#real-world-analogy)
9. [Exercise 2](#exercise-2)

---

## What is Event-Driven Architecture?

###  The Traditional Way (Synchronous)

Imagine calling a friend on the phone. You dial their number, wait for them to answer, talk, and hang up. If they don't answer, you're stuck waiting.

**Code example**:
```python
# Traditional synchronous approach
def process_task():
    result1 = do_step_1()  # Wait for this to finish
    result2 = do_step_2()  # Then wait for this
    result3 = do_step_3()  # Then wait for this
    return combine_results(result1, result2, result3)
```

**Problems**:
- ⏳ Slow: Each step must wait for the previous one
- 🔗 Tightly coupled: Steps depend directly on each other
- 🐛 Hard to debug: Difficult to see what happened when
- 📊 No visibility: Can't monitor progress in real-time

### The Event-Driven Way (Asynchronous)

Now imagine sending text messages. You send a message, continue doing other things, and respond when you get a reply. Multiple conversations can happen at once!

**Code example**:
```python
# Event-driven asynchronous approach
async def process_task():
    # Publish event: "Task started"
    await event_bus.publish(TaskStartedEvent())

    # Start multiple steps simultaneously
    results = await asyncio.gather(
        do_step_1_async(),  # These run at the same time!
        do_step_2_async(),
        do_step_3_async()
    )

    # Publish event: "Task completed"
    await event_bus.publish(TaskCompletedEvent(results))
```

**Benefits**:
- ⚡ Fast: Steps run in parallel when possible
- 🔓 Loosely coupled: Steps communicate via events, not direct calls
- 🐛 Easy to debug: Complete event history shows what happened
- 📊 Full visibility: Real-time monitoring of all events

### Visual Comparison

**Traditional (Sequential)**:
```
Step 1 ──► Step 2 ──► Step 3 ──► Done
(wait)      (wait)      (wait)

Total time: T1 + T2 + T3
```

**Event-Driven (Parallel)**:
```
Event Bus (Central Hub)
    │
    ├──► Step 1 ─────┐
    ├──► Step 2 ─────┤
    └──► Step 3 ─────┴──► Done

Total time: max(T1, T2, T3)
```

---

## Understanding Agents

### What is an Agent?

An **agent** is an autonomous unit of work that performs a specific task. Think of agents as specialized workers in a factory - each has a specific job and expertise.

**Examples of agents** in the SubAgent Tracking System:
- `config-architect`: Configures infrastructure (logging, error handling)
- `refactor-agent`: Refactors and modularizes code
- `test-engineer`: Writes and runs tests
- `doc-writer`: Generates documentation
- `security-auditor`: Performs security checks

### Agent Characteristics

**1. Autonomy**: Agents make their own decisions
```python
# Agent decides HOW to implement logging
agent = ConfigArchitect()
await agent.implement_logging(requirements)
# Agent chooses: structured logging with JSON format
```

**2. Specialization**: Each agent has specific expertise
```python
# Don't ask doc-writer to refactor code!
doc_writer.generate_documentation()  # ✅ Good
doc_writer.refactor_codebase()       # ❌ Not their job
```

**3. Communication via Events**: Agents publish and listen to events
```python
# Agent publishes when it starts
await event_bus.publish(AgentInvokedEvent(agent="test-engineer"))

# Agent publishes when it finishes
await event_bus.publish(AgentCompletedEvent(
    agent="test-engineer",
    duration_ms=2500,
    tests_run=42,
    tests_passed=40
))
```

### Agent Lifecycle

```
┌─────────────────────────────────────────────────────────┐
│ 1. INVOKED                                              │
│    ├─ Event: AGENT_INVOKED                              │
│    ├─ Who invoked? (orchestrator, user, another agent)  │
│    └─ Why? (reason for invocation)                      │
│                                                          │
│ 2. RUNNING                                               │
│    ├─ Agent performs its task                           │
│    ├─ May use tools (Read, Write, Edit, etc.)           │
│    ├─ May invoke sub-agents                             │
│    └─ Publishes TOOL_USED events                        │
│                                                          │
│ 3. COMPLETED or FAILED                                   │
│    ├─ Event: AGENT_COMPLETED (success)                  │
│    │   ├─ Duration                                       │
│    │   ├─ Tokens used                                    │
│    │   └─ Cost                                           │
│    │                                                      │
│    └─ Event: AGENT_FAILED (error)                       │
│        ├─ Error message                                  │
│        └─ Stack trace                                    │
└─────────────────────────────────────────────────────────┘
```

---

## Multi-Agent Workflows

### What is a Workflow?

A **workflow** is a coordinated sequence of agent executions working together to accomplish a larger goal.

**Example**: Building a new feature

```
Workflow: "Implement User Authentication"
│
├─ Agent 1: config-architect
│  └─ Task: Set up auth config and error handling
│
├─ Agent 2: refactor-agent
│  └─ Task: Create authentication module
│
├─ Agent 3: security-auditor
│  └─ Task: Audit auth implementation for vulnerabilities
│
├─ Agent 4: test-engineer
│  └─ Task: Write and run authentication tests
│
└─ Agent 5: doc-writer
   └─ Task: Document authentication API
```

### Sequential vs Parallel Execution

**Sequential** (one after another):
```
Agent 1 ──► Agent 2 ──► Agent 3 ──► Done
Config       Refactor     Tests

Use when: Next agent needs previous agent's output
```

**Parallel** (simultaneously):
```
             ┌─ Agent 2 (Tests) ─┐
Agent 1 ─────┼─ Agent 3 (Docs)  ─┼──► Done
Config       └─ Agent 4 (Audit) ─┘

Use when: Agents work independently
```

**Mixed** (combination):
```
Agent 1 ──► ┌─ Agent 2 ─┐
Config       ├─ Agent 3 ─┼──► Agent 5 ──► Done
             └─ Agent 4 ─┘     Final review

Use when: Some steps depend on others, some don't
```

### Workflow Tracking

The SubAgent Tracking System monitors the entire workflow:

```python
# Workflow started
await event_bus.publish(Event(
    event_type=WORKFLOW_STARTED,
    payload={"workflow_id": "wf-001", "task": "Implement auth"}
))

# Agents execute...
# (Each publishes AGENT_INVOKED and AGENT_COMPLETED events)

# Workflow completed
await event_bus.publish(Event(
    event_type=WORKFLOW_COMPLETED,
    payload={"workflow_id": "wf-001", "duration_ms": 45000}
))
```

---

## The Event Bus Pattern

### What is an Event Bus?

Think of an event bus as a **message delivery service** (like a post office) that routes messages between agents.

**Key concepts**:
1. **Publishers**: Send events to the bus
2. **Subscribers**: Receive events from the bus
3. **Events**: Messages containing data

### How It Works

```
┌──────────────────────────────────────────────────────────┐
│                      EVENT BUS                           │
│                   (Central Hub)                          │
│                                                          │
│  Publishers              Bus              Subscribers    │
│                                                          │
│  Agent A ──┐                          ┌──► Monitor      │
│  Agent B ──┼──► [Event Queue] ────────┼──► Analytics    │
│  Tool X  ──┘                          └──► Dashboard    │
│                                                          │
│  Events: AGENT_INVOKED, TOOL_USED, WORKFLOW_COMPLETED   │
└──────────────────────────────────────────────────────────┘
```

### Code Example

**Publishing an event** (agent sends message):
```python
from src.core.event_bus import Event, get_event_bus
from datetime import datetime

# Get event bus instance
bus = get_event_bus()

# Create event
event = Event(
    event_type="AGENT_INVOKED",
    timestamp=datetime.utcnow(),
    payload={
        "agent": {"name": "test-engineer", "id": "agent-123"},
        "invoked_by": "orchestrator",
        "reason": "Run test suite"
    }
)

# Publish to bus
await bus.publish(event)
```

**Subscribing to events** (monitor receives messages):
```python
# Define handler function
async def handle_agent_event(event):
    print(f"Agent {event.payload['agent']['name']} was invoked!")

# Subscribe to specific event type
bus.subscribe("AGENT_INVOKED", handle_agent_event)

# Now handle_agent_event will be called automatically
# whenever an AGENT_INVOKED event is published!
```

### Why Use an Event Bus?

**Without event bus** (tightly coupled):
```python
# Agent A must know about Monitor, Analytics, Dashboard
agent_a.execute()
monitor.log(agent_a.result)
analytics.track(agent_a.result)
dashboard.update(agent_a.result)
```

**With event bus** (loosely coupled):
```python
# Agent A just publishes an event
await bus.publish(AgentCompletedEvent(result))

# Monitor, Analytics, Dashboard subscribe independently
# Agent A doesn't need to know who's listening!
```

**Benefits**:
- ✅ Decoupling: Components don't need to know about each other
- ✅ Scalability: Easy to add new subscribers
- ✅ Testability: Can test components in isolation
- ✅ Flexibility: Subscribers can be added/removed dynamically

---

## Why Observability Matters

### What is Observability?

**Observability** is the ability to understand what's happening inside your system by examining its outputs (events, logs, metrics).

**Analogy**: Think of a car dashboard
- Speedometer: How fast am I going? (current state)
- Fuel gauge: How much gas is left? (resource tracking)
- Check engine light: Is something wrong? (error detection)
- Trip computer: How efficient was my last trip? (historical analysis)

### The Problem Without Observability

Imagine running a complex multi-agent workflow without tracking:

```
❓ Which agent is running right now?
❓ How long has it been running?
❓ How much is this costing?
❓ Are there any errors?
❓ Which agent is the bottleneck?
❓ Can I see what happened yesterday?
```

**You're flying blind!** 🙈

### The Solution: Comprehensive Tracking

With the SubAgent Tracking System:

```
✅ Real-time monitoring: See exactly what's happening NOW
✅ Historical analysis: Review what happened in the past
✅ Performance metrics: Measure speed, cost, efficiency
✅ Error detection: Catch and diagnose failures quickly
✅ Bottleneck identification: Find and fix slowdowns
✅ Cost tracking: Know exactly how much you're spending
```

### Three Pillars of Observability

**1. Events** (What happened?)
```python
# Every action generates an event
AGENT_INVOKED      → "test-engineer started"
TOOL_USED          → "Read file config.py"
AGENT_COMPLETED    → "test-engineer finished in 2.5s"
```

**2. Metrics** (How much/many?)
```python
# Aggregated statistics
total_agents_run: 42
total_tokens_used: 150,000
total_cost: $4.50
average_duration: 3.2 seconds
```

**3. Insights** (What does it mean?)
```python
# Actionable recommendations
"refactor-agent is 5x slower than average → Optimize or split task"
"doc-writer uses 80% of tokens → Consider summarization"
"3 agents failed in last hour → Investigate common cause"
```

---

## How the Tracking System Works

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                        │
│  (Your agents: config-architect, refactor-agent, etc.)     │
└──────────────────┬──────────────────────────────────────────┘
                   │ Publishes events
                   ▼
┌─────────────────────────────────────────────────────────────┐
│                      EVENT BUS                              │
│         (Central hub for all events)                        │
└───┬───────────┬────────────┬──────────────┬─────────────────┘
    │           │            │              │
    ▼           ▼            ▼              ▼
┌────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐
│Monitor │ │Metrics   │ │Analytics │ │Fleet         │
│(WebSoc)│ │Aggregator│ │Engine    │ │Monitor       │
│        │ │          │ │          │ │              │
│Real-   │ │Rolling   │ │Pattern   │ │Workflow      │
│time    │ │windows   │ │detection │ │tracking      │
│stream  │ │(1m, 5m,  │ │Cost      │ │Bottleneck    │
│        │ │15m)      │ │analysis  │ │detection     │
└────────┘ └──────────┘ └──────────┘ └──────────────┘
    │           │            │              │
    ▼           ▼            ▼              ▼
┌─────────────────────────────────────────────────────────────┐
│                     INSIGHT ENGINE                          │
│       (Generates actionable recommendations)                │
└──────────────────────────────────────────────────────────────┘
    │
    ▼
┌──────────────┐
│  DASHBOARD   │
│  (Browser)   │
│              │
│  Charts,     │
│  Metrics,    │
│  Insights    │
└──────────────┘
```

### Data Flow Example

Let's trace what happens when an agent runs:

**Step 1: Agent Invocation**
```python
# Agent is invoked
await bus.publish(Event(
    event_type=AGENT_INVOKED,
    payload={"agent": "test-engineer", "reason": "Run tests"}
))
```

**Step 2: Event Bus Routes Event**
```
Event Bus receives AGENT_INVOKED event
└─► Sends to all subscribers:
    ├─► Real-time Monitor (streams to dashboard via WebSocket)
    ├─► Metrics Aggregator (updates rolling statistics)
    ├─► Analytics Engine (checks for patterns)
    └─► Fleet Monitor (tracks workflow progress)
```

**Step 3: Components React**
```
Real-time Monitor:
  → Sends event to connected dashboard clients
  → Dashboard shows "test-engineer started" in real-time

Metrics Aggregator:
  → Increments "agents_active" counter
  → Records timestamp for duration calculation

Analytics Engine:
  → Adds to event history for pattern detection
  → Checks if this agent fails frequently

Fleet Monitor:
  → Updates workflow state
  → Starts timing this agent's execution
```

**Step 4: Agent Completes**
```python
await bus.publish(Event(
    event_type=AGENT_COMPLETED,
    payload={
        "agent": "test-engineer",
        "duration_ms": 2500,
        "tokens": 3000,
        "cost": 0.09
    }
))
```

**Step 5: More Analysis**
```
Metrics Aggregator:
  → Decrements "agents_active"
  → Adds duration to statistics (avg, p50, p95, p99)
  → Adds to total cost and tokens

Analytics Engine:
  → Checks if duration is abnormally slow
  → Updates cost analysis

Fleet Monitor:
  → Marks agent as completed in workflow
  → Checks if workflow is now finished

Insight Engine:
  → If patterns detected, generates recommendation
  → "test-engineer is 2x slower than average → Investigate"
```

---

## Core Components Overview

### 1. Event Bus (`src/core/event_bus.py`)

**Purpose**: Central message router

**Key features**:
- Publish events
- Subscribe to event types
- Async/await support

**When you'll use it**: Creating and publishing custom events

---

### 2. Real-Time Monitor (`src/observability/realtime_monitor.py`)

**Purpose**: Stream events to dashboard in real-time

**Key features**:
- WebSocket server
- Client connection management
- Event filtering

**When you'll use it**: Watching workflows execute live

---

### 3. Metrics Aggregator (`src/observability/metrics_aggregator.py`)

**Purpose**: Calculate rolling statistics

**Key features**:
- Time windows (1min, 5min, 15min)
- Performance metrics (avg, p50, p95, p99)
- Resource tracking (tokens, cost)

**When you'll use it**: Analyzing performance over time

---

### 4. Analytics Engine (`src/observability/analytics_engine.py`)

**Purpose**: Detect patterns and anomalies

**Key features**:
- Bottleneck detection
- Failure pattern recognition
- Cost analysis

**When you'll use it**: Finding optimization opportunities

---

### 5. Insight Engine (`src/observability/insight_engine.py`)

**Purpose**: Generate actionable recommendations

**Key features**:
- Rule-based templates
- Priority classification
- Markdown reports

**When you'll use it**: Getting specific improvement suggestions

---

### 6. Fleet Monitor (`src/observability/fleet_monitor.py`)

**Purpose**: Track multi-agent workflows

**Key features**:
- Workflow state tracking
- Execution timelines
- Parallelization analysis

**When you'll use it**: Optimizing workflow execution

---

## Real-World Analogy

Let's compare the observability system to managing a restaurant:

| Restaurant | SubAgent Tracking System |
|------------|--------------------------|
| **Kitchen (workflow)** | Multi-agent workflow |
| **Chefs (agents)** | Specialized agents (config-architect, test-engineer, etc.) |
| **Orders (events)** | Events (AGENT_INVOKED, TOOL_USED, etc.) |
| **Order tickets (event bus)** | Event bus routing messages |
| **Manager watching kitchen (monitoring)** | Real-time monitor streaming events |
| **Daily sales report (metrics)** | Metrics aggregator (1min, 5min, 15min windows) |
| **Finding slow dishes (analytics)** | Analytics engine detecting bottlenecks |
| **"Hire another prep cook" (insights)** | Insight engine recommendations |
| **Kitchen timeline (fleet tracking)** | Fleet monitor workflow visualization |

**Scenario**: Friday dinner rush

1. **Order comes in** (Event: WORKFLOW_STARTED)
   - Manager sees order on screen (Real-time monitor)
   - Kitchen timer starts (Metrics aggregator)

2. **Chefs start cooking** (Events: AGENT_INVOKED)
   - Prep cook: Chop vegetables (Agent: config-architect)
   - Line cook: Cook main dish (Agent: refactor-agent)
   - Pastry chef: Make dessert (Agent: doc-writer)

3. **Manager monitors progress** (Real-time monitoring)
   - "Prep cook is slow today" (Analytics: bottleneck detected)
   - "Line cook needs more ingredients" (Event: TOOL_USED)

4. **Order complete** (Event: WORKFLOW_COMPLETED)
   - Total time: 18 minutes (Metric recorded)
   - Cost of ingredients: $12 (Cost tracked)

5. **End of night review** (Insight generation)
   - "Prep cook 30% slower than average → Train or hire help"
   - "Dessert uses 50% of ingredients → Consider simpler option"
   - "Peak time 7-9pm → Schedule more staff"

---

## 🎯 Module 2 Success Criteria

You've successfully completed Module 2 if you can answer these questions:

- [ ] What is event-driven architecture? (Message-based async communication)
- [ ] What is an agent? (Autonomous specialized worker)
- [ ] What is a workflow? (Coordinated sequence of agent executions)
- [ ] What is the event bus? (Central message router)
- [ ] What are the three pillars of observability? (Events, Metrics, Insights)
- [ ] Name three components of the tracking system (Monitor, Analytics, Fleet)

---

## Exercise 2

Test your understanding with the interactive exercise:

```bash
python exercises/exercise_02_first_event.py
```

**What you'll do**:
1. Create your first custom event
2. Publish it to the event bus
3. Subscribe to events and handle them
4. See real-time event flow
5. Understand async/await

---

## 📝 Key Takeaways

**Core Concepts**:
1. **Event-Driven Architecture**: Async communication via events
2. **Agents**: Specialized autonomous workers
3. **Workflows**: Coordinated agent sequences
4. **Event Bus**: Central message router (pub/sub pattern)
5. **Observability**: Understanding system behavior through events, metrics, insights

**Why It Matters**:
- ⚡ **Performance**: Parallel execution instead of sequential
- 🔍 **Visibility**: Complete history of what happened
- 🐛 **Debugging**: Easy to trace problems
- 💰 **Cost**: Track and optimize spending
- 📈 **Improvement**: Data-driven optimization

---

## 🚀 Next Steps

Great work! You now understand the foundational concepts.

**Next module**: [Module 3: Event System Deep Dive](./03-event-system.md)

**What you'll learn**:
- Creating different types of events
- Event payload structure
- Publishing and subscribing
- Writing event handlers
- Best practices

**Estimated time**: 45 minutes

---

**Ready to continue?** Head to [Module 3: Event System Deep Dive](./03-event-system.md)!
