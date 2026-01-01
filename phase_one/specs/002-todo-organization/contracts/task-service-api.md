# Task Service API Contract

**Feature**: 002-todo-organization
**Date**: 2025-12-30
**Purpose**: Define interfaces for TaskRepository and Command layer to support organization features

## Overview

This contract specifies the API for task management operations including search, filter, and sort capabilities. All interfaces maintain backward compatibility with 001-todo-basic while adding new organizational features.

---

## TaskRepository Interface

**Module**: `src/storage/task_repository.py`
**Purpose**: Storage layer interface for task persistence and retrieval

### Existing Methods (from 001-todo-basic)

#### 1. add(task: Task) → None
Adds a new task to the repository.

**Parameters**:
- `task` (Task): Task entity to add

**Returns**: None

**Raises**:
- `ValueError`: If task ID already exists

**Preconditions**:
- Task must have unique ID
- Task must be valid (title not empty)

**Postconditions**:
- Task is stored in repository
- Task retrievable by ID

---

#### 2. get_by_id(task_id: int) → Optional[Task]
Retrieves a task by its ID.

**Parameters**:
- `task_id` (int): Unique task identifier

**Returns**:
- `Task`: If found
- `None`: If not found

**Raises**: None

**Complexity**: O(n) where n is number of tasks

---

#### 3. get_all() → List[Task]
Retrieves all tasks.

**Parameters**: None

**Returns**:
- `List[Task]`: All tasks in repository (may be empty)

**Raises**: None

