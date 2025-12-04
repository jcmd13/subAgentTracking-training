"""
Exercise 3: Real-Time Monitoring

This interactive script teaches you how to set up and use the real-time
monitoring system with WebSocket server and dashboard.

Learning Objectives:
- Initialize the observability platform
- Start and stop WebSocket server
- Simulate workflows and watch in real-time
- Query metrics from different time windows
- Understand percentile statistics

Usage:
    python exercises/exercise_03_monitoring.py
"""

import sys
import asyncio
from pathlib import Path
from datetime import datetime, timedelta

# Add parent directory to path
project_root = Path(__file__).parent.parent.parent / 'subAgentTracking'
sys.path.insert(0, str(project_root))

from src.core.event_bus import Event, get_event_bus, reset_event_bus
from src.core.event_types import (
    WORKFLOW_STARTED, WORKFLOW_COMPLETED,
    AGENT_INVOKED, AGENT_COMPLETED, TOOL_USED
)
from src.observability import (
    initialize_observability,
    shutdown_observability,
    get_observability_stats
)
from src.observability.metrics_aggregator import WindowSize


# ============================================================================
# Colors
# ============================================================================

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}\n")


def print_success(text):
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")


def print_info(text):
    print(f"{Colors.CYAN}ℹ️  {text}{Colors.END}")


def print_warning(text):
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")


def print_code(code):
    print(f"{Colors.YELLOW}{code}{Colors.END}")


# ============================================================================
# Section 1: Initialize Observability Platform
# ============================================================================

async def section_1_initialize():
    """Learn to initialize the observability platform."""
    print_header("Section 1: Initializing the Observability Platform")

    print("The observability platform consists of:")
    print("  1. Real-time Monitor (WebSocket server)")
    print("  2. Metrics Aggregator (rolling windows)")
    print("  3. Dashboard Server (HTTP server)")
    print()

    print_info("Let's initialize all components!")
    print()
    input("Press Enter to see the code...")

    print_code("""
from src.observability import initialize_observability

components = initialize_observability(
    websocket_port=8765,      # WebSocket server port
    dashboard_port=8080,      # Dashboard HTTP port
    start_dashboard=True,     # Auto-start dashboard
    auto_subscribe=True       # Auto-subscribe to events
)

# Components created:
# - components['monitor'] = RealTimeMonitor
# - components['aggregator'] = MetricsAggregator
# - components['dashboard'] = DashboardServer
    """)

    print()
    input("Press Enter to run initialization...")

    # Initialize
    reset_event_bus()  # Clean slate
    components = initialize_observability(
        websocket_port=8765,
        dashboard_port=8080,
        start_dashboard=True,
        auto_subscribe=True
    )

    print()
    print_success("Observability platform initialized!")
    print(f"  ✓ Real-time monitor ready")
    print(f"  ✓ Metrics aggregator ready")
    print(f"  ✓ Dashboard server ready")
    print()

    return components


# ============================================================================
# Section 2: Start WebSocket Server
# ============================================================================

async def section_2_start_websocket(components):
    """Learn to start the WebSocket server."""
    print_header("Section 2: Starting WebSocket Server")

    print("The WebSocket server streams events in real-time to connected clients.")
    print()

    print_info("Starting server...")
    print()
    input("Press Enter to start...")

    print_code("""
monitor = components['monitor']
await monitor.start()

# Server is now running on ws://localhost:8765
# Dashboard can connect and receive live events
    """)

    print()

    # Start server
    monitor = components['monitor']
    await monitor.start()

    print_success("WebSocket server started!")
    print(f"  URL: ws://localhost:8765")
    print(f"  Dashboard: http://localhost:8080")
    print()

    print_info("In a real scenario, you'd open http://localhost:8080 in your browser")
    print_info("to see the dashboard with live event streaming.")
    print()

    return monitor


# ============================================================================
# Section 3: Simulate Workflow
# ============================================================================

