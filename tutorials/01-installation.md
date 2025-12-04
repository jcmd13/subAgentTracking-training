# Module 1: Installation & Setup (30 minutes)

Welcome to the first module of the SubAgent Tracking System training! In this module, you'll install the observability platform and verify everything works correctly.

**What you'll learn**:
- ✅ How to set up a Python virtual environment
- ✅ How to install the SubAgent Tracking System
- ✅ How to verify the installation works
- ✅ Understanding the project structure

**Prerequisites**: Make sure you've completed the [Prerequisites Checklist](../PREREQUISITES.md)

---

## 📚 Table of Contents

1. [Understanding Virtual Environments](#understanding-virtual-environments)
2. [Step 1: Clone or Download the Project](#step-1-clone-or-download-the-project)
3. [Step 2: Create Virtual Environment](#step-2-create-virtual-environment)
4. [Step 3: Activate Virtual Environment](#step-3-activate-virtual-environment)
5. [Step 4: Install Dependencies](#step-4-install-dependencies)
6. [Step 5: Verify Installation](#step-5-verify-installation)
7. [Understanding the Project Structure](#understanding-the-project-structure)
8. [Common Installation Issues](#common-installation-issues)
9. [Exercise 1](#exercise-1)

---

## Understanding Virtual Environments

**What is a virtual environment?**

Think of a virtual environment as a separate "workspace" for your Python project. It's like having a dedicated room in your house for a specific hobby - all the tools stay in that room and don't clutter up the rest of your house.

**Why use virtual environments?**

1. **Isolation**: Packages installed for this project won't affect other projects
2. **Version control**: Each project can use different package versions
3. **Reproducibility**: Easy to share exact dependencies with others
4. **Clean uninstall**: Delete the environment folder to remove everything

**Visual Analogy**:

```
Your Computer
├── System Python (shared by everyone)
│   ├── Package A (version 1.0)
│   └── Package B (version 2.0)
│
├── Project 1 Virtual Environment (isolated)
│   ├── Package A (version 1.5)
│   └── Package C (version 3.0)
│
└── Project 2 Virtual Environment (isolated)
    ├── Package A (version 2.0)
    └── Package D (version 1.0)
```

Each project has its own isolated packages!

---

## Step 1: Clone or Download the Project

First, let's get the SubAgent Tracking System code.

### Option A: Using Git (Recommended)

If you have Git installed:

```bash
# Navigate to where you want the project
cd ~/Projects  # or wherever you keep code

# Clone the repository
git clone <repository-url> subAgentTracking
cd subAgentTracking
```

### Option B: Download ZIP

1. Download the project ZIP file
2. Extract it to your desired location
3. Open terminal and navigate to the folder:

```bash
cd /path/to/subAgentTracking
```

**Verify you're in the right directory**:

```bash
# List files - you should see src/, tests/, requirements.txt, etc.
ls

# Or on Windows
dir
```

**Expected output**:
```
README.md
requirements.txt
src/
tests/
examples/
.claude/
...
```

---

## Step 2: Create Virtual Environment

Now let's create an isolated workspace for this project.

### macOS / Linux

```bash
# Create virtual environment named 'venv'
python3 -m venv venv
```

### Windows

```bash
# Create virtual environment named 'venv'
python -m venv venv
```

**What just happened?**

This command created a new folder called `venv/` containing:
- A copy of Python
- Package management tools (pip)
- Space for project-specific packages

**Visual representation**:

```
subAgentTracking/
├── venv/                    ← New folder created!
│   ├── bin/                 (or Scripts/ on Windows)
│   ├── lib/
│   └── pyvenv.cfg
├── src/
├── tests/
└── requirements.txt
```

**Verification**:

```bash
# Check that venv folder exists
ls venv/

# You should see: bin/ (or Scripts/), lib/, etc.
```

---

## Step 3: Activate Virtual Environment

Now we need to "enter" this virtual workspace.

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows (Command Prompt)

```bash
venv\Scripts\activate.bat
```

### Windows (PowerShell)

```bash
venv\Scripts\Activate.ps1
```

**Note**: If you get an error on Windows PowerShell about execution policies:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**How do you know it worked?**

Your terminal prompt should change to show `(venv)` at the beginning:

```bash
# Before activation
john@computer:~/subAgentTracking$

# After activation
(venv) john@computer:~/subAgentTracking$
```

The `(venv)` prefix means you're now in the virtual environment!

**What does activation do?**

It temporarily modifies your PATH so that:
- `python` points to the virtual environment's Python
- `pip` installs packages into the virtual environment
- All installed packages are isolated to this project

**Visual representation**:

```
Terminal Session
┌─────────────────────────────────────┐
│ (venv)  ← You are here!             │
│                                     │
│ python → venv/bin/python            │
│ pip    → venv/bin/pip               │
│                                     │
│ All packages install to venv/      │
└─────────────────────────────────────┘
```

---

## Step 4: Install Dependencies

Now let's install all the packages the SubAgent Tracking System needs.

**Make sure your virtual environment is activated** (you should see `(venv)` in your prompt)!

```bash
# Install all required packages
pip install -r requirements.txt
```

**What's happening?**

This command reads `requirements.txt` (a list of packages) and installs each one:

```
requirements.txt contains:
- websockets (for real-time communication)
- aiofiles (for async file operations)
- pytest (for running tests)
- pytest-asyncio (for testing async code)
... and more
```

**Expected output**:

```
Collecting websockets>=12.0
  Downloading websockets-12.0.tar.gz ...
Installing collected packages: websockets, aiofiles, ...
Successfully installed websockets-12.0 aiofiles-23.2.1 ...
```

**Installation time**: ~2-5 minutes depending on internet speed

**Package breakdown** (what each package does):

| Package | Purpose | Size |
|---------|---------|------|
| `websockets` | Real-time event streaming | ~1 MB |
| `aiofiles` | Non-blocking file operations | ~0.5 MB |
| `pytest` | Running tests | ~5 MB |
| `pytest-asyncio` | Testing async functions | ~0.5 MB |

---

## Step 5: Verify Installation

Let's make sure everything installed correctly!

### Test 1: Python Environment

```bash
# Check Python version (should be 3.10+)
python --version
```

**Expected**: `Python 3.10.x` or higher

### Test 2: Core Imports

```bash
# Test that core modules can be imported
python -c "from src.core.event_bus import Event; print('✅ Core modules work!')"
```

**Expected**: `✅ Core modules work!`

### Test 3: Observability Components

```bash
# Test that observability modules load
python -c "from src.observability import initialize_observability; print('✅ Observability ready!')"
```

**Expected**: `✅ Observability ready!`

### Test 4: Run Example

```bash
# Run a simple example
python -c "
from src.core.event_bus import Event, get_event_bus
import asyncio
from datetime import datetime

async def test():
    bus = get_event_bus()
    event = Event(
        event_type='TEST_EVENT',
        timestamp=datetime.utcnow(),
        payload={'message': 'Installation test'}
    )
    await bus.publish(event)
    print('✅ Event system works!')

asyncio.run(test())
"
```

**Expected**: `✅ Event system works!`

### Test 5: Run the Installation Exercise

```bash
# Run the interactive installation exercise
python exercises/exercise_01_install.py
```

**Expected**: Interactive script that verifies each component

---

## Understanding the Project Structure

Now that everything is installed, let's understand how the project is organized.

### Directory Layout

```
subAgentTracking/
│
├── venv/                           # Virtual environment (created by you)
│   └── ...                         # Python packages installed here
│
├── src/                            # Source code (main codebase)
│   ├── core/                       # Core event system
│   │   ├── event_bus.py           # Central event dispatcher
│   │   ├── event_types.py         # Event type constants
│   │   └── handlers.py            # Event handler utilities
│   │
│   └── observability/              # Observability platform
│       ├── __init__.py            # Main API (initialize_observability)
│       ├── realtime_monitor.py    # WebSocket server
│       ├── metrics_aggregator.py  # Rolling metrics
│       ├── analytics_engine.py    # Pattern detection
│       ├── insight_engine.py      # Recommendations
│       ├── fleet_monitor.py       # Workflow tracking
│       └── dashboard_server.py    # Web UI server
│
├── tests/                          # Test files
│   ├── test_event_bus.py
│   ├── test_realtime_monitor.py
│   ├── test_metrics_aggregator.py
│   ├── test_analytics_engine.py
│   ├── test_insight_engine.py
│   └── test_fleet_monitor.py
│
├── examples/                       # Usage examples
│   ├── basic_example.py
│   ├── monitoring_example.py
│   └── full_observability_example.py
│
├── .claude/                        # Documentation & config
│   ├── AGENT_TRACKING_SYSTEM.md   # Complete spec
│   ├── PHASE_3_FINAL_SUMMARY.md   # Phase 3 summary
│   └── handoffs/                  # Session summaries
│
├── requirements.txt                # Python dependencies
├── README.md                       # Project overview
└── GETTING_STARTED.md              # Quick start guide
```

### Key Files and Their Purpose

**Configuration Files**:
- `requirements.txt` - Lists all Python packages needed
- `README.md` - High-level project overview
- `GETTING_STARTED.md` - Quick setup guide

**Core System** (`src/core/`):
- `event_bus.py` - The central hub for all events (think of it as a message router)
- `event_types.py` - Definitions of all event types (AGENT_INVOKED, TOOL_USED, etc.)
- `handlers.py` - Utilities for processing events

**Observability Platform** (`src/observability/`):
- `__init__.py` - Main API for starting the platform
- `realtime_monitor.py` - Streams events in real-time via WebSocket
- `metrics_aggregator.py` - Collects statistics over time windows
- `analytics_engine.py` - Detects patterns (bottlenecks, failures, costs)
- `insight_engine.py` - Generates actionable recommendations
- `fleet_monitor.py` - Tracks multi-agent workflows
- `dashboard_server.py` - Serves the web dashboard

**Tests** (`tests/`):
- Automated tests to verify everything works
- Run with: `pytest tests/ -v`

**Examples** (`examples/`):
- Ready-to-run scripts showing how to use the system
- Great for learning by example

---

## Common Installation Issues

### Issue 1: "python3: command not found"

**Problem**: Python isn't installed or not in PATH

**Solution**:
```bash
# Try 'python' instead of 'python3'
python --version

# If that doesn't work, install Python from python.org
# Make sure to check "Add Python to PATH" during installation
```

### Issue 2: "pip: command not found"

**Problem**: pip isn't installed

**Solution**:
```bash
# Try using Python's module syntax
python -m pip install -r requirements.txt

# Or install pip
python -m ensurepip --upgrade
```

### Issue 3: Permission errors during installation

**Problem**: Trying to install packages system-wide without permissions

**Solution**:
```bash
# Make sure you've activated the virtual environment!
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# The (venv) prefix should appear in your prompt
```

### Issue 4: "ModuleNotFoundError" when running tests

**Problem**: Virtual environment not activated, or packages not installed

**Solution**:
```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Verify packages are installed
pip list

# 3. Reinstall if needed
pip install -r requirements.txt
```

### Issue 5: Tests fail with import errors

**Problem**: Running tests from wrong directory

**Solution**:
```bash
# Make sure you're in the project root directory
cd /path/to/subAgentTracking

# Run tests from project root
pytest tests/ -v
```

### Issue 6: Slow package installation

**Problem**: Large packages downloading slowly

**Solution**:
```bash
# Use a faster mirror (example: using US PyPI mirror)
pip install -r requirements.txt --index-url https://pypi.org/simple

# Or install packages one at a time to see progress
pip install websockets
pip install aiofiles
# ... etc
```

---

## Exercise 1

Now it's time to practice! Complete the interactive installation exercise:

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Run the exercise
python exercises/exercise_01_install.py
```

**What the exercise does**:
1. Checks Python version
2. Verifies virtual environment is active
3. Tests package imports
4. Runs simple event creation
5. Generates an installation report

**Expected outcome**:
- All checks pass ✅
- Installation report saved to `.claude/training_logs/exercise_01_report.txt`

**If any checks fail**, refer to the [Troubleshooting](#common-installation-issues) section above.

---

## 🎯 Module 1 Success Criteria

You've successfully completed Module 1 if you can answer "yes" to these questions:

- [ ] I created a virtual environment (`venv/` folder exists)
- [ ] I activated the virtual environment (see `(venv)` in terminal prompt)
- [ ] I installed all dependencies (ran `pip install -r requirements.txt`)
- [ ] All verification tests passed (✅ symbols appeared)
- [ ] I understand the project structure (know where `src/`, `tests/`, `examples/` are)
- [ ] Exercise 1 completed successfully

---

## 📝 Key Takeaways

**Concepts learned**:
1. **Virtual environments** isolate project dependencies
2. **Activation** switches your terminal to use the virtual environment
3. **requirements.txt** lists all packages a project needs
4. **Project structure** organizes code into logical folders

**Commands you learned**:
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "from src.core.event_bus import Event; print('Works!')"
```

---

## 🚀 Next Steps

Excellent work! You've successfully installed the SubAgent Tracking System.

**Next module**: [Module 2: Basic Concepts](./02-basic-concepts.md) - Learn the foundational concepts of event-driven architecture and observability.

**Estimated time**: 45 minutes

**What you'll learn**:
- What is event-driven architecture?
- Understanding agents and workflows
- The event bus pattern
- Why observability matters
- How the tracking system works

---

## 💡 Pro Tips

**Tip 1: Keep virtual environment activated**
- Always activate `venv` before working on this project
- Each new terminal session requires re-activation
- Add an alias to your `.bashrc` or `.zshrc`:
  ```bash
  alias activate-tracking='cd ~/path/to/subAgentTracking && source venv/bin/activate'
  ```

**Tip 2: Verify before working**
- Always check for `(venv)` in your prompt
- Run `which python` to verify you're using the virtual environment's Python
  - Should show: `/path/to/subAgentTracking/venv/bin/python`

**Tip 3: Deactivate when done**
```bash
# Exit the virtual environment
deactivate
```

**Tip 4: Update packages**
```bash
# Periodically update packages to latest versions
pip install --upgrade -r requirements.txt
```

---

**Ready to continue?** Head to [Module 2: Basic Concepts](./02-basic-concepts.md)!