**Postconditions**:
- Returns copy/view of tasks (modification doesn't affect repository)

---

#### 4. update(task: Task) → None
Updates an existing task.

**Parameters**:
- `task` (Task): Task entity with updated attributes

**Returns**: None

**Raises**:
- `ValueError`: If task ID not found

**Preconditions**:
- Task with given ID must exist

**Postconditions**:
- Task attributes updated in repository

---

#### 5. delete(task_id: int) → None
Deletes a task by ID.

**Parameters**:
- `task_id` (int): ID of task to delete

**Returns**: None

**Raises**:
- `ValueError`: If task ID not found

**Preconditions**:
- Task with given ID must exist

**Postconditions**:
- Task removed from repository
- ID can be reused (or not - depends on ID generation strategy)

---

### New Methods (for 002-todo-organization)

#### 6. search(keyword: str) → List[Task]
Searches tasks by title keyword (case-insensitive substring match).

**Parameters**:
- `keyword` (str): Search term to match against task titles

**Returns**:
- `List[Task]`: Tasks whose title contains keyword (case-insensitive)
- Empty list if no matches

**Raises**: None

**Behavior**:
- Case-insensitive matching (FR-017)
- Substring matching (FR-018): "groc" matches "Buy groceries"
- Empty keyword returns empty list (or all tasks - TBD)

**Examples**:
```python
# Tasks: "Buy groceries", "Buy concert tickets", "Read documentation"
repo.search("buy")       # Returns: ["Buy groceries", "Buy concert tickets"]
repo.search("GROCERIES") # Returns: ["Buy groceries"] (case-insensitive)
repo.search("xyz")       # Returns: [] (no match)
```

**Complexity**: O(n * m) where n=tasks, m=avg title length

---

#### 7. filter_by_priority(priority: Priority) → List[Task]
Filters tasks by priority level.

**Parameters**:
- `priority` (Priority): Priority level to filter by

**Returns**:
- `List[Task]`: Tasks with matching priority
- Empty list if no matches

**Raises**: None

**Examples**:
```python
repo.filter_by_priority(Priority.HIGH)  # Only HIGH priority tasks
```

**Complexity**: O(n)

---

#### 8. filter_by_tag(tag: str) → List[Task]
Filters tasks by tag (case-insensitive).

**Parameters**:
- `tag` (str): Tag to filter by

**Returns**:
- `List[Task]`: Tasks containing the tag
- Empty list if no matches

**Raises**: None

**Behavior**:
- Case-insensitive matching (FR-013)
- Partial match: Task with multiple tags matches if any tag equals search tag

**Examples**:
```python
# Task 1: tags={"work", "urgent"}
# Task 2: tags={"work"}
# Task 3: tags={"home"}
repo.filter_by_tag("work")  # Returns: [Task 1, Task 2]
repo.filter_by_tag("WORK")  # Returns: [Task 1, Task 2] (case-insensitive)
repo.filter_by_tag("xyz")   # Returns: []
```

**Complexity**: O(n * t) where n=tasks, t=avg tags per task

---

#### 9. filter_by_status(is_complete: bool) → List[Task]
Filters tasks by completion status.

**Parameters**:
- `is_complete` (bool): True for completed tasks, False for incomplete

**Returns**:
- `List[Task]`: Tasks with matching completion status
- Empty list if no matches

**Raises**: None

**Examples**:
```python
repo.filter_by_status(False)  # Only incomplete tasks
repo.filter_by_status(True)   # Only completed tasks
```

**Complexity**: O(n)

---

#### 10. filter_tasks(priority: Optional[Priority] = None, tag: Optional[str] = None, is_complete: Optional[bool] = None) → List[Task]
Filters tasks by multiple criteria (AND logic).

**Parameters**:
- `priority` (Optional[Priority]): Filter by priority (None = no filter)
- `tag` (Optional[str]): Filter by tag (None = no filter)
- `is_complete` (Optional[bool]): Filter by status (None = no filter)

**Returns**:
- `List[Task]`: Tasks matching ALL specified criteria
- All tasks if no filters specified
- Empty list if no matches

**Raises**: None

**Behavior**:
- AND logic: Task must match all non-None criteria (FR-024)
- None values are ignored (no filtering on that dimension)

**Examples**:
```python
# Filter by priority only
repo.filter_tasks(priority=Priority.HIGH)

# Filter by priority AND tag
repo.filter_tasks(priority=Priority.HIGH, tag="work")

# Filter by all three
repo.filter_tasks(priority=Priority.HIGH, tag="work", is_complete=False)

# No filters (returns all)
repo.filter_tasks()
```

**Complexity**: O(n)

---

#### 11. sort_tasks(tasks: List[Task], by: str, descending: bool = False) → List[Task]
Sorts tasks by specified criterion.

**Parameters**:
- `tasks` (List[Task]): Tasks to sort
- `by` (str): Sort criterion - "priority" or "created_at"
- `descending` (bool): True for descending order, False for ascending

**Returns**:
- `List[Task]`: Sorted copy of tasks
- Original list unchanged

**Raises**:
- `ValueError`: If `by` parameter is invalid

**Behavior**:
- **Priority Sorting**:
  - Descending: HIGH → MEDIUM → LOW (FR-028)
  - Ascending: LOW → MEDIUM → HIGH
  - Stable sort: maintains creation order within same priority (FR-030)

- **Date Sorting**:
  - Descending: Newest first (FR-029)
  - Ascending: Oldest first

**Examples**:
```python
tasks = repo.get_all()

# Sort by priority (high to low)
sorted_tasks = repo.sort_tasks(tasks, by="priority", descending=True)

# Sort by date (newest first)
sorted_tasks = repo.sort_tasks(tasks, by="created_at", descending=True)

# Sort by date (oldest first)
sorted_tasks = repo.sort_tasks(tasks, by="created_at", descending=False)
```

**Complexity**: O(n log n)

---

## Command Layer Interface

**Module**: `src/commands/`
**Purpose**: Use case orchestration layer

### New Commands

#### SearchTasksCommand

**Module**: `src/commands/search_tasks.py`

```python
class SearchTasksCommand:
    """Search tasks by keyword."""

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, keyword: str) -> List[Task]:
        """Execute search.

        Args:
            keyword: Search term

        Returns:
            List of matching tasks

        Raises:
            None (empty list if no matches)
        """
```

**Validation**:
- Keyword must not be None
- Empty keyword behavior TBD (return empty or all tasks)

---

#### FilterTasksCommand

**Module**: `src/commands/filter_tasks.py`

```python
class FilterTasksCommand:
    """Filter tasks by criteria."""

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(
        self,
        priority: Optional[str] = None,
        tag: Optional[str] = None,
        is_complete: Optional[bool] = None
    ) -> List[Task]:
        """Execute filter.

        Args:
            priority: Priority filter (string: "high", "medium", "low")
            tag: Tag filter (case-insensitive)
            is_complete: Status filter (True/False/None)

        Returns:
            List of matching tasks

        Raises:
            ValueError: If priority string invalid
        """
```

**Validation**:
- Priority string converted to Priority enum (raises ValueError if invalid)
- Tag normalized to lowercase
- At least one filter should be specified (or return all tasks)

---

#### SortTasksCommand

**Module**: `src/commands/sort_tasks.py`

```python
class SortTasksCommand:
    """Sort tasks by criterion."""

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(
        self,
        tasks: List[Task],
        by: str,
        descending: bool = False
    ) -> List[Task]:
        """Execute sort.

        Args:
            tasks: Tasks to sort
            by: Sort criterion ("priority" or "created_at")
            descending: Sort order (True = desc, False = asc)

        Returns:
            Sorted list of tasks

        Raises:
            ValueError: If 'by' parameter invalid
        """
```

**Validation**:
- `by` parameter must be "priority" or "created_at"
- `tasks` can be empty (returns empty list)

---

### Extended Commands (from 001-todo-basic)

#### AddTaskCommand (Extended)

**Module**: `src/commands/add_task.py`

**Extension**: Accept priority and tags parameters

```python
class AddTaskCommand:
    """Add a new task."""

    def execute(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",  # NEW parameter
        tags: List[str] = None      # NEW parameter
    ) -> Task:
        """Execute add task command.

        Args:
            title: Task title (required)
            description: Task description (optional)
            priority: Priority level (default: "medium")
            tags: List of tags (default: empty list)

        Returns:
            Created Task

        Raises:
            ValueError: If title empty or priority invalid
            ValueError: If any tag has invalid format
        """
```

**Validation**:
- Title not empty (existing validation)
- Priority string valid ("high", "medium", "low" case-insensitive)
- Each tag matches format rules (alphanumeric + hyphen)
- Tags deduplicated and normalized to lowercase

---

#### UpdateTaskCommand (Extended)

**Module**: `src/commands/update_task.py`

**Extension**: Allow updating priority and tags

```python
class UpdateTaskCommand:
    """Update an existing task."""

    def execute(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[str] = None,  # NEW parameter
        add_tags: Optional[List[str]] = None,     # NEW parameter
        remove_tags: Optional[List[str]] = None   # NEW parameter
    ) -> Task:
        """Execute update command.

        Args:
            task_id: ID of task to update
            title: New title (None = no change)
            description: New description (None = no change)
            priority: New priority (None = no change)
            add_tags: Tags to add (None = no change)
            remove_tags: Tags to remove (None = no change)

        Returns:
            Updated Task

        Raises:
            ValueError: If task_id not found
            ValueError: If title empty (if provided)
            ValueError: If priority invalid (if provided)
            ValueError: If any tag format invalid
        """
```

**Validation**:
- Task ID exists
- Title not empty (if provided)
- Priority valid (if provided)
- Tag formats valid (if provided)

---

## Error Handling

### Error Responses

| Scenario | Error Type | Message |
|----------|------------|---------|
| Task not found | `ValueError` | "Task with ID {id} not found" |
| Invalid priority | `ValueError` | "Invalid priority '{value}'. Choose from: High, Medium, Low" |
| Invalid tag format | `ValueError` | "Invalid tag '{tag}'. Tags must contain only letters, numbers, and hyphens" |
| Empty title | `ValueError` | "Title cannot be empty" |
| Invalid sort criterion | `ValueError` | "Invalid sort criterion '{by}'. Choose from: priority, created_at" |

### Edge Case Handling

| Edge Case | Behavior |
|-----------|----------|
| Search with empty keyword | Return empty list (or all tasks - TBD during implementation) |
| Filter with no matches | Return empty list |
| Sort empty list | Return empty list |
| Filter with no criteria | Return all tasks |
| Add duplicate tag | Silently deduplicate (Set behavior) |
| Remove non-existent tag | Silently succeed (idempotent) |

---

## Data Flow Examples

### Example 1: Add Task with Priority and Tags

```text
User Input: title="Fix bug", priority="high", tags=["work", "urgent"]
    ↓
UI Layer: Validate inputs
    ↓
AddTaskCommand.execute(title="Fix bug", priority="high", tags=["work", "urgent"])
    ↓
Command: Convert priority string → Priority.HIGH, normalize tags → {"work", "urgent"}
    ↓
Command: Create Task entity
    ↓
Repository.add(task)
    ↓
Task stored in repository
```

### Example 2: Search and Filter

```text
User Input: search="meeting", filter priority="high"
    ↓
UI Layer: Capture inputs
    ↓
SearchTasksCommand.execute(keyword="meeting")
    ↓
Repository.search("meeting") → List[Task] (e.g., 5 tasks)
    ↓
FilterTasksCommand.execute(tasks, priority="high")
    ↓
Repository.filter_by_priority(Priority.HIGH) on search results → List[Task] (e.g., 2 tasks)
    ↓
UI Layer: Display filtered results
```

### Example 3: Sort by Priority

```text
User Input: "Show all tasks sorted by priority"
    ↓
Repository.get_all() → List[Task]
    ↓
SortTasksCommand.execute(tasks, by="priority", descending=True)
    ↓
Repository.sort_tasks(tasks, "priority", True) → Sorted List[Task]
    ↓
UI Layer: Display sorted tasks
```

---

## Performance Contracts

### Complexity Guarantees

| Operation | Complexity | Note |
|-----------|------------|------|
| add() | O(1) amortized | List append |
| get_by_id() | O(n) | Linear scan |
| get_all() | O(1) | Return reference |
| update() | O(n) | Find + update |
| delete() | O(n) | Find + remove |
| search() | O(n * m) | n=tasks, m=avg title length |
| filter_by_priority() | O(n) | Linear scan |
| filter_by_tag() | O(n * t) | n=tasks, t=avg tags per task |
| filter_by_status() | O(n) | Linear scan |
| filter_tasks() | O(n) | Linear scan with multiple checks |
| sort_tasks() | O(n log n) | Python's Timsort |

### Response Time Targets

| Operation | Target | Worst Case (1000 tasks) |
|-----------|--------|------------------------|
| CRUD operations | <10ms | <50ms |
| Search | <50ms | <100ms |
| Filter | <20ms | <50ms |
| Sort | <30ms | <100ms |

**Note**: All targets easily met for expected load (<100 tasks typical, <1000 max)

---

## Backward Compatibility

### API Versioning
- Version: 2.0 (adds organization features)
- Compatible with: 1.0 (001-todo-basic)

### Breaking Changes
- **None**: All new methods are additions
- Existing method signatures unchanged
- New Task attributes have defaults

### Migration Path
1. Update Task entity with new attributes (defaults provided)
2. Add new repository methods
3. Add/extend command classes
4. Update UI to expose new features
5. All existing code continues to work

---

**Contract Status**: ✅ Complete
**Methods Defined**: 11 repository methods, 3 new commands, 2 extended commands
**Ready for**: Quickstart guide and implementation
