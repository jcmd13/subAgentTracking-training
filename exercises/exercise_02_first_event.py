"""
Exercise 2: Creating Your First Event

This interactive script teaches you how to create, publish, and subscribe
to events using the SubAgent Tracking System.

Learning Objectives:
- Create Event objects with different payloads
- Publish events to the event bus
- Subscribe to event types
- Write event handler functions
- Understand async/await pattern

Usage:
    python exercises/exercise_02_first_event.py
"""

import sys
import asyncio
from pathlib import Path
from datetime import datetime, timedelta
from typing import List

# Add parent directory to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.core.event_bus import Event, get_event_bus, reset_event_bus
from src.core.event_types import (
    AGENT_INVOKED, AGENT_COMPLETED, TOOL_USED,
    WORKFLOW_STARTED, WORKFLOW_COMPLETED
)


# ============================================================================
# ANSI Color Codes
# ============================================================================

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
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


def print_code(code, language="python"):
    print(f"{Colors.YELLOW}{code}{Colors.END}")


# ============================================================================
# Event Collector (for verification)
# ============================================================================

class EventCollector:
    """Collects events for verification purposes."""

    def __init__(self):
        self.events: List[Event] = []

    async def handle_event(self, event: Event):
        """Handle incoming event."""
        self.events.append(event)

    def get_events_by_type(self, event_type: str) -> List[Event]:
        """Get events filtered by type."""
        return [e for e in self.events if e.event_type == event_type]

    def clear(self):
        """Clear collected events."""
        self.events.clear()


# ============================================================================
# Section 1: Creating Events
# ============================================================================

async def section_1_creating_events():
    """Learn how to create Event objects."""
    print_header("Section 1: Creating Events")

    print("An Event is a message that describes something that happened.")
    print("Every event has:")
    print("  - event_type: What kind of event (e.g., 'AGENT_INVOKED')")
    print("  - timestamp: When it happened")
    print("  - payload: Data about the event (dictionary)")
    print()

    print_info("Let's create your first event!")
    print()
    input("Press Enter to see the code...")

    # Show code
    print_code("""
# Create an event
event = Event(
    event_type="CUSTOM_EVENT",
    timestamp=datetime.utcnow(),
    payload={
        "message": "Hello from my first event!",
        "user": "student",
        "exercise": "exercise_02"
    }
)
    """)

    print()
    input("Press Enter to run this code...")

    # Create the event
    event = Event(
        event_type="CUSTOM_EVENT",
        timestamp=datetime.utcnow(),
        payload={
            "message": "Hello from my first event!",
            "user": "student",
            "exercise": "exercise_02"
        }
    )

    # Display event
    print()
    print_success("Event created!")
    print(f"  Type: {event.event_type}")
    print(f"  Timestamp: {event.timestamp}")
    print(f"  Payload: {event.payload}")
    print()

    print_info("Events can have any data in the payload (dictionary).")
    print_info("Use meaningful keys and values to describe what happened.")
    print()


# ============================================================================
# Section 2: Publishing Events
# ============================================================================

async def section_2_publishing_events():
    """Learn how to publish events to the event bus."""
    print_header("Section 2: Publishing Events to the Event Bus")

    print("The Event Bus is like a message delivery service.")
    print("When you 'publish' an event, the bus delivers it to all subscribers.")
    print()

    print_info("Let's get the event bus and publish an event!")
    print()
    input("Press Enter to see the code...")

    print_code("""
# Get the event bus (global singleton)
bus = get_event_bus()

# Create an event
event = Event(
    event_type="WORKFLOW_STARTED",
    timestamp=datetime.utcnow(),
    payload={
        "workflow_id": "wf-learning-001",
        "task": "Learn event system"
    }
)

# Publish to the bus (async operation)
await bus.publish(event)
    """)

    print()
    input("Press Enter to run this code...")

    # Execute
    bus = get_event_bus()

    event = Event(
        event_type="WORKFLOW_STARTED",
        timestamp=datetime.utcnow(),
        payload={
            "workflow_id": "wf-learning-001",
            "task": "Learn event system"
        }
    )

    await bus.publish(event)

    print()
    print_success("Event published successfully!")
    print()
    print_info("The event bus has now sent this event to all subscribers.")
    print_info("(We'll create subscribers in the next section)")
    print()


