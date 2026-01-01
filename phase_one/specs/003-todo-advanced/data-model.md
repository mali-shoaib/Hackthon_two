# Data Model: Todo App Advanced Features

**Feature**: 003-todo-advanced
**Date**: 2025-12-31
**Purpose**: Define entities, attributes, relationships, and validation rules for due dates, recurring tasks, and reminders

## Entities

### 1. Task (Extended from 002-todo-organization)

**Purpose**: Represents a todo item with deadline and recurrence capabilities

**Attributes**:

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| id | int | Yes | Auto-generated | Unique task identifier (monotonically increasing, never reused) |
| title | str | Yes | - | Task title (1-200 characters, non-empty after strip) |
| description | str | No | "" | Task description (optional, can be empty string) |
| is_complete | bool | Yes | False | Completion status (True = done, False = pending) |
| priority | Priority | Yes | Priority.MEDIUM | Urgency level (from 002-todo-organization) |
| tags | Set[str] | Yes | set() | Category labels (from 002-todo-organization, lowercase, validated) |
| created_at | datetime | Yes | datetime.now() | Creation timestamp (from 002-todo-organization) |
| **due_date** | **str** | **No** | **None** | **Deadline in YYYY-MM-DD format (ISO 8601)** |
| **recurrence** | **Recurrence** | **No** | **None** | **Repetition pattern (DAILY, WEEKLY, MONTHLY, or None)** |

**New Attributes** (this feature):
- `due_date`: Optional deadline for task completion
  - Format: YYYY-MM-DD (e.g., "2025-12-31")
  - Validation: Must be valid date (checked with `date.fromisoformat()`)
  - Can be in past (immediately becomes overdue)
  - Can be None (task has no deadline)
- `recurrence`: Optional repetition pattern
  - Type: Recurrence enum or None
  - When task completed: Auto-creates next occurrence if recurrence is set
  - None means one-time task (no auto-creation)

**Methods** (new for this feature):

```python
def is_overdue(self, today: date = None) -> bool:
    """Check if task is overdue.

    Args:
        today: Current date (defaults to date.today())

    Returns:
        True if task has due_date, is incomplete, and due_date < today
        False otherwise
    """

def create_next_occurrence(self) -> 'Task':
    """Create next instance of recurring task.

    Returns:
        New Task instance with:
        - Same title, description, priority, tags, recurrence
        - New id (auto-generated)
        - is_complete = False
        - due_date calculated based on recurrence pattern
        - created_at = now

    Raises:
        ValueError: If recurrence is None (not a recurring task)
    """

def calculate_next_due_date(self) -> date:
    """Calculate next due date based on recurrence pattern.

    Returns:
        Next due date:
        - DAILY: current due_date + 1 day
        - WEEKLY: current due_date + 7 days
        - MONTHLY: same day next month (clamped to last valid day)

    Raises:
        ValueError: If recurrence is None or due_date is None
    """
```

**State Transitions**:
- Task created → is_complete = False
- Task toggled → is_complete = not is_complete
- If recurring and toggled to complete → create_next_occurrence() called, new instance created
- Overdue status → calculated dynamically (not stored)

---

### 2. Recurrence (New Enum)

**Purpose**: Type-safe representation of task repetition patterns

**Values**:

| Value | Enum Name | Display String | Next Occurrence Calculation |
|-------|-----------|----------------|----------------------------|
| None | - | "" (no indicator) | N/A (one-time task) |
| DAILY | Recurrence.DAILY | "Daily" | current_date + 1 day |
| WEEKLY | Recurrence.WEEKLY | "Weekly" | current_date + 7 days |
| MONTHLY | Recurrence.MONTHLY | "Monthly" | same day next month (clamped) |

**Implementation**:
```python
from enum import Enum

class Recurrence(Enum):
    """Task recurrence patterns for automated rescheduling."""
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
    # NONE is represented by None (no enum value)
```

**Validation Rules**:
- Input strings "daily", "weekly", "monthly" (case-insensitive) map to enum
- Input string "none" or "" or None maps to None (no recurrence)
- Invalid values rejected with error: "Invalid recurrence. Choose: daily, weekly, monthly, none"

---

### 3. Reminder (Calculated View - Not Stored)

**Purpose**: Aggregated view of tasks requiring user attention

**Attributes** (calculated, not stored):

| Attribute | Type | Calculation |
|-----------|------|-------------|
| overdue_tasks | List[Task] | Tasks where is_overdue() = True |
| due_today_tasks | List[Task] | Tasks where due_date = today and is_complete = False |
| due_soon_tasks | List[Task] | Tasks where today < due_date <= today + 3 days and is_complete = False |
| overdue_count | int | len(overdue_tasks) |
| due_today_count | int | len(due_today_tasks) |
| due_soon_count | int | len(due_soon_tasks) |

**Display Logic**:
- If all counts = 0: Display nothing (skip reminder)
- If overdue_count ≤ 5: Show task titles + due dates
- If overdue_count > 5: Show count only
- Always show counts for due_today and due_soon

**Example Output**:
```text
⚠ REMINDERS:
  - 2 overdue tasks
  - 1 task due today
  - 3 tasks due within 3 days

Overdue details:
  - Submit report (Due: 2025-12-25)
  - Review PR (Due: 2025-12-28)
```

---

## Relationships

### Task → Recurrence
- **Type**: Optional association (0..1)
- **Direction**: Task has-a Recurrence (or None)
- **Lifecycle**: Set at creation or update, can be removed by setting to None
- **Constraint**: Task with recurrence should typically have due_date (but not enforced)

