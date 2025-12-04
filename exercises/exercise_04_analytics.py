"""
Exercise 4: Analytics and Insights

This interactive script teaches you how to run analytics, detect patterns,
analyze costs, and generate actionable insights.

Learning Objectives:
- Run analytics on event data
- Detect different pattern types
- Analyze costs and projections
- Generate insights from patterns
- Create insight reports

Usage:
    python exercises/exercise_04_analytics.py
"""

import sys
import asyncio
from pathlib import Path
from datetime import datetime, timedelta

# Add parent directory to path
project_root = Path(__file__).parent.parent.parent / 'subAgentTracking'
sys.path.insert(0, str(project_root))

from src.core.event_bus import Event
from src.core.event_types import AGENT_INVOKED, AGENT_COMPLETED, AGENT_FAILED, TOOL_USED
from src.observability.analytics_engine import get_analytics_engine, reset_analytics_engine
from src.observability.insight_engine import get_insight_engine, reset_insight_engine


# ============================================================================
# Colors
# ============================================================================

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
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


def print_error(text):
    print(f"{Colors.RED}❌ {text}{Colors.END}")


# ============================================================================
# Section 1: Create Sample Event Data
# ============================================================================

def section_1_create_sample_data():
    """Create sample event data with various issues."""
    print_header("Section 1: Creating Sample Event Data")

    print("Let's create sample events that demonstrate common issues:")
    print("  - Bottleneck (very slow agent)")
    print("  - Recurring failures (agent that fails often)")
    print("  - High costs (expensive agent)")
    print("  - Inefficient operations (repeated file reads)")
    print()
    input("Press Enter to create sample data...")

    events = []
    now = datetime.utcnow()

    # Create baseline (fast agents)
    for i in range(3):
        events.append(Event(
            event_type=AGENT_INVOKED,
            timestamp=now + timedelta(seconds=i*3),
            payload={"agent": {"name": "fast-agent", "id": f"fast-{i}"}}
        ))
        events.append(Event(
            event_type=AGENT_COMPLETED,
            timestamp=now + timedelta(seconds=i*3+2),
            payload={
                "agent": {"name": "fast-agent", "id": f"fast-{i}"},
                "duration_ms": 2000,
                "tokens": 1000,
                "cost": 0.03
            }
        ))

    # Bottleneck agent (very slow)
    print(f"{Colors.YELLOW}Adding bottleneck agent (15 seconds){Colors.END}")
    events.append(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=10),
        payload={"agent": {"name": "slow-refactor", "id": "slow-1"}}
    ))
    events.append(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=25),
        payload={
            "agent": {"name": "slow-refactor", "id": "slow-1"},
            "duration_ms": 15000,  # 15 seconds!
            "tokens": 10000,
            "cost": 0.30
        }
    ))

    # Failing agent (3 failures out of 5 attempts)
    print(f"{Colors.RED}Adding failing agent (60% failure rate){Colors.END}")
    for i in range(5):
        events.append(Event(
            event_type=AGENT_INVOKED,
            timestamp=now + timedelta(seconds=26+i*2),
            payload={"agent": {"name": "flaky-tester", "id": f"flaky-{i}"}}
        ))
        if i < 3:  # Fail 3 times
            events.append(Event(
                event_type=AGENT_FAILED,
                timestamp=now + timedelta(seconds=27+i*2),
                payload={
                    "agent": {"name": "flaky-tester", "id": f"flaky-{i}"},
                    "error": "Tests failed unexpectedly"
                }
            ))
        else:  # Succeed 2 times
            events.append(Event(
                event_type=AGENT_COMPLETED,
                timestamp=now + timedelta(seconds=27+i*2),
                payload={
                    "agent": {"name": "flaky-tester", "id": f"flaky-{i}"},
                    "duration_ms": 2000,
                    "tokens": 1500,
                    "cost": 0.045
                }
            ))

    # Expensive agent
    print(f"{Colors.MAGENTA}Adding expensive agent (high token usage){Colors.END}")
    events.append(Event(
        event_type=AGENT_INVOKED,
        timestamp=now + timedelta(seconds=40),
        payload={"agent": {"name": "doc-writer", "id": "doc-1"}}
    ))
    events.append(Event(
        event_type=AGENT_COMPLETED,
        timestamp=now + timedelta(seconds=43),
        payload={
            "agent": {"name": "doc-writer", "id": "doc-1"},
            "duration_ms": 3000,
            "tokens": 50000,  # Very high!
            "cost": 1.50
        }
    ))

    # Inefficient operations (same file read 10 times)
    print(f"{Colors.YELLOW}Adding inefficient operations (10 repeated reads){Colors.END}")
    for i in range(10):
        events.append(Event(
            event_type=TOOL_USED,
            timestamp=now + timedelta(seconds=44+i),
            payload={
                "agent": {"name": "config-reader", "id": f"reader-{i}"},
                "tool": "Read",
                "details": {"file": "config.json"}  # Same file!
            }
        ))

    print()
    print_success(f"Created {len(events)} sample events with various issues")
    print()

    return events