# ============================================================================
# Section 3: Subscribing to Events
# ============================================================================

async def section_3_subscribing_to_events():
    """Learn how to subscribe to events and handle them."""
    print_header("Section 3: Subscribing to Events")

    print("To receive events, you need to 'subscribe' to event types.")
    print("When an event of that type is published, your handler function runs.")
    print()

    print_info("Let's create a simple event handler!")
    print()
    input("Press Enter to see the code...")

    print_code("""
# Define handler function
async def my_event_handler(event: Event):
    print(f"Received event: {event.event_type}")
    print(f"Payload: {event.payload}")

# Subscribe to AGENT_INVOKED events
bus = get_event_bus()
bus.subscribe(AGENT_INVOKED, my_event_handler)
    """)

    print()
    input("Press Enter to run this code...")

    # Create handler
    events_received = []

    async def my_event_handler(event: Event):
        events_received.append(event)
        print(f"  📨 Handler received: {event.event_type}")
        print(f"     Agent: {event.payload.get('agent', {}).get('name', 'unknown')}")

    # Subscribe
    bus = get_event_bus()
    bus.subscribe(AGENT_INVOKED, my_event_handler)

    print()
    print_success("Subscribed to AGENT_INVOKED events!")
    print()

    # Now publish an event to trigger the handler
    print_info("Now let's publish an AGENT_INVOKED event to see the handler in action...")
    print()
    input("Press Enter to publish event...")

    event = Event(
        event_type=AGENT_INVOKED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "test-engineer", "id": "agent-1"},
            "invoked_by": "orchestrator",
            "reason": "Run test suite"
        }
    )

    await bus.publish(event)

    # Give handlers time to run
    await asyncio.sleep(0.1)

    print()
    print_success(f"Handler was called! Received {len(events_received)} event(s)")
    print()
    print_info("This is the pub/sub pattern: Publisher doesn't know about subscribers!")
    print()


# ============================================================================
# Section 4: Multiple Subscribers
# ============================================================================

async def section_4_multiple_subscribers():
    """Learn that multiple handlers can subscribe to the same event type."""
    print_header("Section 4: Multiple Subscribers")

    print("Multiple handlers can subscribe to the same event type.")
    print("When an event is published, ALL subscribers receive it!")
    print()

    print_info("Let's create 3 handlers and see them all receive the same event...")
    print()
    input("Press Enter to continue...")

    # Create tracking lists
    handler1_events = []
    handler2_events = []
    handler3_events = []

    # Define handlers
    async def handler1(event: Event):
        handler1_events.append(event)
        print(f"  {Colors.GREEN}[Handler 1]{Colors.END} Logger: Logged event {event.event_type}")

    async def handler2(event: Event):
        handler2_events.append(event)
        print(f"  {Colors.YELLOW}[Handler 2]{Colors.END} Monitor: Streaming to dashboard")

    async def handler3(event: Event):
        handler3_events.append(event)
        print(f"  {Colors.CYAN}[Handler 3]{Colors.END} Analytics: Updating metrics")

    # Subscribe all handlers
    bus = get_event_bus()
    bus.subscribe(AGENT_COMPLETED, handler1)
    bus.subscribe(AGENT_COMPLETED, handler2)
    bus.subscribe(AGENT_COMPLETED, handler3)

    print_success("3 handlers subscribed to AGENT_COMPLETED")
    print()

    # Publish event
    print_info("Publishing AGENT_COMPLETED event...")
    print()

    event = Event(
        event_type=AGENT_COMPLETED,
        timestamp=datetime.utcnow(),
        payload={
            "agent": {"name": "doc-writer", "id": "agent-2"},
            "duration_ms": 3500,
            "tokens": 5000,
            "cost": 0.15
        }
    )

    await bus.publish(event)
    await asyncio.sleep(0.1)

    print()
    print_success("All 3 handlers received the event!")
    print(f"  Handler 1 received: {len(handler1_events)} events")
    print(f"  Handler 2 received: {len(handler2_events)} events")
    print(f"  Handler 3 received: {len(handler3_events)} events")
    print()

    print_info("This is how the observability platform works:")
    print_info("  - Real-time monitor streams events")
    print_info("  - Metrics aggregator collects statistics")
    print_info("  - Analytics engine detects patterns")
    print_info("  - All subscribe to the same events!")
    print()


