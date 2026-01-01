# Task Service API Contract: Advanced Features

**Feature**: 003-todo-advanced
**Date**: 2025-12-31
**Purpose**: Define method signatures and behavior contracts for due dates, recurring tasks, and reminders

## TaskRepository (Storage Layer)

### Existing Methods (from 001 + 002)
- `add(title, description, priority, tags) → Task`
- `get(task_id) → Task`
- `get_all() → List[Task]`
- `update(task_id, title, description, priority) → Task`
- `delete(task_id) → None`
- `toggle_complete(task_id) → Task`
- `search(keyword) → List[Task]`
- `filter_by_priority(priority) → List[Task]`
- `filter_by_tag(tag) → List[Task]`
- `sort_by_priority() → List[Task]`
- `sort_by_date() → List[Task]`

### New/Extended Methods (this feature)

#### 1. add() - EXTENDED

```python
def add(
    self,
    title: str,
    description: str = "",
    priority: Priority = Priority.MEDIUM,
    tags: Optional[Set[str]] = None,
    due_date: Optional[str] = None,          # NEW PARAMETER
    recurrence: Optional[Recurrence] = None  # NEW PARAMETER
) -> Task:
    """Add new task with optional due date and recurrence.

    Args:
        title: Task title (required, non-empty)
        description: Task description (optional)
        priority: Priority level (defaults to MEDIUM)
        tags: Category tags (optional, defaults to empty set)
        due_date: Deadline in YYYY-MM-DD format (optional)
        recurrence: Repetition pattern (optional, defaults to None)

    Returns:
        Created Task instance with auto-generated ID

    Raises:
        ValueError: If title empty or due_date invalid format
    """
```

#### 2. update() - EXTENDED

```python
def update(
    self,
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    priority: Optional[Priority] = None,
    due_date: Optional[str] = None,          # NEW PARAMETER
    recurrence: Optional[Recurrence] = None  # NEW PARAMETER
) -> Task:
    """Update task attributes including due date and recurrence.

    Args:
        task_id: ID of task to update
        title: New title (None = no change)
        description: New description (None = no change)
        priority: New priority (None = no change)
        due_date: New due date or "" to clear (None = no change)
        recurrence: New recurrence or Recurrence.NONE to clear (None = no change)

    Returns:
        Updated Task instance

    Raises:
        KeyError: If task_id not found
        ValueError: If due_date invalid format
    """
```

#### 3. toggle_complete() - EXTENDED

```python
def toggle_complete(self, task_id: int) -> Task:
    """Toggle task completion and handle recurring task auto-creation.

    Args:
        task_id: ID of task to toggle

    Returns:
        The toggled Task instance (still exists even if recurring)

    Side Effects:
        - If task has recurrence and is toggled to complete:
          - Creates new Task instance with next occurrence
          - New task has new ID, calculated due_date, is_complete=False
          - Original task remains complete

    Raises:
        KeyError: If task_id not found

    Example:
        task = repo.toggle_complete(5)  # Task 5: "Daily standup", due 2025-12-30
        # task.is_complete = True
        # New task created: Task 10, due 2025-12-31, is_complete = False
    """
```

#### 4. get_overdue() - NEW

```python
def get_overdue(self, today: Optional[date] = None) -> List[Task]:
    """Get all incomplete tasks that are overdue.

    Args:
        today: Reference date (defaults to date.today())

    Returns:
        List of Tasks where:
        - is_complete = False
        - due_date is not None
        - due_date < today

    Performance:
        O(n) single pass through all tasks
    """
```

#### 5. get_due_today() - NEW

```python
def get_due_today(self, today: Optional[date] = None) -> List[Task]:
    """Get all incomplete tasks due today.

    Args:
        today: Reference date (defaults to date.today())

    Returns:
        List of Tasks where:
        - is_complete = False
        - due_date = today

    Performance:
        O(n) single pass through all tasks
    """
```

#### 6. get_due_soon() - NEW

```python
def get_due_soon(
    self,
    days: int = 3,
    today: Optional[date] = None
) -> List[Task]:
    """Get all incomplete tasks due within specified days.

    Args:
        days: Number of days to look ahead (default 3)
        today: Reference date (defaults to date.today())

    Returns:
        List of Tasks where:
        - is_complete = False
        - due_date is not None
        - today < due_date <= today + days

    Performance:
        O(n) single pass through all tasks
    """
```

---

## Task (Domain Model)

### Existing Methods (from 001 + 002)
- `__init__(id, title, description, is_complete, priority, tags, created_at)`
- `toggle_complete() → None`
- `add_tag(tag) → None`
- `remove_tag(tag) → None`
- `has_tag(tag) → bool`

### New/Extended Methods (this feature)

#### 1. __init__() - EXTENDED

```python
def __init__(
    self,
    id: int,
    title: str,
    description: str = "",
    is_complete: bool = False,
    priority: Priority = Priority.MEDIUM,
    tags: Optional[Set[str]] = None,
    created_at: Optional[datetime] = None,
    due_date: Optional[str] = None,          # NEW PARAMETER
    recurrence: Optional[Recurrence] = None  # NEW PARAMETER
):
    """Initialize Task with optional due date and recurrence.

    Args:
        due_date: Deadline in YYYY-MM-DD format (optional)
        recurrence: Repetition pattern (optional)
        (other args same as existing)

    Raises:
        ValueError: If title empty or due_date invalid format
    """
```

