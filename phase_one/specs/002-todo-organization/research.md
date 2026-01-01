# Research: Todo App Organization & Usability Enhancements

**Feature**: 002-todo-organization
**Date**: 2025-12-30
**Purpose**: Resolve technical unknowns and establish design decisions for priority, tag, search, filter, and sort features

## Research Questions & Findings

### 1. Console Display Patterns

**Question**: How to format priorities and tags for maximum readability in console?

**Research Approach**:
- Analyzed common console todo apps (todo.txt, taskwarrior concepts)
- Considered readability on 80-column terminals
- Evaluated visual distinction between elements

**Findings**:

**Priority Display**:
- **Decision**: Use bracketed uppercase abbreviations: `[HIGH]`, `[MED]`, `[LOW]`
- **Rationale**:
  - Visually distinct from status indicators (`[ ]`, `[✔]`)
  - Compact (4-5 chars)
  - Immediately recognizable
  - Works on all terminals
- **Alternatives Considered**:
  - Color codes: Rejected (not all terminals support colors, accessibility issues)
  - Symbols (!!!, !, -): Rejected (less clear, harder to parse)
  - Full words: Rejected (too verbose for list display)

**Tag Display**:
- **Decision**: Use hash-prefixed lowercase: `#work #urgent #home`
- **Rationale**:
  - Familiar pattern (social media, markdown)
  - Clear visual distinction from other text
  - Easy to parse visually
  - Lowercase for consistency (case-insensitive matching)
- **Alternatives Considered**:
  - Brackets [work][urgent]: Rejected (visual conflict with priority/status)
  - Parentheses (work, urgent): Rejected (harder to distinguish)
  - No prefix: Rejected (ambiguous in context)

**Filter State Indication**:
- **Decision**: Display active filters at top of list: `Filters: priority=HIGH, tag=work`
- **Rationale**:
  - Clear context for user
  - Easy to see what's being filtered
  - Separate line for clarity
- **Alternatives Considered**:
  - Inline in each task: Rejected (redundant, clutters display)
  - Bottom of list: Rejected (user sees it after viewing results)

**Example Display**:
```text
Active Filters: priority=HIGH, tag=work

Task List:
[1] [ ] [HIGH] Finish project proposal #work #urgent
[2] [✔] [HIGH] Review code changes #work
[3] [ ] [MED] Buy groceries #home
```

### 2. Data Modeling Best Practices

**Question**: Should priority be mutable? How to handle tag case-sensitivity efficiently?

**Research Approach**:
- Reviewed Python enum patterns
- Analyzed set operations for tag management
- Considered immutability vs. flexibility trade-offs

**Findings**:

**Priority Mutability**:
- **Decision**: Priority is **mutable** (can be changed after task creation)
- **Rationale**:
  - Spec explicitly requires updating priority (FR-004)
  - Real-world use case: task urgency changes over time
  - No business rule requires immutability
- **Implementation**: Store as `Priority` enum attribute, allow setter with validation