# ============================================================================
# Section 5: Event Types and Payloads
# ============================================================================

async def section_5_event_types_and_payloads():
    """Learn about different event types and their payloads."""
    print_header("Section 5: Event Types and Payload Structure")

    print("The SubAgent Tracking System defines standard event types.")
    print("Each type has an expected payload structure.")
    print()

    event_examples = [
        {
            "name": "WORKFLOW_STARTED",
            "description": "A workflow begins",
            "payload": {
                "workflow_id": "wf-001",
                "task": "Implement feature X"
            }
        },
        {
            "name": "AGENT_INVOKED",
            "description": "An agent is invoked",
            "payload": {
                "agent": {"name": "refactor-agent", "id": "agent-1"},
                "invoked_by": "orchestrator",
                "reason": "Refactor module"
            }
        },
        {
            "name": "TOOL_USED",
            "description": "An agent uses a tool",
            "payload": {
                "agent": {"name": "config-architect", "id": "agent-2"},
                "tool": "Write",
                "details": {"file": "config.py", "lines": 42}
            }
        },
        {
            "name": "AGENT_COMPLETED",
            "description": "An agent completes successfully",
            "payload": {
                "agent": {"name": "test-engineer", "id": "agent-3"},
                "duration_ms": 2500,
                "tokens": 3000,
                "cost": 0.09
            }
        },
        {
            "name": "WORKFLOW_COMPLETED",
            "description": "A workflow finishes",
            "payload": {
                "workflow_id": "wf-001",
                "total_duration_ms": 45000,
                "total_cost": 1.20
            }
        }
    ]

    print("Standard Event Types:")
    print()

    for i, example in enumerate(event_examples, 1):
        print(f"{i}. {Colors.BOLD}{example['name']}{Colors.END}")
        print(f"   Description: {example['description']}")
        print(f"   Payload: {example['payload']}")
        print()

    input("Press Enter to see a complete workflow example...")

    # Simulate complete workflow
    print()
    print_header("Complete Workflow Event Sequence")
    print()

    bus = get_event_bus()
    reset_event_bus()  # Clean slate
    bus = get_event_bus()

    # Collector
    collector = EventCollector()
    bus.subscribe("*", collector.handle_event)  # Subscribe to all events

    workflow_id = "wf-demo-001"
    now = datetime.utcnow()

    events_to_publish = [
        Event(
            event_type=WORKFLOW_STARTED,
            timestamp=now,
            payload={"workflow_id": workflow_id, "task": "Build auth feature"}
        ),
        Event(
            event_type=AGENT_INVOKED,
            timestamp=now + timedelta(seconds=1),
            payload={
                "agent": {"name": "config-architect", "id": "agent-1"},
                "invoked_by": "orchestrator",
                "reason": "Configure auth system"
            }
        ),
        Event(
            event_type=TOOL_USED,
            timestamp=now + timedelta(seconds=2),
            payload={
                "agent": {"name": "config-architect", "id": "agent-1"},
                "tool": "Write",
                "details": {"file": "auth_config.py"}
            }
        ),
        Event(
            event_type=AGENT_COMPLETED,
            timestamp=now + timedelta(seconds=4),
            payload={
                "agent": {"name": "config-architect", "id": "agent-1"},
                "duration_ms": 3000,
                "tokens": 2000,
                "cost": 0.06
            }
        ),
        Event(
            event_type=AGENT_INVOKED,
            timestamp=now + timedelta(seconds=5),
            payload={
                "agent": {"name": "test-engineer", "id": "agent-2"},
                "invoked_by": "orchestrator",
                "reason": "Test auth system"
            }
        ),
        Event(
            event_type=AGENT_COMPLETED,
            timestamp=now + timedelta(seconds=8),
            payload={
                "agent": {"name": "test-engineer", "id": "agent-2"},
                "duration_ms": 3000,
                "tokens": 2500,
                "cost": 0.075
            }
        ),
        Event(
            event_type=WORKFLOW_COMPLETED,
            timestamp=now + timedelta(seconds=9),
            payload={
                "workflow_id": workflow_id,
                "total_duration_ms": 8000,
                "total_cost": 0.135
            }
        )
    ]

    for i, event in enumerate(events_to_publish, 1):
        print(f"{i}. {Colors.BOLD}{event.event_type}{Colors.END}")
        print(f"   {event.payload}")
        await bus.publish(event)
        await asyncio.sleep(0.05)

    print()
    print_success(f"Published {len(events_to_publish)} events in workflow sequence!")
    print_success(f"Collector received {len(collector.events)} events")
    print()