### Task → Next Occurrence
- **Type**: No direct relationship (independent instances)
- **Behavior**: Completing recurring task creates new Task instance
- **Linking**: No parent-child relationship maintained (each instance is independent)
- **Rationale**: Simplicity - no history tracking, no cascade deletes, each occurrence is standalone

---

## Validation Rules

### VR-D1: Due Date Format
- **Rule**: If due_date is not None, it MUST be valid YYYY-MM-DD format
- **Validation**: `date.fromisoformat(due_date)` must succeed
- **Error**: "Invalid date format. Use YYYY-MM-DD"
- **Examples**:
  - ✅ "2025-12-31"
  - ✅ "2024-02-29" (valid leap year)
  - ❌ "31-12-2025" (wrong format)
  - ❌ "2025-02-30" (invalid date)
  - ❌ "tomorrow" (not YYYY-MM-DD)

### VR-D2: Due Date Can Be Past
- **Rule**: due_date can be earlier than current date (becomes immediately overdue)
- **Rationale**: Users may need to track already-missed deadlines
- **Example**: Creating task on 2025-12-31 with due_date "2025-12-25" is allowed

### VR-R1: Recurrence Value
- **Rule**: recurrence MUST be None or one of Recurrence enum values
- **Validation**: String input converted to enum or None
- **Error**: "Invalid recurrence. Choose: daily, weekly, monthly, none"
- **Case-insensitive**: "DAILY", "daily", "Daily" all map to Recurrence.DAILY

### VR-R2: Recurring Task Requires Due Date for Calculation
- **Rule**: If recurrence is set, due_date should exist for meaningful next occurrence
- **Behavior**: If recurrence set but no due_date, use completion date as basis for next due date
- **Example**: Recurring task "Daily standup" with no due_date → when completed on 2025-12-30, next occurrence has due_date "2025-12-31"

### VR-R3: Next Occurrence Inherits Attributes
- **Rule**: create_next_occurrence() MUST copy: title, description, priority, tags, recurrence
- **Rule**: create_next_occurrence() MUST reset: is_complete = False, new id, created_at = now
- **Rule**: create_next_occurrence() MUST calculate: due_date based on recurrence pattern

### VR-R4: Monthly Recurrence Edge Cases
- **Rule**: Monthly recurrence MUST handle month-end dates correctly
- **Behavior**: Clamp to last valid day of target month
- **Examples**:
  - Jan 31 → Feb 28 (or 29 in leap year)
  - May 31 → Jun 30
  - Aug 31 → Sep 30
  - Dec 31 → Jan 31 (next year)

---

## Backward Compatibility

### With 001-todo-basic
- ✅ All existing Task fields preserved
- ✅ due_date and recurrence are optional (default to None)
- ✅ Tasks without due_date/recurrence behave identically to 001 tasks
- ✅ Display format for tasks without due_date unchanged

### With 002-todo-organization
- ✅ priority and tags fields fully compatible
- ✅ New display format includes due_date and recurrence only when set
- ✅ Example: Task with priority and due_date shows "[HIG] Title Due: 2025-12-31"

### Migration
- **No migration required**: Existing tasks have due_date = None, recurrence = None by default
- **Existing tests**: Should pass unchanged (backward compatibility validated)

---

## Performance Considerations

### Overdue Detection
- **Calculation**: O(1) per task (simple date comparison)
- **Frequency**: Every task display (acceptable for <1000 tasks)
- **Optimization**: None needed (meets <100ms per operation requirement)

### Recurrence Calculation
- **Complexity**: O(1) per completion (date arithmetic)
- **Edge cases**: Month-end clamping adds ~5 operations (calendar.monthrange)
- **Meets requirement**: <1 second for 100% of recurring completions (SC-003)

### Reminder Queries
- **Complexity**: O(n) single pass through all tasks
- **Frequency**: Once per app startup
- **Optimization**: Filter early (skip complete tasks), calculate dates once
- **Meets requirement**: <2 seconds for 100 tasks (SC-004)

---

## Example Task Instances

### Task 1: Simple Due Date (No Recurrence)
```python
Task(
    id=1,
    title="Submit report",
    description="Q4 financial summary",
    is_complete=False,
    priority=Priority.HIGH,
    tags={"work", "finance"},
    created_at=datetime(2025, 12, 20),
    due_date="2025-12-31",
    recurrence=None
)
```
**Display**: `[1] [ ] [HIG] Submit report #finance #work Due: 2025-12-31 - Q4 financial summary`
**If overdue**: `!OVERDUE! [1] [ ] [HIG] Submit report #finance #work Due: 2025-12-31 - Q4 financial summary`

### Task 2: Recurring Task (Daily)
```python
Task(
    id=5,
    title="Daily standup",
    description="Team sync",
    is_complete=False,
    priority=Priority.MEDIUM,
    tags={"work", "meeting"},
    created_at=datetime(2025, 12, 30),
    due_date="2025-12-30",
    recurrence=Recurrence.DAILY
)
```
**Display**: `[5] [ ] [MED] Daily standup #meeting #work ↻ Daily Due: 2025-12-30 - Team sync`
**After completion**: New task created with id=10, due_date="2025-12-31", same other attributes

### Task 3: Recurring Task (Monthly, Edge Case)
```python
Task(
    id=8,
    title="Monthly rent",
    description="Pay landlord",
    is_complete=False,
    priority=Priority.HIGH,
    tags={"personal", "finance"},
    created_at=datetime(2025, 1, 31),
    due_date="2025-01-31",
    recurrence=Recurrence.MONTHLY
)
```
**Next occurrence due_date**: "2025-02-28" (clamped from 31 to last day of Feb)
**Following occurrence**: "2025-03-31" (back to 31st in March)
