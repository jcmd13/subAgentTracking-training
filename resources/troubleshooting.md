# Troubleshooting Guide

Common issues and solutions when using the SubAgent Tracking System.

---

## Installation Issues

### Issue: "python3: command not found"

**Symptoms**:
```bash
$ python3 --version
bash: python3: command not found
```

**Solutions**:
1. Try `python` instead of `python3`:
   ```bash
   python --version
   ```

2. Install Python from https://python.org/downloads/
   - On Windows: Check "Add Python to PATH" during installation
   - On macOS: Use Homebrew: `brew install python3`
   - On Linux: `sudo apt install python3` (Ubuntu/Debian)

3. Verify installation:
   ```bash
   which python3  # Should show path like /usr/bin/python3
   ```

---

### Issue: "pip: command not found"

**Symptoms**:
```bash
$ pip install -r requirements.txt
bash: pip: command not found
```

**Solutions**:
1. Try `pip3` instead of `pip`:
   ```bash
   pip3 install -r requirements.txt
   ```

2. Use Python module syntax:
   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. Install pip:
   ```bash
   python3 -m ensurepip --upgrade
   ```

---

### Issue: "ModuleNotFoundError" after installation

**Symptoms**:
```python
ModuleNotFoundError: No module named 'websockets'
```

**Solutions**:
1. Verify virtual environment is activated:
   ```bash
   # Should see (venv) in prompt
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Check Python interpreter:
   ```bash
   which python  # Should show venv/bin/python
   ```

---

### Issue: Virtual environment not activating (Windows PowerShell)

**Symptoms**:
```powershell
PS> venv\Scripts\Activate.ps1
... cannot be loaded because running scripts is disabled ...
```

**Solution**:
```powershell
# Allow script execution for current user
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try again
venv\Scripts\Activate.ps1
```

---

## Runtime Issues

### Issue: "Address already in use" when starting servers

**Symptoms**:
```
OSError: [Errno 48] Address already in use
```

**Solutions**:
1. Check if ports are in use:
   ```bash
   # macOS/Linux
   lsof -i :8765  # WebSocket port
   lsof -i :8080  # Dashboard port

   # Windows
   netstat -ano | findstr :8765
   ```

2. Kill existing process:
   ```bash
   # macOS/Linux
   kill -9 <PID>

   # Windows
   taskkill /PID <PID> /F
   ```

3. Use different ports:
   ```python
   components = initialize_observability(
       websocket_port=8766,  # Different port
       dashboard_port=8081
   )
   ```

---

### Issue: Dashboard not loading in browser

**Symptoms**:
- Browser shows "Unable to connect"
- Dashboard URL doesn't open

**Solutions**:
1. Verify server is running:
   ```bash
   # Check terminal for:
   # "Dashboard server started: http://localhost:8080"
   ```

2. Check correct URL:
   ```
   http://localhost:8080  ✅
   https://localhost:8080 ❌ (not HTTPS!)
   ```

3. Try different browser (Chrome, Firefox, Safari)

4. Check firewall settings:
   ```bash
   # Temporarily disable firewall (testing only!)
   # Then re-enable after testing
   ```

---

### Issue: WebSocket connection failed

**Symptoms**:
```
WebSocket connection to 'ws://localhost:8765' failed
```

**Solutions**:
1. Verify WebSocket server started:
   ```python
   monitor = components['monitor']
   await monitor.start()  # Must call this!
   ```

2. Check browser console for errors (F12 → Console tab)

3. Verify correct WebSocket URL:
   ```javascript
   ws://localhost:8765  ✅
   wss://localhost:8765 ❌ (not WSS!)
   ```

4. Check port isn't blocked by firewall

---

### Issue: Events not appearing in dashboard

**Symptoms**:
- Dashboard shows "Connected" but no events appear
- Event count stays at 0

**Solutions**:
1. Verify events are being published:
   ```python
   # Add debug logging
   import logging
   logging.basicConfig(level=logging.DEBUG)

   # Should see: "Publishing event: AGENT_INVOKED"
   ```

2. Check auto-subscribe is enabled:
   ```python
   components = initialize_observability(
       auto_subscribe=True  # Must be True!
   )
   ```

3. Manually verify subscription:
   ```python
   from src.observability import get_realtime_monitor

   monitor = get_realtime_monitor()
   print(f"Subscribers: {len(monitor.subscribers)}")
   # Should be > 0
   ```

---

### Issue: "RuntimeError: Event loop is closed"

**Symptoms**:
```python
RuntimeError: Event loop is closed
```

**Solutions**:
1. Ensure proper shutdown:
   ```python
   # ✅ Correct
   try:
       await run_app()
   finally:
       await monitor.stop()  # Async stop
       shutdown_observability()

   # ❌ Wrong
   monitor.stop()  # Missing await!
   ```

2. Don't reuse closed event loop:
   ```python
   # ✅ Create new loop for each run
   asyncio.run(main())

   # ❌ Don't reuse loop
   loop = asyncio.get_event_loop()
   loop.run_until_complete(main())
   loop.close()
   loop.run_until_complete(main())  # Error!
   ```

---

## Performance Issues

### Issue: Dashboard slow or laggy

**Symptoms**:
- Dashboard updates slowly
- Browser becomes unresponsive
- High CPU usage

**Solutions**:
1. Reduce event volume:
   ```python
   # Sample events (only send 10%)
   import random
   if random.random() < 0.1:
       await bus.publish(event)
   ```

2. Filter unnecessary events:
   ```python
   # Don't subscribe to all events
   bus.subscribe("*", handler)  # ❌ Too many

   # Subscribe to specific types
   bus.subscribe(AGENT_INVOKED, handler)      # ✅
   bus.subscribe(AGENT_COMPLETED, handler)    # ✅
   ```

3. Increase browser performance:
   - Close other tabs
   - Use Chrome/Firefox (better WebSocket support)
   - Disable browser extensions

---

### Issue: High memory usage

**Symptoms**:
- Python process using lots of RAM
- System becomes slow

**Solutions**:
1. Limit metrics window size:
   ```python
   components = initialize_observability(
       max_records=1000  # Reduce from default 10000
   )
   ```

2. Clear old workflows:
   ```python
   fleet = get_fleet_monitor()
   # Periodically clear completed workflows
   if len(fleet.workflow_history) > 100:
       fleet.workflow_history.clear()
   ```

---

## Development Issues

### Issue: "SyntaxError: invalid syntax" with async/await

**Symptoms**:
```python
SyntaxError: 'await' outside async function
```

**Solutions**:
1. Ensure function is async:
   ```python
   # ✅ Correct
   async def my_function():
       await bus.publish(event)

   # ❌ Wrong
   def my_function():  # Not async!
       await bus.publish(event)
   ```

2. Call async functions correctly:
   ```python
   # ✅ From async context
   async def caller():
       await my_async_function()

   # ✅ From sync context
   asyncio.run(my_async_function())

   # ❌ Wrong
   my_async_function()  # Returns coroutine, doesn't run!
   ```

---

### Issue: "TypeError: object dict can't be used in 'await' expression"

**Symptoms**:
```python
TypeError: object dict can't be used in 'await' expression
```

**Solutions**:
1. Don't await non-coroutines:
   ```python
   # ✅ Correct
   data = {"key": "value"}  # No await!

   # ❌ Wrong
   data = await {"key": "value"}  # Can't await dict!
   ```

2. Verify function is async:
   ```python
   # ✅ Can await
   result = await async_function()

   # ❌ Can't await
   result = await sync_function()  # Not async!
   ```

---

## Exercise-Specific Issues

### Issue: Exercise script errors with "cannot import"

**Symptoms**:
```python
ImportError: cannot import name 'Event' from 'src.core.event_bus'
```

**Solutions**:
1. Run from correct directory:
   ```bash
   # ✅ Run from project root
   cd subAgentTracking-training
   python exercises/exercise_01_install.py

   # ❌ Don't run from exercises directory
   cd exercises
   python exercise_01_install.py  # Wrong directory!
   ```

2. Verify project structure:
   ```bash
   # Should have:
   subAgentTracking-training/
   ├── exercises/
   ├── tutorials/
   └── (parent has src/ directory)
   ```

---

### Issue: Exercise can't create log files

**Symptoms**:
```
PermissionError: [Errno 13] Permission denied: '.claude/training_logs/...'
```

**Solutions**:
1. Create directory manually:
   ```bash
   mkdir -p .claude/training_logs
   ```

2. Check permissions:
   ```bash
   ls -la .claude/
   # Should be writable
   ```

3. Run with appropriate permissions:
   ```bash
   # macOS/Linux - check ownership
   ls -la .claude/
   chown -R $USER .claude/
   ```

---

## Getting More Help

### Enable Debug Logging

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Now all components will log detailed information
```