# ============================================================================
# Section 2: Run Analytics
# ============================================================================

def section_2_run_analytics(events):
    """Run analytics to detect patterns."""
    print_header("Section 2: Running Analytics")

    print("The analytics engine detects patterns like:")
    print("  - Bottlenecks (slow agents)")
    print("  - Recurring failures (unreliable agents)")
    print("  - Inefficient operations (repeated work)")
    print()
    input("Press Enter to run analytics...")

    # Reset and get engine
    reset_analytics_engine()
    analytics_engine = get_analytics_engine()

    # Analyze events
    patterns = analytics_engine.analyze_events(events)

    print()
    print_success(f"Detected {len(patterns)} patterns:")
    print()

    for i, pattern in enumerate(patterns, 1):
        severity_color = {
            "critical": Colors.RED,
            "high": Colors.YELLOW,
            "medium": Colors.CYAN,
            "low": Colors.GREEN
        }.get(pattern.severity, Colors.CYAN)

        print(f"{i}. {severity_color}[{pattern.severity.upper()}]{Colors.END} {pattern.pattern_type}")
        print(f"   {pattern.description}")
        print(f"   → {pattern.recommendation}")
        print()

    return patterns


# ============================================================================
# Section 3: Cost Analysis
# ============================================================================

def section_3_cost_analysis(events):
    """Analyze costs and projections."""
    print_header("Section 3: Cost Analysis")

    print("Let's analyze costs across agents and operations.")
    print()
    input("Press Enter to analyze costs...")

    analytics_engine = get_analytics_engine()
    cost_analysis = analytics_engine.analyze_costs(events)

    print()
    print(f"{Colors.BOLD}Cost Analysis Results:{Colors.END}")
    print()
    print(f"Total Cost: ${cost_analysis.total_cost:.2f}")
    print(f"Total Tokens: {cost_analysis.total_tokens:,}")
    print(f"Projected Monthly: ${cost_analysis.projected_monthly_cost:.2f}")
    print()

    if cost_analysis.most_expensive_agents:
        print(f"{Colors.BOLD}Most Expensive Agents:{Colors.END}")
        for agent, cost in cost_analysis.most_expensive_agents[:3]:
            percentage = (cost / cost_analysis.total_cost) * 100
            print(f"  {agent}: ${cost:.2f} ({percentage:.1f}%)")
        print()

    print_info("Cost analysis helps identify optimization opportunities!")
    print()

    return cost_analysis


# ============================================================================
# Section 4: Generate Insights
# ============================================================================

