# Data Model: Todo App Organization & Usability Enhancements

**Feature**: 002-todo-organization
**Date**: 2025-12-30
**Purpose**: Define domain entities, attributes, validation rules, and relationships for priority, tag, and timestamp features

## Entity Overview

This feature extends the existing **Task** entity and introduces the **Priority** enum to support organizational and discovery capabilities.

### Entity Relationship Diagram

```text
┌──────────────┐
│   Priority   │ (Enum)
│─────────────│
│ HIGH         │
│ MEDIUM       │
│ LOW          │
└──────┬───────┘
       │
       │ has one
       │
┌──────▼───────────────────────────┐
│           Task                    │
│──────────────────────────────────│
│ id: int                           │
│ title: str                        │
│ description: str                  │
│ is_complete: bool                 │
│ priority: Priority                │ ← NEW
│ tags: Set[str]                    │ ← NEW
│ created_at: datetime              │ ← NEW
└───────────────────────────────────┘
```

## Entity Specifications

### 1. Priority (Enum)

**Type**: Enumeration (value object)
**Module**: `src/domain/priority.py`
**Purpose**: Represent valid task priority levels with type safety

#### Definition

```python
from enum import Enum

class Priority(Enum):
    """Task priority levels for urgency classification.

    Attributes:
        HIGH: Urgent, time-sensitive tasks requiring immediate attention
        MEDIUM: Standard priority tasks (default for new tasks)
        LOW: Non-urgent tasks that can be deferred
    """
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
```

#### Properties

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| name | str | Enum member name (HIGH, MEDIUM, LOW) | Immutable |
| value | str | Display value ("High", "Medium", "Low") | Immutable |

#### Validation Rules

- **VR-P1**: Only three values permitted: HIGH, MEDIUM, LOW
- **VR-P2**: Attempting to create invalid priority raises `KeyError`
- **VR-P3**: Comparison uses custom ordering (see Sorting Order below)

#### Sorting Order

For priority-based sorting (highest to lowest urgency):
```python
PRIORITY_ORDER = {
    Priority.HIGH: 3,
    Priority.MEDIUM: 2,
    Priority.LOW: 1
}
```

**Usage**: `sorted(tasks, key=lambda t: PRIORITY_ORDER[t.priority], reverse=True)`

#### Usage Examples

```python
# Creation
p = Priority.HIGH

# From string (case-insensitive)
p = Priority[user_input.upper()]  # "high" → Priority.HIGH

# Display
print(p.value)  # "High"

# Comparison
priority_order[Priority.HIGH] > priority_order[Priority.LOW]  # True
```

#### Invariants

- IN-P1: Priority values never change (immutable enum)
- IN-P2: Only three priority levels exist
- IN-P3: Every task has exactly one priority

---

### 2. Task (Entity - Extended)

**Type**: Domain Entity
**Module**: `src/domain/task.py`
**Purpose**: Represent a todo item with organizational metadata

#### Attributes

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| id | int | Yes | Auto-generated | Unique identifier, never reused |
| title | str | Yes | - | Task description (non-empty) |
| description | str | No | "" | Optional detailed description |
| is_complete | bool | Yes | False | Completion status |
| **priority** | **Priority** | **Yes** | **Priority.MEDIUM** | **Urgency level** (NEW) |
| **tags** | **Set[str]** | **No** | **set()** | **Category labels** (NEW) |
| **created_at** | **datetime** | **Yes** | **datetime.now()** | **Creation timestamp** (NEW) |

#### Constructor Signature

```python
def __init__(
    self,
    id: int,
    title: str,
    description: str = "",
    is_complete: bool = False,
    priority: Priority = Priority.MEDIUM,
    tags: Optional[Set[str]] = None,
    created_at: Optional[datetime] = None
):
    """Initialize a Task entity.

    Args:
        id: Unique task identifier
        title: Task title (must be non-empty)
        description: Task description (optional, defaults to empty string)
        is_complete: Completion status (defaults to False)
        priority: Priority level (defaults to MEDIUM)
        tags: Set of category tags (defaults to empty set)
        created_at: Creation timestamp (defaults to current time)

    Raises:
        ValueError: If title is empty or contains only whitespace
        ValueError: If any tag contains invalid characters
    """
```

