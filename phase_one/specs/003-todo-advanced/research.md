# Phase 0: Research - Todo App Advanced Features

**Feature**: 003-todo-advanced
**Date**: 2025-12-31
**Purpose**: Resolve unknowns from Technical Context and establish concrete implementation decisions

## Research Questions

### 1. Date Validation Best Practices

**Question**: What is the best approach for validating YYYY-MM-DD format in Python?

**Options Investigated**:
1. `datetime.strptime(date_str, "%Y-%m-%d")` - Traditional parsing
2. `date.fromisoformat(date_str)` - ISO 8601 parser (Python 3.7+)
3. Regex pattern `^\d{4}-\d{2}-\d{2}$` then validation

**Decision**: Use `date.fromisoformat()` with try/except (Option 2)

**Rationale**:
- Built-in ISO 8601 support (matches our YYYY-MM-DD requirement exactly)
- Validates both format AND date validity (rejects "2025-02-30")
- Cleaner than strptime (no format string)
- Faster than regex + manual validation
- Returns date object ready for comparisons

**Implementation**:
```python
from datetime import date

def validate_due_date(date_str: str) -> date:
    """Validate and parse YYYY-MM-DD format.

    Raises:
        ValueError: If format invalid or date doesn't exist
    """
    try:
        return date.fromisoformat(date_str)
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD")
```

---

### 2. Recurrence Calculation Edge Cases

**Question**: What are all edge cases for monthly recurrence, especially month-end dates?

**Edge Cases Identified**:

| Start Date | Next Occurrence | Challenge |
|------------|----------------|-----------|
| Jan 31 | Feb 28 (or 29) | February has fewer days |
| Feb 28 (non-leap) | Mar 28 | Standard case |
| Feb 29 (leap) | Mar 29 | Leap year handling |
| May 31 | Jun 30 | June has 30 days |
| Aug 31 | Sep 30 | September has 30 days |
| Dec 31 | Jan 31 | Year rollover |

**Decision**: Clamp to last valid day of target month

**Algorithm**:
```python
import calendar
from datetime import date, timedelta

def calculate_next_monthly(current_date: date) -> date:
    """Calculate next monthly occurrence, handling month-end edge cases.

    Example: Jan 31 → Feb 28/29 (clamped to last day of February)
    """
    # Increment month
    next_month = current_date.month + 1
    next_year = current_date.year

    if next_month > 12:
        next_month = 1
        next_year += 1

    # Get last day of target month
    last_day = calendar.monthrange(next_year, next_month)[1]

    # Clamp day to last valid day
    next_day = min(current_date.day, last_day)

    return date(next_year, next_month, next_day)
```

**Rationale**:
- Matches user expectation: "monthly bill on 31st" means "last day of every month"
- No external dependencies (uses standard library `calendar.monthrange`)
- Consistent behavior: always moves forward by one calendar month
- Testable: clear mapping of input → output for all edge cases

**Test Cases**:
- Jan 31, 2025 → Feb 28, 2025 (clamp from 31 to 28)
- Feb 28, 2025 → Mar 28, 2025 (standard)
- May 31, 2025 → Jun 30, 2025 (clamp from 31 to 30)
- Dec 31, 2025 → Jan 31, 2026 (year rollover)
- Feb 29, 2024 → Mar 29, 2024 (leap year)

---

### 3. Overdue Display Patterns

**Question**: How should overdue tasks be visually highlighted in console?

**Options Investigated**:
1. ANSI color codes (red text)
2. Text markers ("!OVERDUE!", "**OVERDUE**")
3. Unicode symbols ("⚠ OVERDUE", "🔴 OVERDUE")
4. Combination (red + text marker)

**Decision**: Text marker "!OVERDUE!" prefix (Option 2)

**Rationale**:
- **Cross-platform compatibility**: Works on all consoles (Windows CMD, PowerShell, Unix terminals)
- **No dependency on terminal capabilities**: ANSI colors not supported in all Windows consoles
- **Clear and unambiguous**: "!" symbol universally indicates urgency
- **Matches spec requirement**: FR-006 specifies "!OVERDUE!" prefix
- **Screen reader friendly**: Text markers are readable by accessibility tools

**Alternative considered**: Add ANSI red color as **enhancement** if terminal supports it (detected with `sys.stdout.isatty()` and `os.name`), but text marker is mandatory baseline.

**Implementation**:
```python
def format_task_with_overdue(task, today: date) -> str:
    """Format task with overdue indicator if applicable."""
    if task.due_date and task.due_date < today and not task.is_complete:
        return f"!OVERDUE! {task}"
    return str(task)
```

---

### 4. Reminder Summary Format

**Question**: What is the optimal format for displaying reminder summaries?

**Options Investigated**:
1. Count-based: "⚠ 2 overdue tasks, 1 due today"
2. List-based: "Overdue: Task A, Task B. Due today: Task C"
3. Detailed: Full task details for each reminder
4. Mixed: Counts + titles for overdue only

**Decision**: Count-based with optional detail for overdue (Option 1 + Option 4 hybrid)

**Rationale**:
- **Concise for many tasks**: If 15 tasks overdue, "⚠ 15 overdue tasks" is clearer than listing all
- **Actionable**: User knows how many tasks need attention
- **Fast to display**: <2 seconds even for 100 tasks (meets SC-004)
- **Matches spec examples**: FR-022 to FR-024 specify counts, FR-025 adds titles for overdue
- **Progressive disclosure**: Show counts, user can view list for details

**Format**:
```text
⚠ REMINDERS:
  - 2 overdue tasks
  - 1 task due today
  - 3 tasks due within 3 days

Overdue details:
  - Submit report (Due: 2025-12-25)
  - Review PR (Due: 2025-12-28)
```

**Implementation Logic**:
- If overdue count ≤ 5: Show titles + due dates
- If overdue count > 5: Show count only ("⚠ 15 overdue tasks")
- Always show counts for "due today" and "due within 3 days"
- If no reminders: Skip display entirely (FR-026)

---

## Consolidated Decisions

### Date Handling
- **Validation**: `date.fromisoformat()` for YYYY-MM-DD parsing
- **Comparison**: Direct date object comparison (`due_date < today`)
- **Storage**: String in YYYY-MM-DD format
- **Display**: "Due: YYYY-MM-DD" or "!OVERDUE! Due: YYYY-MM-DD"

### Recurrence Logic
- **Daily**: `current_date + timedelta(days=1)`
- **Weekly**: `current_date + timedelta(days=7)`
- **Monthly**: Custom clamping algorithm using `calendar.monthrange()`
- **Storage**: Enum (Recurrence.DAILY, WEEKLY, MONTHLY, NONE)

### Display Formatting
- **Overdue indicator**: "!OVERDUE!" text prefix (FR-006)
- **Recurrence indicator**: "↻ Daily" / "↻ Weekly" / "↻ Monthly" (FR-013)
- **Due date display**: "Due: 2025-12-31" appended to task display (FR-004)
- **Reminder summary**: Count-based with titles for overdue tasks if ≤5 (FR-022 to FR-025)

### Performance Optimization
- **Overdue detection**: Real-time calculation on display (negligible cost)
- **Reminder queries**: Single pass through task list (O(n))
- **Recurrence calculation**: <1ms per task (standard library date arithmetic)
- **Target**: <100ms per operation, <2s for 100-task reminder summary

---

## External References

None required. All decisions use Python standard library (datetime, calendar, timedelta).

---

## Open Questions for Phase 1

None. All unknowns resolved. Ready to proceed to Phase 1 design artifacts.