def section_4_generate_insights(patterns, cost_analysis):
    """Generate actionable insights."""
    print_header("Section 4: Generating Insights")

    print("Insights combine pattern detection with cost analysis")
    print("to provide prioritized, actionable recommendations.")
    print()
    input("Press Enter to generate insights...")

    # Reset and get engine
    reset_insight_engine()
    insight_engine = get_insight_engine()

    # Generate insights
    insights = insight_engine.generate_insights(
        patterns=patterns,
        cost_analysis=cost_analysis
    )

    print()
    print_success(f"Generated {len(insights)} insights:")
    print()

    # Group by priority
    critical = [i for i in insights if i.priority.name == "CRITICAL"]
    high = [i for i in insights if i.priority.name == "HIGH"]
    medium = [i for i in insights if i.priority.name == "MEDIUM"]

    if critical:
        print(f"{Colors.RED}{Colors.BOLD}🔴 CRITICAL ISSUES:{Colors.END}")
        for insight in critical:
            print(f"  • {insight.title}")
            print(f"    {insight.description}")
            print(f"    → {insight.recommendation}")
            print()

    if high:
        print(f"{Colors.YELLOW}{Colors.BOLD}🟡 HIGH PRIORITY:{Colors.END}")
        for insight in high:
            print(f"  • {insight.title}")
            print(f"    {insight.description}")
            print(f"    → {insight.recommendation}")
            print()

    if medium:
        print(f"{Colors.CYAN}{Colors.BOLD}🔵 MEDIUM PRIORITY:{Colors.END}")
        for insight in medium:
            print(f"  • {insight.title}")
            print()

    return insights


# ============================================================================
# Section 5: Create Report
# ============================================================================

def section_5_create_report(insights):
    """Create insight report."""
    print_header("Section 5: Creating Insight Report")

    print("Let's generate a markdown report with all insights.")
    print()
    input("Press Enter to create report...")

    insight_engine = get_insight_engine()

    # Generate report
    report = insight_engine.generate_report(
        insights=insights,
        title="Exercise 4 Analytics Report"
    )

    # Generate markdown
    markdown = insight_engine.generate_markdown_report(report)

    # Save to file
    report_path = Path(__file__).parent.parent / '.claude' / 'training_logs' / 'exercise_04_report.md'
    report_path.parent.mkdir(parents=True, exist_ok=True)

    with open(report_path, 'w') as f:
        f.write(markdown)

    print()
    print_success("Report created!")
    print(f"  Path: {report_path}")
    print(f"  Total insights: {report.total_insights}")
    print(f"  Critical: {report.critical_count}")
    print(f"  High: {report.high_count}")
    print(f"  Medium: {report.medium_count}")
    print()

    # Show preview
    print(f"{Colors.BOLD}Report Preview:{Colors.END}")
    print("─" * 70)
    lines = markdown.split('\n')[:25]
    for line in lines:
        print(line)
    print("...")
    print("─" * 70)
    print()


# ============================================================================
# Knowledge Check
# ============================================================================

def knowledge_check():
    """Test understanding."""
    print_header("Knowledge Check")

    questions = [
        {
            "q": "What are the three main pattern types detected by analytics?",
            "a": "Bottleneck, Recurring Failure, Inefficient Operation"
        },
        {
            "q": "What does cost analysis help you identify?",
            "a": "Most expensive agents and optimization opportunities"
        },
        {
            "q": "What are the four insight priority levels?",
            "a": "CRITICAL, HIGH, MEDIUM, LOW"
        },
        {
            "q": "What should you do with a CRITICAL insight?",
            "a": "Address immediately (e.g., fix failing agents)"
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

def main():
    """Run complete exercise."""
    print_header("Exercise 4: Analytics and Insights")
    print("Learn to analyze patterns and generate actionable insights!")
    print()
    input("Press Enter to begin...")

    try:
        # Create sample data
        events = section_1_create_sample_data()

        # Run analytics
        patterns = section_2_run_analytics(events)

        # Cost analysis
        cost_analysis = section_3_cost_analysis(events)

        # Generate insights
        insights = section_4_generate_insights(patterns, cost_analysis)

        # Create report
        section_5_create_report(insights)

        # Knowledge check
        knowledge_check()

        # Summary
        print_header("Exercise 4 Complete!")
        print_success("What you learned:")
        print("  ✅ Create sample event data")
        print("  ✅ Run analytics to detect patterns")
        print("  ✅ Analyze costs and projections")
        print("  ✅ Generate prioritized insights")
        print("  ✅ Create markdown reports")
        print()

        print_info("Next Steps:")
        print("  📖 Module 6: Fleet Monitoring")
        print("  💻 Exercise 5: Track workflows and detect bottlenecks")
        print()

    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}\n")
        raise


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Exercise interrupted{Colors.END}\n")
    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}\n")
        raise