#### Validation Rules

**Existing (maintained from 001-todo-basic)**:
- **VR-T1**: Title MUST NOT be empty or whitespace-only
- **VR-T2**: ID MUST be unique (enforced by repository)
- **VR-T3**: ID MUST be positive integer

**New (for 002-todo-organization)**:
- **VR-T4**: Priority MUST be a valid Priority enum value (FR-001)
- **VR-T5**: Tags MUST contain only alphanumeric characters and hyphens (FR-015)
- **VR-T6**: Tags MUST be stored in lowercase (for case-insensitive matching per FR-013)
- **VR-T7**: Tags MUST NOT contain duplicates (automatically enforced by Set)
- **VR-T8**: Each tag MUST be 1-50 characters long
- **VR-T9**: Tags MUST NOT be empty strings
- **VR-T10**: created_at MUST be a valid datetime object (if provided)
- **VR-T11**: created_at MUST NOT be in the future

#### Tag Validation Pattern

```python
import re
TAG_PATTERN = re.compile(r'^[a-z0-9-]+$')

def is_valid_tag(tag: str) -> bool:
    """Validate tag format.

    Args:
        tag: Tag string to validate

    Returns:
        True if valid, False otherwise
    """
    if not tag or len(tag) > 50:
        return False
    return bool(TAG_PATTERN.match(tag.lower()))
```

#### State Transitions

**Priority Updates**:
```text
HIGH ←→ MEDIUM ←→ LOW
  ↑_______________↓
```
- Any priority can change to any other priority (FR-004)
- No business rules restrict transitions

**Tag Updates**:
```text
{} → {tag1} → {tag1, tag2} → {tag2} → {}
```
- Tags can be added to empty set (FR-009)
- Tags can be added to existing tags (FR-010)
- Tags can be removed (FR-011)
- Set can become empty again

**Completion Status** (unchanged from 001-todo-basic):
```text
Incomplete (False) ←→ Complete (True)
```

#### Methods

**Existing**:
```python
def toggle_complete(self) -> None:
    """Toggle completion status."""

def __str__(self) -> str:
    """String representation for display."""

def __repr__(self) -> str:
    """Developer representation."""
```

**New**:
```python
def add_tag(self, tag: str) -> None:
    """Add a tag to the task.

    Args:
        tag: Tag to add (will be normalized to lowercase)

    Raises:
        ValueError: If tag format is invalid
    """

def remove_tag(self, tag: str) -> None:
    """Remove a tag from the task (case-insensitive).

    Args:
        tag: Tag to remove

    Note:
        No error if tag doesn't exist (idempotent)
    """

def has_tag(self, tag: str) -> bool:
    """Check if task has a specific tag (case-insensitive).

    Args:
        tag: Tag to check

    Returns:
        True if tag exists, False otherwise
    """
```

#### Display Format

**Enhanced __str__ method** (includes new attributes):
```python
def __str__(self) -> str:
    """String representation: [ID] STATUS [PRIORITY] Title #tags - Description"""
    status = "✔" if self.is_complete else " "
    priority_str = f"[{self.priority.value.upper()[:3]}]"  # [HIG], [MED], [LOW]
    tags_str = " ".join(f"#{tag}" for tag in sorted(self.tags)) if self.tags else ""

    result = f"[{self.id}] [{status}] {priority_str} {self.title}"
    if tags_str:
        result += f" {tags_str}"
    if self.description:
        result += f" - {self.description}"
    return result
```

**Example Output**:
```text
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday
[2] [✔] [MED] Buy groceries #home
[3] [ ] [LOW] Read documentation #learning #python
```

#### Invariants

- **IN-T1**: Title never empty after construction (enforced by constructor)
- **IN-T2**: ID never changes after construction (no setter)
- **IN-T3**: Tags always lowercase (normalized on input)
- **IN-T4**: Tags contain no duplicates (Set property)
- **IN-T5**: Priority always valid Priority enum value
- **IN-T6**: created_at never changes after construction (timestamp fixed at creation)

