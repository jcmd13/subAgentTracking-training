# Refactoring Project - Hands-On Application

Apply everything you've learned by refactoring legacy code with complete observability.

## 🎯 Project Goal

Take messy legacy code and:
1. Refactor it into clean, modular code
2. Add comprehensive observability
3. Monitor the refactoring process itself
4. Generate insights about the codebase

## 📁 Project Structure

```
refactoring-project/
├── README.md (this file)
├── legacy-code/          # Original messy code
│   ├── calculator.py     # Monolithic calculator
│   ├── data_processor.py # Inefficient data processing
│   └── utils.py          # Poorly organized utilities
├── refactored/           # Your improved versions
│   ├── calculator/       # Modular calculator
│   ├── data_processor/   # Efficient processing
│   └── utils/            # Organized utilities
├── tracking/             # Observability integration
│   └── refactor_monitor.py  # Monitor refactoring progress
└── solutions/            # Reference implementations
```

## 🚀 Getting Started

### Step 1: Review Legacy Code

```bash
# Read the legacy code
cat legacy-code/calculator.py
cat legacy-code/data_processor.py
cat legacy-code/utils.py
```

**Issues to identify**:
- Monolithic functions (too long)
- No error handling
- Repeated code
- No type hints
- Poor naming

### Step 2: Plan Your Refactoring

Create a refactoring plan with observability:

```python
# Example refactoring workflow
workflow_id = "refactor-calculator"

# Track the refactoring process
await bus.publish(Event(
    WORKFLOW_STARTED,
    payload={"workflow_id": workflow_id, "target": "calculator.py"}
))

# Each refactoring step is an "agent"
await bus.publish(Event(
    AGENT_INVOKED,
    payload={"agent": "extract-function", "reason": "Split calculate() into smaller functions"}
))

# Monitor progress, detect issues, generate insights
```

### Step 3: Refactor with Observability

Use the tracking monitor to:
- Track time spent on each module
- Count lines changed
- Measure improvement (complexity reduction)
- Detect issues (test failures, regressions)

### Step 4: Generate Refactoring Report

Create insights about the refactoring:
- Which modules took longest?
- Where were the biggest improvements?
- What patterns did you apply?
- What's the before/after comparison?

## 📝 Exercises

### Exercise 1: Refactor Calculator (Easy)

**Legacy**: `legacy-code/calculator.py`
- 150 lines, one big class
- No separation of concerns
- No error handling

**Your Task**:
1. Split into multiple modules
2. Add error handling
3. Add type hints
4. Track refactoring with events

**Success Criteria**:
- Modular design (operations, validation, formatting)
- All tests pass
- Complete observability

### Exercise 2: Refactor Data Processor (Medium)

**Legacy**: `legacy-code/data_processor.py`
- Inefficient algorithms
- No caching
- Repeated file I/O

**Your Task**:
1. Optimize algorithms
2. Add caching
3. Reduce I/O operations
4. Track performance improvements

**Success Criteria**:
- 50%+ performance improvement
- Detect inefficiencies with analytics
- Generate optimization insights

### Exercise 3: Refactor Utilities (Advanced)

**Legacy**: `legacy-code/utils.py`
- Unorganized helper functions
- No tests
- Unclear purpose

**Your Task**:
1. Organize into logical modules
2. Write tests
3. Document purpose
4. Track organizational improvements

**Success Criteria**:
- Clear module structure
- 80%+ test coverage
- Insights about code organization

## 🎓 Learning Objectives

By completing this project, you will:

1. ✅ Apply refactoring patterns in practice
2. ✅ Integrate observability into development workflow
3. ✅ Track progress with events and metrics
4. ✅ Use analytics to measure improvements
5. ✅ Generate insights about code quality
6. ✅ Create reports showing before/after comparison

## 📊 Observability Integration

### Track Refactoring Events

```python
# Start refactoring session
await bus.publish(Event(
    event_type="REFACTORING_STARTED",
    payload={
        "file": "calculator.py",
        "lines": 150,
        "complexity": "high"
    }
))

# Each refactoring action
await bus.publish(Event(
    event_type="FUNCTION_EXTRACTED",
    payload={
        "from": "calculate()",
        "to": "add(), subtract(), multiply()",
        "lines_reduced": 50
    }
))

# Refactoring completed
await bus.publish(Event(
    event_type="REFACTORING_COMPLETED",
    payload={
        "file": "calculator.py",
        "before_lines": 150,
        "after_lines": 100,
        "improvement": "33% reduction"
    }
))
```

### Monitor Progress

```python
from tracking.refactor_monitor import RefactorMonitor

monitor = RefactorMonitor()

# Track metrics
monitor.track_module("calculator", before_lines=150, after_lines=100)
monitor.track_complexity_reduction("calculator", before=15, after=8)
monitor.track_test_coverage("calculator", coverage=85.0)

# Generate report
report = monitor.generate_report()
print(report)
```

### Analyze Improvements

```python
from src.observability.analytics_engine import get_analytics_engine

# Analyze refactoring events
patterns = analytics_engine.analyze_events(refactoring_events)

# Detect patterns like:
# - Which modules took longest?
# - Where was biggest improvement?
# - Any regressions detected?
```

## ✅ Completion Checklist

**For Each Module**:
- [ ] Legacy code reviewed and issues identified
- [ ] Refactoring plan created
- [ ] Code refactored with improvements
- [ ] Tests written and passing
- [ ] Observability integrated
- [ ] Events published throughout process
- [ ] Metrics collected
- [ ] Insights generated
- [ ] Before/after comparison documented

**Final Deliverables**:
- [ ] All legacy code refactored
- [ ] Complete test suite
- [ ] Observability dashboard showing progress
- [ ] Analytics report with insights
- [ ] Refactoring summary document

## 🏆 Success Metrics

**Code Quality**:
- Lines of code reduced by 30%+
- Cyclomatic complexity reduced by 50%+
- Test coverage above 80%
- No regressions (all tests pass)

**Observability**:
- All refactoring steps tracked
- Complete metrics collected
- Insights generated for each module
- Comprehensive report created

## 💡 Tips

1. **Start small**: Begin with calculator (easiest)
2. **Track everything**: Publish events for every change
3. **Test frequently**: Run tests after each refactoring step
4. **Use analytics**: Let insights guide your refactoring
5. **Document**: Create before/after comparisons

## 🚀 Next Steps

1. Review `legacy-code/calculator.py`
2. Create your refactoring plan
3. Start coding in `refactored/calculator/`
4. Track progress with `tracking/refactor_monitor.py`
5. Generate insights and reports

**Good luck with your refactoring project!** 🎉

---

**Estimated Time**: 2-3 hours
**Difficulty**: Intermediate
**Prerequisites**: Completed Modules 1-7