### Check Component Status

```python
from src.observability import get_observability_stats

stats = get_observability_stats()
print(f"Monitor active: {stats['monitor'] is not None}")
print(f"Aggregator active: {stats['aggregator'] is not None}")
print(f"Total events: {stats['metrics']['cumulative']['total_events']}")
```

### Minimal Reproduction

Create minimal test case:

```python
import asyncio
from src.core.event_bus import Event, get_event_bus
from datetime import datetime

async def minimal_test():
    bus = get_event_bus()
    event = Event(
        event_type="TEST",
        timestamp=datetime.utcnow(),
        payload={"test": True}
    )
    await bus.publish(event)
    print("✅ Basic event system works!")

asyncio.run(minimal_test())
```

---

## Still Having Issues?

1. **Check Python version**: Must be 3.10+
   ```bash
   python --version
   ```

2. **Verify dependencies**:
   ```bash
   pip list | grep websockets
   pip list | grep aiofiles
   ```

3. **Review relevant tutorial module** for step-by-step guidance

4. **Check example code** in `../subAgentTracking/examples/`

5. **Review test files** in `../subAgentTracking/tests/` for working examples

---

**Remember**: Most issues are due to:
- Virtual environment not activated
- Running from wrong directory
- Missing `await` on async functions
- Port conflicts

Double-check these common causes first!