async def section_3_simulate_workflow():
    """Simulate a workflow and watch events flow."""
    print_header("Section 3: Simulating a Workflow")

    print("Let's simulate a multi-agent workflow and watch the events flow!")
    print()
    input("Press Enter to start simulation...")

    bus = get_event_bus()
    workflow_id = "wf-exercise-001"

    events_published = 0

    # Workflow started
    print(f"\n{Colors.CYAN}Publishing: WORKFLOW_STARTED{Colors.END}")
    await bus.publish(Event(
        event_type=WORKFLOW_STARTED,
        timestamp=datetime.utcnow(),
        payload={"workflow_id": workflow_id, "task": "Process user request"},
        trace_id=workflow_id
    ))
    events_published += 1
    await asyncio.sleep(0.3)

    # Agent 1: Validator
    print(f"{Colors.CYAN}Publishing: AGENT_INVOKED (validator){Colors.END}")
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "validator", "id": "agent-1"},
            "invoked_by": "orchestrator",
            "reason": "Validate input"
        },
        trace_id=workflow_id
    ))
    events_published += 1
    await asyncio.sleep(0.2)

    print(f"{Colors.CYAN}Publishing: TOOL_USED (Read){Colors.END}")
    await bus.publish(Event(
        event_type=TOOL_USED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "validator", "id": "agent-1"},
            "tool": "Read",
            "details": {"file": "schema.json"}
        },
        trace_id=workflow_id
    ))
    events_published += 1
    await asyncio.sleep(0.2)

    print(f"{Colors.CYAN}Publishing: AGENT_COMPLETED (validator){Colors.END}")
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "validator", "id": "agent-1"},
            "duration_ms": 400,
            "tokens": 500,
            "cost": 0.015
        },
        trace_id=workflow_id
    ))
    events_published += 1
    await asyncio.sleep(0.3)

    # Agent 2: Processor (parallel with agent 3)
    print(f"{Colors.CYAN}Publishing: AGENT_INVOKED (processor){Colors.END}")
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "processor", "id": "agent-2"},
            "invoked_by": "orchestrator",
            "reason": "Process data"
        },
        trace_id=workflow_id
    ))
    events_published += 1

    # Agent 3: Logger (parallel with agent 2)
    print(f"{Colors.CYAN}Publishing: AGENT_INVOKED (logger){Colors.END}")
    await bus.publish(Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "logger", "id": "agent-3"},
            "invoked_by": "orchestrator",
            "reason": "Log request"
        },
        trace_id=workflow_id
    ))
    events_published += 1
    await asyncio.sleep(0.5)

    # Both complete
    print(f"{Colors.CYAN}Publishing: AGENT_COMPLETED (processor){Colors.END}")
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "processor", "id": "agent-2"},
            "duration_ms": 500,
            "tokens": 1000,
            "cost": 0.03
        },
        trace_id=workflow_id
    ))
    events_published += 1

    print(f"{Colors.CYAN}Publishing: AGENT_COMPLETED (logger){Colors.END}")
    await bus.publish(Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "logger", "id": "agent-3"},
            "duration_ms": 500,
            "tokens": 200,
            "cost": 0.006
        },
        trace_id=workflow_id
    ))
    events_published += 1
    await asyncio.sleep(0.3)

    # Workflow completed
    print(f"{Colors.CYAN}Publishing: WORKFLOW_COMPLETED{Colors.END}")
    await bus.publish(Event(
        event_type=WORKFLOW_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={"workflow_id": workflow_id, "total_duration_ms": 1900},
        trace_id=workflow_id
    ))
    events_published += 1

    # Let events process
    await asyncio.sleep(0.5)

    print()
    print_success(f"Workflow simulation complete! Published {events_published} events")
    print()


# ============================================================================
# Section 4: Query Metrics
# ============================================================================

async def section_4_query_metrics():
    """Learn to query metrics from different time windows."""
    print_header("Section 4: Querying Metrics")

    print("The metrics aggregator calculates statistics over time windows:")
    print("  - 1-minute window: Last 60 seconds")
    print("  - 5-minute window: Last 5 minutes")
    print("  - 15-minute window: Last 15 minutes")
    print()

    print_info("Let's query the metrics!")
    print()
    input("Press Enter to query...")

    stats = get_observability_stats()

    print_code("""
from src.observability import get_observability_stats

stats = get_observability_stats()

# Access cumulative stats
cumulative = stats['metrics']['cumulative']

# Access window stats
one_min = stats['metrics']['windows']['60']
    """)

    print()

    if stats['metrics']['cumulative']:
        cumulative = stats['metrics']['cumulative']
        print(f"{Colors.BOLD}Cumulative Statistics (All Time):{Colors.END}")
        print(f"  Total events: {cumulative['total_events']}")
        print(f"  Total tokens: {cumulative['total_tokens']:,}")
        print(f"  Total cost: ${cumulative['total_cost']:.3f}")
        print()

    if '60' in stats['metrics']['windows']:
        window_1m = stats['metrics']['windows']['60']
        print(f"{Colors.BOLD}1-Minute Window:{Colors.END}")
        print(f"  Events: {window_1m['total_events']}")
        print(f"  Events/sec: {window_1m['events_per_second']:.2f}")
        print(f"  Agents active: {window_1m['agents_active']}")
        print(f"  Agents completed: {window_1m['agents_completed']}")
        if window_1m['avg_agent_duration_ms'] > 0:
            print(f"  Avg duration: {window_1m['avg_agent_duration_ms']:.0f}ms")
        print()

    print_success("Metrics queried successfully!")
    print()