# ============================================================================
# Section 6: Async/Await Explained
# ============================================================================

async def section_6_async_await():
    """Explain async/await pattern."""
    print_header("Section 6: Understanding Async/Await")

    print("You've been using 'async' and 'await' throughout this exercise.")
    print("Let's understand what they mean!")
    print()

    print(f"{Colors.BOLD}Synchronous (Traditional):{Colors.END}")
    print_code("""
def process_task():
    result1 = do_step_1()  # Wait here (blocking)
    result2 = do_step_2()  # Wait here (blocking)
    return combine(result1, result2)
    """)

    print()
    print("Total time: T1 + T2 (sequential)")
    print()

    print(f"{Colors.BOLD}Asynchronous (Async/Await):{Colors.END}")
    print_code("""
async def process_task():
    # Start both at the same time
    task1 = asyncio.create_task(do_step_1_async())
    task2 = asyncio.create_task(do_step_2_async())

    # Wait for both to finish
    result1 = await task1
    result2 = await task2

    return combine(result1, result2)
    """)

    print()
    print("Total time: max(T1, T2) (parallel)")
    print()

    print_info("Key concepts:")
    print("  - 'async def': Defines an asynchronous function")
    print("  - 'await': Waits for async operation without blocking")
    print("  - 'asyncio.run()': Runs async function from sync code")
    print()

    print_info("Why it matters for event system:")
    print("  - Publishing events is async (non-blocking)")
    print("  - Handlers can process events concurrently")
    print("  - Better performance for I/O operations")
    print()


# ============================================================================
# Final Quiz
# ============================================================================

async def final_quiz():
    """Test understanding with quiz."""
    print_header("Knowledge Check")

    questions = [
        {
            "q": "What are the 3 required fields of an Event?",
            "a": "event_type, timestamp, payload"
        },
        {
            "q": "What method publishes an event to the bus?",
            "a": "await bus.publish(event)"
        },
        {
            "q": "What method subscribes to events?",
            "a": "bus.subscribe(event_type, handler)"
        },
        {
            "q": "Can multiple handlers subscribe to the same event type?",
            "a": "Yes"
        },
        {
            "q": "What keyword makes a function asynchronous?",
            "a": "async"
        }
    ]

    print("Answer these questions to check your understanding:")
    print()

    for i, item in enumerate(questions, 1):
        print(f"{i}. {item['q']}")
        answer = input("   Your answer: ").strip()

        if answer.lower() in item['a'].lower():
            print_success("Correct!")
        else:
            print(f"  {Colors.YELLOW}Suggested answer: {item['a']}{Colors.END}")
        print()

    print_success("Quiz complete!")
    print()


# ============================================================================
# Main Exercise Flow
# ============================================================================

async def main():
    """Run the complete exercise."""
    print_header("Exercise 2: Creating Your First Event")
    print("Learn how to create, publish, and subscribe to events!")
    print()
    input("Press Enter to begin...")

    await section_1_creating_events()
    await section_2_publishing_events()
    await section_3_subscribing_to_events()
    await section_4_multiple_subscribers()
    await section_5_event_types_and_payloads()
    await section_6_async_await()
    await final_quiz()

    # Final summary
    print_header("Exercise 2 Complete!")

    print_success("What you learned:")
    print("  ✅ Created Event objects with payloads")
    print("  ✅ Published events to the event bus")
    print("  ✅ Subscribed handlers to event types")
    print("  ✅ Saw multiple handlers receive same event")
    print("  ✅ Explored standard event types")
    print("  ✅ Understood async/await pattern")
    print()

    print_info("Next Steps:")
    print("  📖 Module 3: Event System Deep Dive")
    print("     - Advanced event patterns")
    print("     - Error handling")
    print("     - Best practices")
    print()
    print("  Start: tutorials/03-event-system.md")
    print()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n")
        print(f"{Colors.YELLOW}Exercise interrupted{Colors.END}")
        print()
    except Exception as e:
        print("\n")
        print(f"{Colors.RED}Error: {e}{Colors.END}")
        raise