#### 2. is_overdue() - NEW

```python
def is_overdue(self, today: Optional[date] = None) -> bool:
    """Check if task is overdue.

    Args:
        today: Reference date (defaults to date.today())

    Returns:
        True if all conditions met:
        - due_date is not None
        - is_complete = False
        - due_date < today

    Example:
        task = Task(..., due_date="2025-12-25", is_complete=False)
        task.is_overdue(date(2025, 12, 26))  # True
        task.is_overdue(date(2025, 12, 24))  # False
    """
```

#### 3. create_next_occurrence() - NEW

```python
def create_next_occurrence(self, next_id: int) -> 'Task':
    """Create next instance of recurring task.

    Args:
        next_id: ID for new task instance

    Returns:
        New Task instance with:
        - Copied: title, description, priority, tags, recurrence
        - New: id (next_id), created_at (now), is_complete (False)
        - Calculated: due_date (based on recurrence pattern)

    Raises:
        ValueError: If recurrence is None (not a recurring task)

    Example:
        original = Task(..., due_date="2025-12-30", recurrence=Recurrence.DAILY)
        next_task = original.create_next_occurrence(next_id=10)
        # next_task.due_date = "2025-12-31"
    """
```

#### 4. calculate_next_due_date() - NEW

```python
def calculate_next_due_date(self) -> str:
    """Calculate next due date based on recurrence pattern.

    Returns:
        Next due date in YYYY-MM-DD format:
        - DAILY: current due_date + 1 day
        - WEEKLY: current due_date + 7 days
        - MONTHLY: same day next month (clamped to last valid day)

    Raises:
        ValueError: If recurrence is None or due_date is None

    Examples:
        # Daily
        task.due_date = "2025-12-30"
        task.recurrence = Recurrence.DAILY
        task.calculate_next_due_date()  # "2025-12-31"

        # Monthly edge case
        task.due_date = "2025-01-31"
        task.recurrence = Recurrence.MONTHLY
        task.calculate_next_due_date()  # "2025-02-28" (or "2025-02-29" in leap year)
    """
```

---

## Validators (UI Layer)

### Existing Validators (from 002)
- `is_valid_tag(tag) → bool`
- `parse_priority(input_str) → Optional[Priority]`
- `validate_tag_format(tag) → str`

### New Validators (this feature)

#### 1. validate_due_date() - NEW

```python
def validate_due_date(date_str: str) -> date:
    """Validate and parse due date in YYYY-MM-DD format.

    Args:
        date_str: Date string to validate

    Returns:
        Parsed date object

    Raises:
        ValueError: If format invalid or date doesn't exist
        Error message: "Invalid date format. Use YYYY-MM-DD"

    Examples:
        validate_due_date("2025-12-31")  # date(2025, 12, 31)
        validate_due_date("2025-02-30")  # ValueError (invalid date)
        validate_due_date("31-12-2025")  # ValueError (wrong format)
    """
```

#### 2. parse_recurrence() - NEW

```python
def parse_recurrence(input_str: str) -> Optional[Recurrence]:
    """Parse recurrence string to Recurrence enum (case-insensitive).

    Args:
        input_str: Recurrence string from user input

    Returns:
        Recurrence enum value if valid, None if "none" or empty

    Accepts:
        - "daily", "DAILY", "Daily" → Recurrence.DAILY
        - "weekly", "WEEKLY", "Weekly" → Recurrence.WEEKLY
        - "monthly", "MONTHLY", "Monthly" → Recurrence.MONTHLY
        - "none", "NONE", "", None → None

    Returns None for invalid input (caller decides error handling)

    Example:
        parse_recurrence("daily")    # Recurrence.DAILY
        parse_recurrence("WEEKLY")   # Recurrence.WEEKLY
        parse_recurrence("none")     # None
        parse_recurrence("yearly")   # None (invalid)
    """
```

#### 3. validate_recurrence() - NEW

```python
def validate_recurrence(input_str: str) -> Optional[Recurrence]:
    """Validate and parse recurrence, raising error if invalid.

    Args:
        input_str: Recurrence string to validate

    Returns:
        Recurrence enum value or None if "none"

    Raises:
        ValueError: If recurrence invalid
        Error message: "Invalid recurrence. Choose: daily, weekly, monthly, none"

    Example:
        validate_recurrence("daily")   # Recurrence.DAILY
        validate_recurrence("yearly")  # ValueError
    """
```

---

## Formatters (UI Layer)

### Existing Formatters (from 001 + 002)
- `format_task_list(tasks) → str`
- `format_task_list_detailed(tasks) → str` (with priority and tags)
- `format_message(message, is_error) → str`

### New Formatters (this feature)

#### 1. format_task_list_detailed() - EXTENDED