# ============================================================================
# Section 5: Understanding Percentiles
# ============================================================================

async def section_5_percentiles():
    """Learn about percentile statistics."""
    print_header("Section 5: Understanding Percentiles")

    print("Percentiles show the distribution of values:")
    print()
    print("  P50 (median): 50% of values are below this")
    print("  P95: 95% of values are below this")
    print("  P99: 99% of values are below this")
    print()

    print("Example agent durations: [1s, 1s, 2s, 2s, 2s, 3s, 3s, 4s, 8s, 10s]")
    print()
    print(f"  {Colors.BOLD}Average: 3.6s{Colors.END} (misleading - skewed by 10s outlier)")
    print(f"  {Colors.BOLD}P50: 2s{Colors.END} (half finish in 2s or less)")
    print(f"  {Colors.BOLD}P95: 10s{Colors.END} (95% finish in 10s or less)")
    print(f"  {Colors.BOLD}P99: 10s{Colors.END} (99% finish in 10s or less)")
    print()

    print_info("Why percentiles matter:")
    print("  - Average can be misleading (skewed by outliers)")
    print("  - P95 shows worst-case for most requests")
    print("  - P99 reveals rare extreme slowdowns")
    print()

    stats = get_observability_stats()

    if '60' in stats['metrics']['windows']:
        window_1m = stats['metrics']['windows']['60']
        if window_1m['p95_agent_duration_ms'] > 0:
            print(f"{Colors.BOLD}Your Workflow Percentiles:{Colors.END}")
            print(f"  P50: {window_1m['p50_agent_duration_ms']:.0f}ms")
            print(f"  P95: {window_1m['p95_agent_duration_ms']:.0f}ms")
            print(f"  P99: {window_1m['p99_agent_duration_ms']:.0f}ms")
            print()


# ============================================================================
# Section 6: Cleanup
# ============================================================================

async def section_6_cleanup(monitor):
    """Learn to properly shutdown the observability platform."""
    print_header("Section 6: Cleanup and Shutdown")

    print("Always cleanup when done to release resources!")
    print()
    input("Press Enter to shutdown...")

    print_code("""
# Stop WebSocket server
await monitor.stop()

# Shutdown all components
shutdown_observability()
    """)

    print()

    # Shutdown
    await monitor.stop()
    shutdown_observability()

    print_success("Observability platform shutdown complete!")
    print()


# ============================================================================
# Knowledge Check
# ============================================================================

async def knowledge_check():
    """Test understanding."""
    print_header("Knowledge Check")

    questions = [
        {
            "q": "What are the three main components of the observability platform?",
            "a": "Real-time Monitor, Metrics Aggregator, Dashboard Server"
        },
        {
            "q": "What protocol does the monitor use for real-time streaming?",
            "a": "WebSocket"
        },
        {
            "q": "What are the three time windows for metrics?",
            "a": "1-minute, 5-minute, 15-minute"
        },
        {
            "q": "What does P95 percentile tell you?",
            "a": "95% of values are below this (worst-case for most requests)"
        },
        {
            "q": "Why is P95 more useful than average?",
            "a": "Average can be skewed by outliers"
        }
    ]

    print("Answer these questions:")
    print()

    for i, item in enumerate(questions, 1):
        print(f"{i}. {item['q']}")
        answer = input("   Your answer: ").strip()
        print(f"   {Colors.CYAN}Suggested: {item['a']}{Colors.END}")
        print()

    print_success("Quiz complete!")
    print()


# ============================================================================
# Main Exercise
# ============================================================================

async def main():
    """Run complete exercise."""
    print_header("Exercise 3: Real-Time Monitoring")
    print("Learn to monitor multi-agent workflows in real-time!")
    print()
    input("Press Enter to begin...")

    try:
        # Initialize
        components = await section_1_initialize()

        # Start WebSocket
        monitor = await section_2_start_websocket(components)

        # Simulate workflow
        await section_3_simulate_workflow()

        # Query metrics
        await section_4_query_metrics()

        # Understand percentiles
        await section_5_percentiles()

        # Knowledge check
        await knowledge_check()

        # Cleanup
        await section_6_cleanup(monitor)

        # Summary
        print_header("Exercise 3 Complete!")
        print_success("What you learned:")
        print("  ✅ Initialize the observability platform")
        print("  ✅ Start and stop WebSocket server")
        print("  ✅ Simulate workflows with events")
        print("  ✅ Query metrics from time windows")
        print("  ✅ Understand percentile statistics")
        print()

        print_info("Next Steps:")
        print("  📖 Module 5: Analytics & Insights")
        print("  💻 Exercise 4: Run analytics and generate insights")
        print()

    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}")
        raise


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Exercise interrupted{Colors.END}\n")
    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}\n")
        raise
