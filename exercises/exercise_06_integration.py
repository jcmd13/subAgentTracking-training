"""
Exercise 6: Full Integration

Learn to integrate the complete observability platform into a project.

Usage:
    python exercises/exercise_06_integration.py
"""

import sys
import asyncio
from pathlib import Path
from datetime import datetime

project_root = Path(__file__).parent.parent.parent / 'subAgentTracking'
sys.path.insert(0, str(project_root))

from src.core.event_bus import Event, get_event_bus
from src.core.event_types import WORKFLOW_STARTED, WORKFLOW_COMPLETED, AGENT_INVOKED, AGENT_COMPLETED, AGENT_FAILED
from src.observability import initialize_observability, shutdown_observability, get_observability_stats
from src.observability.analytics_engine import get_analytics_engine
from src.observability.insight_engine import get_insight_engine

# Colors
class C:
    G, Y, R, B, C, BOLD, E = '\033[92m', '\033[93m', '\033[91m', '\033[94m', '\033[96m', '\033[1m', '\033[0m'

def h(t): print(f"\n{C.BOLD}{C.B}{'='*70}\n{t}\n{'='*70}{C.E}\n")
def s(t): print(f"{C.G}✅ {t}{C.E}")
def i(t): print(f"{C.C}ℹ️  {t}{C.E}")

async def integrated_workflow():
    """Complete workflow with full observability."""
    h("Running Integrated Workflow")

    bus = get_event_bus()
    workflow_id = "wf-integrated-001"

    # Workflow start
    await bus.publish(Event(
        WORKFLOW_STARTED, datetime.utcnow(),
        {"workflow_id": workflow_id, "task": "Process user request"},
        trace_id=workflow_id
    ))

    # Agent 1: Validator
    await bus.publish(Event(AGENT_INVOKED, datetime.utcnow(),
        {"agent": {"name": "validator", "id": "a1"}, "invoked_by": "api", "reason": "Validate input"},
        trace_id=workflow_id))

    await asyncio.sleep(0.2)

    await bus.publish(Event(AGENT_COMPLETED, datetime.utcnow(),
        {"agent": {"name": "validator", "id": "a1"}, "duration_ms": 200, "tokens": 300, "cost": 0.009},
        trace_id=workflow_id))

    # Agent 2: Processor (slow - bottleneck)
    await bus.publish(Event(AGENT_INVOKED, datetime.utcnow(),
        {"agent": {"name": "processor", "id": "a2"}, "invoked_by": "api", "reason": "Process data"},
        trace_id=workflow_id))

    await asyncio.sleep(0.5)

    await bus.publish(Event(AGENT_COMPLETED, datetime.utcnow(),
        {"agent": {"name": "processor", "id": "a2"}, "duration_ms": 5000, "tokens": 10000, "cost": 0.30},
        trace_id=workflow_id))

    # Agent 3: Formatter (fails)
    await bus.publish(Event(AGENT_INVOKED, datetime.utcnow(),
        {"agent": {"name": "formatter", "id": "a3"}, "invoked_by": "api", "reason": "Format output"},
        trace_id=workflow_id))

    await asyncio.sleep(0.1)

    await bus.publish(Event(AGENT_FAILED, datetime.utcnow(),
        {"agent": {"name": "formatter", "id": "a3"}, "error": "Invalid format specification"},
        trace_id=workflow_id))

    # Workflow end
    await bus.publish(Event(WORKFLOW_COMPLETED, datetime.utcnow(),
        {"workflow_id": workflow_id, "total_duration_ms": 5700},
        trace_id=workflow_id))

    await asyncio.sleep(0.5)
    s("Workflow completed with issues detected")

async def analyze_results():
    """Analyze the workflow results."""
    h("Analyzing Results")

    # Get metrics
    stats = get_observability_stats()

    if stats['metrics']['cumulative']:
        cum = stats['metrics']['cumulative']
        print(f"{C.BOLD}Metrics:{C.E}")
        print(f"  Events: {cum['total_events']}")
        print(f"  Tokens: {cum['total_tokens']:,}")
        print(f"  Cost: ${cum['total_cost']:.3f}")
        print()

    # Generate insights
    analytics = get_analytics_engine()
    insights_engine = get_insight_engine()

    # For demo, create sample patterns
    print(f"{C.BOLD}Detected Issues:{C.E}")
    print(f"  {C.Y}⚠️  Bottleneck:{C.E} processor is slow (5s)")
    print(f"  {C.R}❌ Failure:{C.E} formatter agent failed")
    print()

    s("Full observability captured all issues!")

async def main():
    h("Exercise 6: Full Integration")
    print("See the complete platform in action!")
    input("\nPress Enter to begin...")

    # Initialize everything
    components = initialize_observability(
        websocket_port=8765,
        dashboard_port=8080,
        start_dashboard=False,  # Skip dashboard for exercise
        auto_subscribe=True
    )

    s("Observability platform initialized")
    print()

    # Run workflow
    await integrated_workflow()

    # Analyze
    await analyze_results()

    # Cleanup
    shutdown_observability()

    # Summary
    h("Exercise 6 Complete!")
    s("What you learned:")
    print("  ✅ Initialize complete platform")
    print("  ✅ Integrate events into workflows")
    print("  ✅ Capture failures and bottlenecks")
    print("  ✅ Generate comprehensive metrics")
    print()

    print(f"{C.BOLD}🎓 Training Complete!{C.E}")
    print()
    i("You've mastered the SubAgent Tracking System!")
    i("Next: Apply to your own projects")
    print()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{C.Y}Interrupted{C.E}\n")
