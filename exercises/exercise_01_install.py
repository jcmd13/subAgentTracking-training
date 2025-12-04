"""
Exercise 1: Installation Verification

This interactive script verifies that the SubAgent Tracking System
is correctly installed and ready to use.

Learning Objectives:
- Verify Python version
- Check virtual environment activation
- Test package imports
- Validate core system functionality
- Generate installation report

Usage:
    python exercises/exercise_01_install.py
"""

import sys
import os
from pathlib import Path
from datetime import datetime


# ============================================================================
# ANSI Color Codes (for pretty terminal output)
# ============================================================================

class Colors:
    """ANSI color codes for terminal output."""
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text):
    """Print a formatted header."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}\n")


def print_success(text):
    """Print success message."""
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")


def print_warning(text):
    """Print warning message."""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")


def print_error(text):
    """Print error message."""
    print(f"{Colors.RED}❌ {text}{Colors.END}")


def print_info(text):
    """Print info message."""
    print(f"{Colors.BLUE}ℹ️  {text}{Colors.END}")


# ============================================================================
# Verification Functions
# ============================================================================

def check_python_version():
    """Check if Python version is 3.10 or higher."""
    print_header("Check 1: Python Version")

    version_info = sys.version_info
    version_str = f"{version_info.major}.{version_info.minor}.{version_info.micro}"

    print(f"Detected Python version: {version_str}")

    if version_info.major == 3 and version_info.minor >= 10:
        print_success(f"Python {version_str} is supported (3.10+ required)")
        return True
    else:
        print_error(f"Python {version_str} is too old (3.10+ required)")
        print_info("Please upgrade Python to 3.10 or later")
        return False


def check_virtual_environment():
    """Check if virtual environment is activated."""
    print_header("Check 2: Virtual Environment")

    # Check if running in virtual environment
    in_venv = (
        hasattr(sys, 'real_prefix') or
        (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    )

    if in_venv:
        print_success("Virtual environment is activated")
        print(f"Virtual environment location: {sys.prefix}")
        return True
    else:
        print_warning("Virtual environment is NOT activated")
        print_info("Activate it with:")
        print_info("  macOS/Linux: source venv/bin/activate")
        print_info("  Windows: venv\\Scripts\\activate")
        print()

        # Ask user if they want to continue anyway
        response = input("Continue without virtual environment? (y/N): ").strip().lower()
        if response == 'y':
            print_info("Continuing without virtual environment...")
            return True
        else:
            print_info("Please activate virtual environment and try again")
            return False


def check_package_imports():
    """Test importing required packages."""
    print_header("Check 3: Package Imports")

    all_passed = True

    # List of packages to test
    packages = [
        ('websockets', 'WebSocket support'),
        ('aiofiles', 'Async file operations'),
        ('pytest', 'Testing framework'),
    ]

    for package_name, description in packages:
        try:
            __import__(package_name)
            print_success(f"{package_name}: {description}")
        except ImportError:
            print_error(f"{package_name}: NOT INSTALLED")
            all_passed = False

    if not all_passed:
        print()
        print_info("Install missing packages with:")
        print_info("  pip install -r requirements.txt")

    return all_passed


def check_core_modules():
    """Test importing core SubAgent Tracking modules."""
    print_header("Check 4: Core Modules")

    all_passed = True

    # Add parent directory to path so we can import src
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))

    # List of core modules to test
    modules = [
        ('src.core.event_bus', 'Event Bus (core event system)'),
        ('src.core.event_types', 'Event Types (event definitions)'),
        ('src.observability', 'Observability Platform (main API)'),
    ]

    for module_name, description in modules:
        try:
            __import__(module_name)
            print_success(f"{module_name}: {description}")
        except ImportError as e:
            print_error(f"{module_name}: FAILED TO IMPORT")
            print_info(f"  Error: {e}")
            all_passed = False

    return all_passed


def check_event_creation():
    """Test creating and publishing an event."""
    print_header("Check 5: Event Creation Test")

    try:
        # Import required modules
        from src.core.event_bus import Event, get_event_bus
        import asyncio

        print_info("Creating a test event...")

        # Create event
        event = Event(
            event_type="TEST_EVENT",
            timestamp=datetime.utcnow(),
            payload={
                "message": "Installation test event",
                "exercise": "exercise_01_install",
                "user": os.environ.get('USER', 'unknown')
            }
        )

        print_success("Event created successfully")
        print(f"  Type: {event.event_type}")
        print(f"  Timestamp: {event.timestamp}")
        print(f"  Payload: {event.payload}")

        # Test event bus
        async def test_publish():
            bus = get_event_bus()
            await bus.publish(event)
            return True

        print_info("Testing event bus...")
        asyncio.run(test_publish())
        print_success("Event published to event bus")

        return True

    except Exception as e:
        print_error(f"Event creation failed: {e}")
        return False


def check_project_structure():
    """Verify expected project structure exists."""
    print_header("Check 6: Project Structure")

    project_root = Path(__file__).parent.parent

    # Expected directories and files
    expected_items = [
        ('src/', 'Source code directory'),
        ('src/core/', 'Core event system'),
        ('src/observability/', 'Observability platform'),
        ('tests/', 'Test files'),
        ('examples/', 'Usage examples'),
        ('requirements.txt', 'Python dependencies'),
        ('README.md', 'Project documentation'),
    ]

    all_exist = True

    for item_path, description in expected_items:
        full_path = project_root / item_path

        if full_path.exists():
            print_success(f"{item_path}: {description}")
        else:
            print_warning(f"{item_path}: NOT FOUND")
            all_exist = False

    return all_exist


# ============================================================================
# Report Generation
# ============================================================================

def generate_report(results):
    """Generate installation report."""
    print_header("Installation Report")

    # Calculate summary
    total_checks = len(results)
    passed_checks = sum(1 for r in results.values() if r)

    print(f"Total checks: {total_checks}")
    print(f"Passed: {passed_checks}")
    print(f"Failed: {total_checks - passed_checks}")
    print()

    # Detailed results
    for check_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status}  {check_name}")

    print()

    # Overall status
    if passed_checks == total_checks:
        print_success("All checks passed! Installation is complete.")
        print_info("You're ready to proceed to Module 2: Basic Concepts")
        overall_status = "PASS"
    elif passed_checks >= total_checks * 0.7:  # 70% threshold
        print_warning(f"Partial success: {passed_checks}/{total_checks} checks passed")
        print_info("You can proceed, but consider fixing failed checks")
        overall_status = "PARTIAL"
    else:
        print_error(f"Installation incomplete: {passed_checks}/{total_checks} checks passed")
        print_info("Please resolve errors before proceeding")
        overall_status = "FAIL"

    # Save report to file
    save_report_to_file(results, overall_status)

    return overall_status


def save_report_to_file(results, overall_status):
    """Save report to file in .claude/training_logs/."""
    try:
        # Create logs directory
        project_root = Path(__file__).parent.parent
        logs_dir = project_root / '.claude' / 'training_logs'
        logs_dir.mkdir(parents=True, exist_ok=True)

        # Generate report filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = logs_dir / f'exercise_01_report_{timestamp}.txt'

        # Write report
        with open(report_file, 'w') as f:
            f.write("="*70 + "\n")
            f.write("Exercise 1: Installation Verification Report\n")
            f.write("="*70 + "\n\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Python Version: {sys.version}\n")
            f.write(f"Overall Status: {overall_status}\n\n")

            f.write("Detailed Results:\n")
            f.write("-"*70 + "\n")
            for check_name, passed in results.items():
                status = "PASS" if passed else "FAIL"
                f.write(f"  [{status}] {check_name}\n")

            f.write("\n" + "="*70 + "\n")
            f.write("End of Report\n")
            f.write("="*70 + "\n")

        print()
        print_success(f"Report saved to: {report_file}")

    except Exception as e:
        print_warning(f"Could not save report to file: {e}")


# ============================================================================
# Interactive Tutorial
# ============================================================================

def show_tutorial():
    """Show interactive tutorial about what was learned."""
    print_header("What You Learned")

    print("In this exercise, you verified:")
    print()
    print("1. ✅ Python Version")
    print("   - Checked that Python 3.10+ is installed")
    print("   - Learned how to check version with sys.version_info")
    print()
    print("2. ✅ Virtual Environment")
    print("   - Verified virtual environment is activated")
    print("   - Learned how to detect venv with sys.prefix")
    print()
    print("3. ✅ Package Imports")
    print("   - Tested that required packages are installed")
    print("   - Learned how to test imports programmatically")
    print()
    print("4. ✅ Core Modules")
    print("   - Verified SubAgent Tracking modules load correctly")
    print("   - Learned the basic project structure")
    print()
    print("5. ✅ Event Creation")
    print("   - Created your first Event object")
    print("   - Published an event to the event bus")
    print("   - Used async/await for asynchronous operations")
    print()
    print("6. ✅ Project Structure")
    print("   - Verified all expected files and folders exist")
    print("   - Learned the organization of the codebase")
    print()


def show_next_steps():
    """Show what to do next."""
    print_header("Next Steps")

    print("Congratulations! You've completed Exercise 1.")
    print()
    print("Continue your learning journey:")
    print()
    print("📖 Module 2: Basic Concepts")
    print("   - Learn about event-driven architecture")
    print("   - Understand agents and workflows")
    print("   - Explore the event bus pattern")
    print("   - Why observability matters")
    print()
    print("   Start: tutorials/02-basic-concepts.md")
    print()
    print("💡 Pro Tip:")
    print("   Keep your virtual environment activated for all exercises!")
    print("   Check for (venv) in your terminal prompt.")
    print()


# ============================================================================
# Main Exercise Flow
# ============================================================================

def main():
    """Run the complete installation verification exercise."""

    print_header("Exercise 1: Installation Verification")
    print("This exercise will verify that the SubAgent Tracking System")
    print("is correctly installed and ready to use.")
    print()
    input("Press Enter to begin...")

    # Run all checks
    results = {}

    results["Python Version"] = check_python_version()
    input("\nPress Enter to continue...")

    results["Virtual Environment"] = check_virtual_environment()
    if not results["Virtual Environment"]:
        # User chose not to continue
        return
    input("\nPress Enter to continue...")

    results["Package Imports"] = check_package_imports()
    input("\nPress Enter to continue...")

    results["Core Modules"] = check_core_modules()
    input("\nPress Enter to continue...")

    results["Event Creation"] = check_event_creation()
    input("\nPress Enter to continue...")

    results["Project Structure"] = check_project_structure()
    input("\nPress Enter to continue...")

    # Generate report
    overall_status = generate_report(results)

    # Show tutorial
    input("\nPress Enter to see what you learned...")
    show_tutorial()

    # Show next steps
    input("\nPress Enter to see next steps...")
    show_next_steps()

    # Final message
    print()
    if overall_status == "PASS":
        print_success("🎉 Exercise 1 Complete! You're ready for Module 2!")
    elif overall_status == "PARTIAL":
        print_warning("⚠️  Exercise 1 Partially Complete. Consider fixing errors.")
    else:
        print_error("❌ Exercise 1 Failed. Please resolve errors and try again.")

    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n")
        print_warning("Exercise interrupted by user")
        print_info("You can run this exercise again anytime with:")
        print_info("  python exercises/exercise_01_install.py")
        print()
    except Exception as e:
        print("\n\n")
        print_error(f"Unexpected error: {e}")
        print_info("Please report this issue if it persists")
        print()
        raise
