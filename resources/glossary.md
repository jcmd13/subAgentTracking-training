# Glossary - SubAgent Tracking System

Technical terms and definitions used throughout the training.

---

## A

**Agent**
An autonomous unit of work that performs a specific task. Examples: config-architect, test-engineer, refactor-agent.

**Agent Lifecycle**
The stages an agent goes through: Invoked → Running → Completed/Failed

**Analytics Engine**
Component that analyzes event data to detect patterns like bottlenecks, failures, and inefficiencies.

**Async/Await**
Python keywords for asynchronous programming. `async def` defines async functions, `await` pauses execution without blocking.

**Auto-Subscribe**
Automatic subscription of observability components to the event bus during initialization.

---

## B

**Bottleneck**
An agent or operation that significantly slows down workflow execution.

**Batch Publishing**
Publishing multiple events at once for improved performance in high-throughput scenarios.

---

## C

**Cost Analysis**
Analysis of token usage and costs across agents and operations.

**Cumulative Statistics**
All-time totals (total events, tokens, costs) tracked since system start.

---

## D

**Dashboard**
Browser-based UI for visualizing events, metrics, and workflows in real-time.

**Dashboard Server**
HTTP server (default port 8080) that serves the dashboard web page.

---

## E

**Event**
A message describing something that happened in the system (agent invoked, tool used, etc.).

**Event Bus**
Central message router that delivers events from publishers to subscribers using the pub/sub pattern.

**Event Filter**
Mechanism to include or exclude specific event types from monitoring streams.

**Event Payload**
Dictionary of data associated with an event (agent names, durations, costs, etc.).

**Event Type**
Category of event (AGENT_INVOKED, TOOL_USED, WORKFLOW_COMPLETED, etc.).

**Event-Driven Architecture**
Design pattern where components communicate by publishing and subscribing to events rather than direct function calls.

---

## F

**Fire-and-Forget**
Publishing pattern where events are sent without waiting for handler completion.

**Fleet Monitor**
Component that tracks all workflows and agents across the entire system.

**Fleet Statistics**
System-wide metrics including total workflows, agents, tokens, and costs.

---

## H

**Handler**
Async function that processes events subscribed to specific event types.

---

## I

**Inefficient Operation**
Pattern where the same operation is repeated excessively (e.g., reading the same file many times).

**Insight**
Actionable recommendation generated from detected patterns and cost analysis.

**Insight Engine**
Component that generates prioritized recommendations from analytics results.

**Insight Priority**
Classification of insights by urgency: CRITICAL, HIGH, MEDIUM, LOW.

---

## M

**Metrics Aggregator**
Component that calculates statistics over rolling time windows (1min, 5min, 15min).

**Metrics Snapshot**
Point-in-time statistics for a specific time window.

---

## O

**Observability**
Ability to understand system behavior by examining events, metrics, and insights.

**Orchestrator**
Component that coordinates multi-agent workflows.

---

## P

**P50 (Median)**
50th percentile - half of values are below this number.

**P95**
95th percentile - 95% of values are below this (represents worst-case for most requests).

**P99**
99th percentile - 99% of values are below this (reveals rare extreme slowdowns).

**Parallelization**
Running multiple agents simultaneously rather than sequentially.

**Pattern**
Detected issue or opportunity in event data (bottleneck, recurring failure, etc.).

**Payload**
See Event Payload.

**Percentile**
Statistical measure showing the value below which a percentage of data falls.

**Publisher**
Component that sends events to the event bus.

**Pub/Sub Pattern**
Publish-subscribe pattern where publishers send messages without knowing who receives them, and subscribers receive messages without knowing who sent them.

---

## R

**Real-Time Monitor**
Component that streams events to connected clients via WebSocket.

**Recurring Failure**
Pattern where an agent fails frequently (high failure rate).

**Rolling Window**
Time-based window that slides forward, keeping only recent data.

---

## S

**Session**
Period of continuous system operation.

**Session ID**
Unique identifier grouping events from the same session.

**Singleton**
Design pattern ensuring only one instance of a class exists (used for event bus, monitors).

**Subscriber**
Component that receives events from the event bus.

---

## T

**Timeline**
Chronological visualization of when agents started and finished in a workflow.

**Trace ID**
Unique identifier linking related events across a workflow.

---

## V

**Virtual Environment (venv)**
Isolated Python environment with its own packages, separate from system Python.

---

## W

**WebSocket**
Protocol for bidirectional real-time communication between server and browser.

**WebSocket Server**
Server component (default port 8765) that streams events to dashboard clients.

**Workflow**
Coordinated sequence of agent executions working toward a common goal.

**Workflow ID**
Unique identifier for a specific workflow instance.

**Workflow Lifecycle**
Stages a workflow goes through: Started → Agents Execute → Completed.

**Window Size**
Duration of a rolling time window (60s, 300s, 900s for 1min, 5min, 15min).

---

## Common Event Types

**WORKFLOW_STARTED**
Published when a workflow begins execution.

**WORKFLOW_COMPLETED**
Published when a workflow finishes successfully.

**AGENT_INVOKED**
Published when an agent is called to perform a task.

**AGENT_COMPLETED**
Published when an agent finishes successfully.

**AGENT_FAILED**
Published when an agent encounters an error.

**TOOL_USED**
Published when an agent uses a tool (Read, Write, Edit, etc.).

**ERROR_OCCURRED**
Published when a system error occurs.

---

## Acronyms

**API** - Application Programming Interface

**HTTP** - Hypertext Transfer Protocol

**I/O** - Input/Output

**JSON** - JavaScript Object Notation

**JSONL** - JSON Lines (one JSON object per line)

**UI** - User Interface

**URL** - Uniform Resource Locator

**WS** - WebSocket

---

For more detailed explanations, refer to the tutorial modules.
