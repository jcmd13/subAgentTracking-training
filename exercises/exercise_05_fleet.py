"""
Exercise 5: Fleet Monitoring

Learn to track multi-agent workflows, visualize timelines, and detect bottlenecks.

Usage:
    python exercises/exercise_05_fleet.py
"""

import sys
import asyncio
from pathlib import Path
from datetime import datetime, timedelta

project_root = Path(__file__).parent.parent.parent / 'subAgentTracking'
sys.path.insert(0, str(project_root))

from src.core.event_bus import Event, get_event_bus, reset_event_bus
from src.core.event_types import WORKFLOW_STARTED, WORKFLOW_COMPLETED, AGENT_INVOKED, AGENT_COMPLETED
from src.observability.fleet_monitor import get_fleet_monitor, initialize_fleet_monitor, shutdown_fleet_monitor

# Colors
class C:
    G, Y, R, B, C, BOLD, E = '\033[92m', '\033[93m', '\033[91m', '\033[94m', '\033[96m', '\033[1m', '\033[0m'

def h(t): print(f"\n{C.BOLD}{C.B}{'='*70}\n{t}\n{'='*70}{C.E}\n")
def s(t): print(f"{C.G}✅ {t}{C.E}")
def i(t): print(f"{C.C}ℹ️  {t}{C.E}")

async def simulate_workflows():
    """Simulate sequential and parallel workflows."""
    h("Simulating Two Workflows")
    i("Workflow 1: Sequential (inefficient)")
    i("Workflow 2: Parallel (efficient)")
    print()
    input("Press Enter to simulate...")

    bus = get_event_bus()
    now = datetime.utcnow()

    # Workflow 1: Sequential
    wf1 = "wf-sequential"
    await bus.publish(Event(WORKFLOW_STARTED, now, {"workflow_id": wf1}, trace_id=wf1))

    # Agent 1
    await bus.publish(Event(AGENT_INVOKED, now+timedelta(seconds=1),
        {"agent": {"name": "agent-1", "id": "a1"}}, trace_id=wf1))
    await bus.publish(Event(AGENT_COMPLETED, now+timedelta(seconds=3),
        {"agent": {"name": "agent-1", "id": "a1"}, "duration_ms": 2000, "tokens": 1000, "cost": 0.03}, trace_id=wf1))

    # Agent 2 (sequential - waits for agent 1)
    await bus.publish(Event(AGENT_INVOKED, now+timedelta(seconds=4),
        {"agent": {"name": "agent-2", "id": "a2"}}, trace_id=wf1))
    await bus.publish(Event(AGENT_COMPLETED, now+timedelta(seconds=6),
        {"agent": {"name": "agent-2", "id": "a2"}, "duration_ms": 2000, "tokens": 1000, "cost": 0.03}, trace_id=wf1))

    await bus.publish(Event(WORKFLOW_COMPLETED, now+timedelta(seconds=7),
        {"workflow_id": wf1, "total_duration_ms": 6000}, trace_id=wf1))

    # Workflow 2: Parallel
    wf2 = "wf-parallel"
    await bus.publish(Event(WORKFLOW_STARTED, now+timedelta(seconds=10),
        {"workflow_id": wf2}, trace_id=wf2))

    # Agents 3 and 4 start simultaneously
    await bus.publish(Event(AGENT_INVOKED, now+timedelta(seconds=11),
        {"agent": {"name": "agent-3", "id": "a3"}}, trace_id=wf2))
    await bus.publish(Event(AGENT_INVOKED, now+timedelta(seconds=11),
        {"agent": {"name": "agent-4", "id": "a4"}}, trace_id=wf2))

    # Both complete around same time
    await bus.publish(Event(AGENT_COMPLETED, now+timedelta(seconds=13),
        {"agent": {"name": "agent-3", "id": "a3"}, "duration_ms": 2000, "tokens": 1000, "cost": 0.03}, trace_id=wf2))
    await bus.publish(Event(AGENT_COMPLETED, now+timedelta(seconds=13),
        {"agent": {"name": "agent-4", "id": "a4"}, "duration_ms": 2000, "tokens": 1000, "cost": 0.03}, trace_id=wf2))

    await bus.publish(Event(WORKFLOW_COMPLETED, now+timedelta(seconds=14),
        {"workflow_id": wf2, "total_duration_ms": 3000}, trace_id=wf2))

    await asyncio.sleep(0.5)
    s("Workflows simulated!")

async def analyze_fleet():
    """Analyze fleet statistics and bottlenecks."""
    h("Fleet Analysis")

    fleet = get_fleet_monitor()
    stats = fleet.get_fleet_statistics()

    print(f"{C.BOLD}Fleet Statistics:{C.E}")
    print(f"  Completed workflows: {stats.completed_workflows}")
    print(f"  Total agents run: {stats.total_agents_run}")
    print(f"  Total cost: ${stats.total_cost:.2f}")
    print()

    # Analyze sequential workflow
    wf1 = fleet.get_workflow_state("wf-sequential")
    print(f"{C.BOLD}Workflow 1 (Sequential):{C.E}")
    print(f"  Duration: {wf1.total_duration_ms}ms")
    print(f"  Agents: {len(wf1.agents)}")

    bottlenecks1 = fleet.detect_bottlenecks("wf-sequential", threshold_percent=30.0)
    if bottlenecks1:
        print(f"  {C.Y}Bottlenecks:{C.E}")
        for b in bottlenecks1:
            print(f"    - {b.description}")
    print()

    # Analyze parallel workflow
    wf2 = fleet.get_workflow_state("wf-parallel")
    print(f"{C.BOLD}Workflow 2 (Parallel):{C.E}")
    print(f"  Duration: {wf2.total_duration_ms}ms")
    print(f"  Agents: {len(wf2.agents)}")
    print(f"  {C.G}Time saved: {wf1.total_duration_ms - wf2.total_duration_ms}ms{C.E}")
    print(f"  {C.G}Speedup: {wf1.total_duration_ms / wf2.total_duration_ms:.1f}x faster!{C.E}")
    print()

async def main():
    h("Exercise 5: Fleet Monitoring")
    print("Track workflows and optimize execution!")
    input("\nPress Enter to begin...")

    # Initialize
    reset_event_bus()
    shutdown_fleet_monitor()
    initialize_fleet_monitor(auto_subscribe=True)

    # Simulate
    await simulate_workflows()

    # Analyze
    await analyze_fleet()

    # Summary
    h("Exercise 5 Complete!")
    s("What you learned:")
    print("  ✅ Track workflow lifecycles")
    print("  ✅ Detect bottlenecks")
    print("  ✅ Compare sequential vs parallel execution")
    print("  ✅ Calculate workflow efficiency")
    print()
    i("Next: Module 7 - Full Integration")
    print()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{C.Y}Interrupted{C.E}\n")
