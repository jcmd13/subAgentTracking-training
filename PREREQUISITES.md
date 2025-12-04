# Prerequisites - System Requirements

Before starting the SubAgent Tracking System training, make sure your system meets these requirements. Don't worry if you're not familiar with all of these - we'll guide you through everything!

## ✅ System Requirements Checklist

### 1. Operating System

**Supported**:
- ✅ macOS (10.14 or later)
- ✅ Linux (Ubuntu 20.04+, Debian 10+, or equivalent)
- ✅ Windows 10/11 (with WSL2 recommended)

**Check Your OS**:
```bash
# macOS
sw_vers

# Linux
lsb_release -a

# Windows
winver
```

### 2. Python 3.10 or Later

**Required**: Python 3.10, 3.11, or 3.12

**Check if Python is installed**:
```bash
python3 --version
```

You should see output like: `Python 3.10.x` or `Python 3.11.x`

**Don't have Python?** We'll help you install it in Module 1!

**Common locations**:
- macOS: `/usr/local/bin/python3` or `/opt/homebrew/bin/python3`
- Linux: `/usr/bin/python3`
- Windows: `C:\Python310\python.exe` or via Microsoft Store

### 3. Terminal / Command Line Access

You'll need to run commands in a terminal:

- **macOS**: Terminal app (Applications → Utilities → Terminal)
- **Linux**: Terminal emulator (usually Ctrl+Alt+T)
- **Windows**: Command Prompt, PowerShell, or WSL2 terminal

**Never used a terminal before?** No problem! We explain everything step-by-step.

**What is a terminal?** Think of it as a text-based way to talk to your computer. Instead of clicking icons, you type commands.

### 4. Text Editor or IDE

You'll need to view and edit code files:

**Recommended Options** (choose one):
- **VS Code** (beginner-friendly, free) - https://code.visualstudio.com/
- **PyCharm Community** (feature-rich, free) - https://www.jetbrains.com/pycharm/
- **Sublime Text** (lightweight, free trial) - https://www.sublimetext.com/
- **Vim/Nano** (terminal-based, advanced users)

**Already have a code editor?** Great! Use whatever you're comfortable with.

### 5. Git (Optional but Recommended)

Git helps track code changes. Not required for this training, but useful for real projects.

**Check if Git is installed**:
```bash
git --version
```

**Install Git**:
- macOS: `brew install git` (if you have Homebrew) or download from https://git-scm.com/
- Linux: `sudo apt-get install git` (Ubuntu/Debian) or `sudo yum install git` (RHEL/CentOS)
- Windows: Download from https://git-scm.com/

### 6. Internet Connection

**Required for**:
- Installing Python packages (pip install)
- Accessing dashboard in browser
- Optional: Google Drive backup setup (Module 7)

**Offline work**: Most features work offline after initial setup.

### 7. Disk Space

**Minimum**: 500 MB free space
**Recommended**: 2 GB free space

**Breakdown**:
- Python packages: ~200 MB
- Training materials: ~10 MB
- Working files during exercises: ~50 MB
- Logs and data during training: ~100 MB

### 8. RAM (Memory)

**Minimum**: 4 GB RAM
**Recommended**: 8 GB RAM

The observability platform is lightweight, but having more RAM makes the experience smoother, especially when running the dashboard.

### 9. Web Browser

**Required for**: Viewing the live dashboard (Module 4)

**Supported browsers**:
- ✅ Chrome/Chromium (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge

**Must support**: WebSockets, JavaScript ES6, Chart.js

### 10. Basic Knowledge (Nice to Have, Not Required)

**We assume you know**:
- How to open a terminal
- How to navigate folders (cd, ls commands)
- What a file path is (e.g., `/Users/john/Documents/project/`)

**We will teach you**:
- Python programming basics
- Event-driven architecture
- Async/await concepts
- Observability principles
- Multi-agent workflows

**Never programmed before?** You can still follow along! We explain everything from first principles.

## 🔧 Quick Setup Test

Run this command to check if you're ready:

```bash
# Check Python
python3 --version

# Check pip (Python package installer)
pip3 --version

# Check if you can create a virtual environment
python3 -m venv --help
```

**Expected output**:
```
Python 3.10.x (or 3.11.x, 3.12.x)
pip 23.x.x from ...
usage: venv [-h] ...
```

**If any command fails**, don't worry! Module 1 will walk you through fixing it.

## 📦 What You'll Install During Training

**Module 1 will guide you through installing**:
- Python virtual environment (isolated workspace)
- Required packages:
  - `websockets` (real-time communication)
  - `aiofiles` (async file operations)
  - `pytest` (testing framework)
  - `pytest-asyncio` (async testing support)

**Total download size**: ~50 MB
**Installation time**: ~5 minutes

## 🚨 Troubleshooting Common Issues

### Issue: "python3: command not found"

**Solution**:
1. Try `python` instead of `python3`
2. If that doesn't work, install Python from https://www.python.org/downloads/
3. On Windows, make sure "Add Python to PATH" was checked during installation

### Issue: "pip3: command not found"

**Solution**:
1. Try `pip` instead of `pip3`
2. Try `python3 -m pip` instead
3. Install pip: `python3 -m ensurepip --upgrade`

### Issue: Permission denied errors

**Solution**:
- macOS/Linux: Add `sudo` before the command (e.g., `sudo pip3 install ...`)
- Windows: Run terminal as Administrator
- **Better solution**: Use a virtual environment (we'll teach this in Module 1!)

### Issue: Slow internet / limited bandwidth

**Solution**:
- Download packages at a time when bandwidth is available
- Use `pip install --cache-dir` to save downloads for later
- Ask a friend to share their downloaded packages via USB

### Issue: Corporate firewall / proxy

**Solution**:
- Configure pip proxy: `pip install --proxy http://proxy.example.com:8080 <package>`
- Or download packages manually from https://pypi.org/ and install offline
- Contact your IT department for Python/pip access

## ✅ Ready to Start?

If you can answer "yes" to these questions, you're ready:

- [ ] I have Python 3.10+ installed (or I'm ready to install it in Module 1)
- [ ] I can open a terminal and run basic commands
- [ ] I have a text editor to view code files
- [ ] I have at least 500 MB of free disk space
- [ ] I have an internet connection for downloading packages

**All set?** Head to [Module 1: Installation & Setup](./tutorials/01-installation.md)!

**Still have questions?** Check the [Troubleshooting Guide](./resources/troubleshooting.md) or continue anyway - we'll help you along the way!

---

## 🎯 Learning Path Summary

After completing prerequisites:

1. **Module 1** (30 min): Install the system and verify it works
2. **Module 2** (45 min): Understand core concepts (events, agents, observability)
3. **Module 3** (45 min): Create your first events and handlers
4. **Module 4** (90 min): Set up real-time monitoring and dashboard
5. **Module 5** (90 min): Run analytics and generate insights
6. **Module 6** (60 min): Track multi-agent workflows
7. **Module 7** (90 min): Integrate everything into a real project

**Total time**: 6-8 hours (full-day deep dive)

**By the end**, you'll be able to:
- Install and configure the observability platform
- Monitor multi-agent workflows in real-time
- Detect performance bottlenecks automatically
- Generate actionable insights and recommendations
- Track costs and optimize spending
- Integrate observability into your own projects

Let's get started! 🚀