#### Backward Compatibility

**Compatibility Strategy**:
1. New attributes have sensible defaults:
   - `priority = Priority.MEDIUM` (neutral default per FR-002)
   - `tags = set()` (empty set, optional per FR-008)
   - `created_at = datetime.now()` (auto-set)

2. Existing code creating Tasks works unchanged:
   ```python
   # Old code (still works)
   task = Task(id=1, title="Buy milk")

   # New code
   task = Task(id=1, title="Buy milk", priority=Priority.HIGH, tags={"home", "urgent"})
   ```

3. Existing tests pass without modification

## Relationships

### Task ↔ Priority
- **Type**: Composition (Task owns Priority reference)
- **Cardinality**: 1 Task : 1 Priority (every task has exactly one priority)
- **Mutability**: Priority reference can change (mutable attribute)
- **Lifecycle**: Priority enum values exist independently, Tasks reference them

### Task ↔ Tags
- **Type**: Composition (Task owns tags collection)
- **Cardinality**: 1 Task : 0..* Tags (zero or more tags per task)
- **Mutability**: Tags set can be modified (add/remove tags)
- **Lifecycle**: Tags are simple strings with no independent lifecycle

## Constraints

### Cross-Entity Constraints

1. **C1**: No two tasks can have the same ID (enforced by repository)
2. **C2**: Total tags across all tasks limited by memory only (no hard limit)
3. **C3**: Tag length 1-50 characters (prevents memory abuse)

### Business Rules

1. **BR-1**: Default priority is MEDIUM for new tasks (FR-002)
2. **BR-2**: Tags are case-insensitive: "Work" and "work" treated as identical (FR-013)
3. **BR-3**: Duplicate tags on same task prevented automatically by Set (FR-014)
4. **BR-4**: Completion status independent of priority (can complete low-priority tasks)
5. **BR-5**: Tags can be added/removed regardless of completion status
6. **BR-6**: created_at represents original creation time, never updated

## Migration Notes

### From 001-todo-basic to 002-todo-organization

**Schema Changes**:
- ADD: `priority: Priority` attribute to Task (default: Priority.MEDIUM)
- ADD: `tags: Set[str]` attribute to Task (default: empty set)
- ADD: `created_at: datetime` attribute to Task (default: current time)

**Data Migration** (in-memory only):
```python
# Existing Task objects in repository
for task in repository.get_all():
    # No action needed - defaults applied when attributes accessed
    # OR explicitly set defaults if needed:
    if not hasattr(task, 'priority'):
        task.priority = Priority.MEDIUM
    if not hasattr(task, 'tags'):
        task.tags = set()
    if not hasattr(task, 'created_at'):
        task.created_at = datetime.now()
```

**Note**: Since storage is in-memory only, no persistent migration needed. Tasks created after update automatically have new attributes.

## Validation Summary

### Input Validation (UI Layer)

| Input | Validation | Error Message |
|-------|------------|---------------|
| Priority string | Must match "high", "medium", or "low" (case-insensitive) | "Invalid priority. Choose from: High, Medium, Low" |
| Tag string | Must match `^[a-z0-9-]+$` pattern | "Tag must contain only letters, numbers, and hyphens" |
| Tag length | 1-50 characters | "Tag must be between 1 and 50 characters" |
| Empty tag | Not allowed | "Tag cannot be empty" |

### Domain Validation (Entity Layer)

| Rule | Check | Exception |
|------|-------|-----------|
| VR-T1 | Title not empty | `ValueError("Title cannot be empty")` |
| VR-T5 | Tag format | `ValueError("Invalid tag format: {tag}")` |
| VR-T8 | Tag length | `ValueError("Tag too long: {tag}")` |

---

**Data Model Status**: ✅ Complete
**Entities Defined**: 2 (Priority enum, Task entity extension)
**Validation Rules**: 14
**Ready for**: API Contracts definition