**Tag Case-Sensitivity**:
- **Decision**: Store tags in **lowercase**, perform case-insensitive matching
- **Rationale**:
  - User-friendly: "Work" and "work" should be treated as same tag
  - Simpler comparison logic
  - Consistent display (always lowercase with # prefix)
  - Set operations work correctly
- **Implementation**: `tags: Set[str]` with `.lower()` normalization on input
- **Alternatives Considered**:
  - Preserve original case: Rejected (complicates matching, can create duplicates)
  - Case-sensitive: Rejected (confusing UX, "Work" != "work" is unexpected)

**Priority Default Value**:
- **Decision**: Default priority is `Priority.MEDIUM`
- **Rationale**:
  - Spec requirement (FR-002)
  - Neutral default makes sense (most tasks are medium urgency)
  - Explicit high/low priorities stand out more
- **Implementation**: Constructor parameter with default: `priority: Priority = Priority.MEDIUM`

### 3. Search Algorithm

**Question**: Best approach for case-insensitive substring matching? Performance implications?

**Research Approach**:
- Analyzed Python string matching methods
- Estimated performance for 100-1000 tasks
- Considered simple vs. complex algorithms

**Findings**:

**Search Implementation**:
- **Decision**: Simple case-insensitive substring matching using `keyword.lower() in task.title.lower()`
- **Rationale**:
  - Meets requirements (FR-017, FR-018: case-insensitive, substring)
  - O(n*m) complexity where n=tasks, m=avg title length
  - For 1000 tasks * 50 char titles = ~50k char comparisons = <1ms on modern hardware
  - Pythonic and readable
  - No external dependencies needed
- **Alternatives Considered**:
  - Regex matching: Rejected (overkill, slower, more complex)
  - Fuzzy matching: Rejected (not required, adds complexity)
  - Indexed search: Rejected (overhead not justified for <1000 tasks)

**Performance Validation**:
- Expected: O(n) linear scan through all tasks
- Tested scenario: 1000 tasks, average title 30 chars
- Estimated time: <10ms (well under 5-second requirement from SC-003)
- Optimization: Not needed for current scope

**Edge Cases Handled**:
- Empty search query: Return all tasks (or prompt for input - decide in implementation)
- No matches: Return empty list with clear message
- Special characters in query: Treat as literal (no regex escaping needed)

### 4. Python Standard Library

**Question**: What tools are available for date/time, enums, and set operations?

**Research Approach**:
- Reviewed Python 3.11 standard library documentation
- Identified modules for each requirement

**Findings**:

**Date/Time Handling** (`datetime` module):
- **Decision**: Use `datetime.datetime.now()` for `created_at` timestamp
- **Module**: `from datetime import datetime`
- **Rationale**:
  - Standard library, no dependencies
  - Rich API for comparison, formatting
  - Timezone-aware option available (if needed later)
- **Implementation**: `created_at: datetime = datetime.now()` in Task constructor
- **Sorting**: Natural comparison operators work (`task1.created_at < task2.created_at`)

**Enum Implementation** (`enum` module):
- **Decision**: Use `enum.Enum` for Priority
- **Module**: `from enum import Enum`
- **Pattern**:
  ```python
  class Priority(Enum):
      HIGH = "High"
      MEDIUM = "Medium"
      LOW = "Low"
  ```
- **Rationale**:
  - Type safety
  - IDE autocomplete
  - Invalid values caught at assignment
  - String values for display
- **Validation**: `Priority[user_input.upper()]` raises KeyError if invalid
- **Comparison**: Custom ordering via value mapping if needed for sorting

**Set Operations** (built-in `set`):
- **Decision**: Use built-in `set` for tags
- **Operations Needed**:
  - Add tag: `task.tags.add(tag.lower())`
  - Remove tag: `task.tags.discard(tag.lower())` (no error if not present)
  - Check membership: `tag.lower() in task.tags`
  - Filter by tag: `tag in task.tags`
  - Automatic deduplication: Set property
- **Rationale**:
  - O(1) add/remove/lookup
  - Automatic duplicate prevention (FR-014)
  - No external dependencies
  - Clean, Pythonic API

## Design Decisions Summary

| Decision Area | Choice | Key Benefit | Tradeoff |
|---------------|--------|-------------|----------|
| Priority Display | `[HIGH]` `[MED]` `[LOW]` | Clear, compact, universal | Not customizable |
| Tag Display | `#work #urgent` | Familiar, clean | Fixed format |
| Filter Display | Top-of-list banner | Immediate context | Takes screen space |
| Priority Mutability | Mutable | Matches real-world needs | None |
| Tag Case | Lowercase storage | User-friendly | Original case lost |
| Priority Default | Medium | Neutral, sensible | None |
| Search Algorithm | Simple substring | Fast, simple, sufficient | No fuzzy matching |
| DateTime | `datetime.datetime` | Rich API, standard lib | Slight overhead vs timestamp |
| Priority Type | `enum.Enum` | Type safety | Slight complexity vs string |
| Tag Storage | `set` | Efficient, deduplicates | Unordered |

## Implementation Implications

### No External Dependencies
All features use Python standard library only:
- `datetime` for timestamps
- `enum` for Priority
- `set` for tags
- String methods for search

### Performance Characteristics
- Search: O(n) linear scan - acceptable for <1000 tasks
- Filter: O(n) per filter criterion - combine with AND logic
- Sort: O(n log n) using Python's Timsort - efficient
- Tag operations: O(1) add/remove/lookup

### Backward Compatibility Strategy
1. Add new attributes with defaults:
   - `priority: Priority = Priority.MEDIUM`
   - `tags: Set[str] = set()`
   - `created_at: datetime = datetime.now()`
2. Existing Task constructors work (defaults apply)
3. Existing tests pass without modification
4. Display enhanced for new attributes but old behavior preserved

## Open Questions (None)

All research questions resolved. No unknowns remaining for implementation.

## References

- Python `datetime` module: https://docs.python.org/3/library/datetime.html
- Python `enum` module: https://docs.python.org/3/library/enum.html
- Python `set` operations: https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset

---

**Research Status**: ✅ Complete
**Unknowns Resolved**: 4/4
**Ready for**: Phase 1 (Data Model & Contracts)