```python
def format_task_list_detailed(tasks: List[Task], today: Optional[date] = None) -> str:
    """Format task list with priority, tags, due date, and recurrence.

    Args:
        tasks: List of tasks to format
        today: Reference date for overdue detection (defaults to date.today())

    Returns:
        Formatted string with one task per line:
        - Overdue: "!OVERDUE! [ID] [ ] [PRI] Title #tags ↻ Recurrence Due: YYYY-MM-DD"
        - Normal: "[ID] [ ] [PRI] Title #tags ↻ Recurrence Due: YYYY-MM-DD"
        - No due date: Omit "Due: ..." part
        - No recurrence: Omit "↻ ..." part

    Example:
        !OVERDUE! [1] [ ] [HIG] Submit report #work Due: 2025-12-25
        [2] [✔] [MED] Daily standup #meeting ↻ Daily Due: 2025-12-30
        [3] [ ] [LOW] Read docs #learning
    """
```

#### 2. format_reminder_summary() - NEW

```python
def format_reminder_summary(
    overdue_tasks: List[Task],
    due_today_tasks: List[Task],
    due_soon_tasks: List[Task]
) -> str:
    """Format reminder summary for startup display.

    Args:
        overdue_tasks: Tasks past due date
        due_today_tasks: Tasks due today
        due_soon_tasks: Tasks due within 3 days (excluding today)

    Returns:
        Formatted reminder string:
        - Empty string if all lists empty (no reminders)
        - Count-based summary with optional detail for overdue

    Format:
        ⚠ REMINDERS:
          - X overdue tasks
          - Y tasks due today
          - Z tasks due within 3 days

        Overdue details: (only if ≤5 overdue)
          - Task title (Due: YYYY-MM-DD)
          - ...

    Example (many overdue):
        ⚠ REMINDERS:
          - 15 overdue tasks
          - 2 tasks due today
          - 5 tasks due within 3 days

    Example (few overdue):
        ⚠ REMINDERS:
          - 2 overdue tasks
          - 1 task due today

        Overdue details:
          - Submit report (Due: 2025-12-25)
          - Review PR (Due: 2025-12-28)
    """
```

---

## Command Interface (Console Parsing)

### Existing Commands (from 001 + 002)
- `parse_add_command(args) → (title, description, priority, tags)`
- `parse_update_command(args) → (task_id, title, description, priority, add_tags, remove_tags)`

### Extended Commands (this feature)

#### 1. parse_add_command() - EXTENDED

```python
def parse_add_command(args_string: str) -> Tuple[str, str, str, List[str], str, str]:
    """Parse add command arguments including due date and recurrence.

    Args:
        args_string: User input after "add" command

    Returns:
        Tuple of (title, description, priority, tags, due_date, recurrence)
        - title: First word
        - description: Text after "description" keyword or empty
        - priority: Text after "priority" keyword or "medium"
        - tags: Comma-separated list after "tags" keyword or []
        - due_date: Text after "due" keyword or "" (empty means None)
        - recurrence: Text after "recurrence" keyword or "" (empty means None)

    Example:
        parse_add_command("Report description Q4 priority high due 2025-12-31 recurrence monthly")
        # ("Report", "Q4", "high", [], "2025-12-31", "monthly")
    """
```

#### 2. parse_update_command() - EXTENDED

```python
def parse_update_command(args_string: str) -> Tuple[
    Optional[int],
    Optional[str],
    Optional[str],
    Optional[str],
    Optional[List[str]],
    Optional[List[str]],
    Optional[str],      # NEW: due_date
    Optional[str]       # NEW: recurrence
]:
    """Parse update command arguments including due date and recurrence.

    Returns:
        Tuple of (task_id, title, description, priority, add_tags, remove_tags, due_date, recurrence)
        - due_date: "" to clear, None to keep unchanged
        - recurrence: "none" to clear, None to keep unchanged

    Example:
        parse_update_command("5 due 2025-12-31 recurrence daily")
        # (5, None, None, None, None, None, "2025-12-31", "daily")
    """
```

---

## Error Handling

All methods follow consistent error handling:

**ValueError**: Invalid input format (due_date, recurrence, title)
- Due date: "Invalid date format. Use YYYY-MM-DD"
- Recurrence: "Invalid recurrence. Choose: daily, weekly, monthly, none"
- Recurring creation: "Cannot create next occurrence: task is not recurring"

**KeyError**: Task not found
- Message: "Task {id} not found"

**No exceptions**: Valid operations always succeed
- Adding task with valid inputs
- Updating task with None (no change)
- Toggling task (even non-recurring)

---

## Performance Contracts

All methods meet performance requirements from spec:

| Operation | Complexity | Max Time | Success Criteria |
|-----------|------------|----------|------------------|
| add() | O(1) | <100ms | SC-001 (set due date <10s total) |
| toggle_complete() | O(1) | <1s | SC-003 (recurrence auto-gen <1s) |
| get_overdue() | O(n) | <100ms for 100 tasks | FR-027 (real-time status) |
| get_due_soon() | O(n) | <2s for 100 tasks | SC-004 (reminder display <2s) |
| calculate_next_due_date() | O(1) | <1ms | SC-008 (100% edge case accuracy) |
