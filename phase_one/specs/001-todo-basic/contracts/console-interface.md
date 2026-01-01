# Console Interface Contract: Todo Basic Level

**Feature**: Todo Basic Level - Core Essentials
**Branch**: `001-todo-basic`
**Date**: 2025-12-30
**Source**: User stories and acceptance scenarios from [spec.md](../spec.md)

## Overview

This document defines the console command interface for the Basic Level todo application. It specifies the command syntax, input parameters, output formats, and error messages for all user-facing operations.

## Interface Type

**Pattern**: REPL-style command prompt (Read-Eval-Print Loop)

**Session Behavior**:
- Application starts with welcome message
- Continuous prompt: `todo> ` waits for user input
- User enters commands as text (e.g., `add Buy groceries`)
- Application executes command and displays result
- Prompt returns for next command
- Session continues until user enters `quit` or `exit`

**Spec reference**: Research decision (research.md), Assumption ("application runs in a single session")

## Command Reference

### 1. Add Task

**Command Syntax**:
```
add <title> [description]
```

**Parameters**:
- `<title>`: Required. Task title (non-empty string)
- `[description]`: Optional. Task description (string, can be empty)

**Input Examples**:
```
add Buy groceries
add Buy groceries Milk, eggs, bread
add Call dentist
add ✅ Submit report Q4 analysis
```

**Success Output**:
```
Task 1 added successfully.
```

**Error Outputs**:

| Error Condition | Error Message |
|----------------|---------------|
| Empty title | `Error: Title cannot be empty.` |
| Title with only whitespace | `Error: Title cannot be empty.` |

**Spec reference**: FR-001, FR-002, FR-011, FR-013, US1-Scenario1, US1-Scenario3, US1-Scenario4

---

### 2. View Tasks

**Command Syntax**:
```
list
```
or
```
view
```

**Parameters**: None

**Input Examples**:
```
list
view
```

**Success Output** (tasks exist):
```
[1] ✖ Buy groceries - Milk, eggs, bread
[2] ✔ Call dentist -
[3] ✖ ✅ Submit report - Q4 analysis
```

**Output Format**:
- `[ID]`: Task ID in square brackets
- `✔` or `✖`: Completion status (✔ = complete, ✖ = incomplete)
- `Title`: Task title
- ` - `: Separator
- `Description`: Task description (empty if none)
- One task per line

**Success Output** (no tasks):
```
No tasks found.
```

**Error Outputs**: None (view operation always succeeds)

**Spec reference**: FR-005, FR-006, US1-Scenario2, Edge case (empty task list)

---

### 3. Update Task

**Command Syntax**:
```
update <id> [title <new_title>] [description <new_description>]
```

**Parameters**:
- `<id>`: Required. Task ID (positive integer)
- `[title <new_title>]`: Optional. New task title (non-empty string)
- `[description <new_description>]`: Optional. New task description (string)
- At least one of `title` or `description` must be provided

**Input Examples**:
```
update 1 title Buy organic groceries
update 1 description Almonds, kale, quinoa
update 1 title Buy organic groceries description Almonds, kale, quinoa
update 2 description Schedule for 3pm
```

**Success Output**:
```
Task 1 updated successfully.
```

**Error Outputs**:

| Error Condition | Error Message |
|----------------|---------------|
| Task ID not found | `Error: Task 5 not found.` |
| Empty new title | `Error: Title cannot be empty.` |
| Non-numeric ID | `Error: Task ID must be a number.` |
| No parameters provided | `Error: Please provide title or description to update.` |

**Spec reference**: FR-007, FR-008, FR-011, FR-013, FR-014, US3-Scenario1, US3-Scenario2, US3-Scenario3, US3-Scenario4, US3-Scenario5

---

### 4. Toggle Completion Status

**Command Syntax** (Option 1 - Toggle):
```
toggle <id>
```

**Command Syntax** (Option 2 - Explicit Complete):
```
complete <id>
```

**Command Syntax** (Option 3 - Explicit Incomplete):
```
incomplete <id>
```

**Parameters**:
- `<id>`: Required. Task ID (positive integer)

**Input Examples**:
```
toggle 1
complete 1
incomplete 1
```

**Success Output** (marked complete):
```
Task 1 marked as complete.
```

**Success Output** (marked incomplete):
```
Task 1 marked as incomplete.
```

**Behavior**:
- `toggle <id>`: Flips status (incomplete → complete or complete → incomplete)
- `complete <id>`: Sets status to complete (idempotent if already complete)
- `incomplete <id>`: Sets status to incomplete (idempotent if already incomplete)

**Error Outputs**:

| Error Condition | Error Message |
|----------------|---------------|
| Task ID not found | `Error: Task 3 not found.` |
| Non-numeric ID | `Error: Task ID must be a number.` |

**Spec reference**: FR-009, FR-013, FR-014, US2-Scenario1, US2-Scenario2, US2-Scenario3

---

### 5. Delete Task

**Command Syntax**:
```
delete <id>
```

**Parameters**:
- `<id>`: Required. Task ID (positive integer)

**Input Examples**:
```
delete 1
delete 5
```

**Success Output**:
```
Task 1 deleted successfully.
```

**Error Outputs**:

| Error Condition | Error Message |
|----------------|---------------|
| Task ID not found | `Error: Task 5 not found.` |
| Non-numeric ID | `Error: Task ID must be a number.` |

**Verification**:
- After deletion, task does not appear in `list` output
- Deleted task ID is never reused for new tasks

**Spec reference**: FR-010, FR-013, FR-014, US4-Scenario1, US4-Scenario2, US4-Scenario3

---

### 6. Help

**Command Syntax**:
```
help
```

**Parameters**: None

**Input Examples**:
```
help
```

**Success Output**:
```
Available commands:
  add <title> [description]       - Add a new task
  list                            - View all tasks
  update <id> [title/description] - Update task details
  toggle <id>                     - Toggle task completion status
  complete <id>                   - Mark task as complete
  incomplete <id>                 - Mark task as incomplete
  delete <id>                     - Delete a task
  help                            - Show this help message
  quit                            - Exit the application
```

**Spec reference**: User experience enhancement (not explicitly required by spec)

---

### 7. Exit Application

**Command Syntax**:
```
quit
```
or
```
exit
```

**Parameters**: None

**Input Examples**:
```
quit
exit
```

**Success Output**:
```
Goodbye!
```

**Behavior**:
- Application terminates
- All tasks lost (in-memory only)

**Spec reference**: Session lifecycle (research.md)

---

## Input Parsing Rules

### Command Parsing

**Format**: `<command> [arg1] [arg2] ...`

**Rules**:
1. Commands are case-insensitive: `ADD` = `add` = `Add`
2. Leading/trailing whitespace is ignored: `  add Task  ` = `add Task`
3. Multiple spaces between arguments are collapsed: `add  Task` = `add Task`
4. Quoted strings preserve internal spaces: `add "Buy groceries" "Milk and eggs"` (optional feature)

### Parameter Extraction

**Task ID Parsing**:
- Must be a positive integer
- Leading zeros ignored: `01` = `1`
- Non-numeric input raises error: `Error: Task ID must be a number.`

**Title/Description Parsing**:
- All text after command (or keyword) is treated as value
- Trailing/leading whitespace trimmed
- Empty strings (after trimming) treated as empty for title validation

**Example Parsing**:
```
Input:  "add   Buy groceries   Milk, eggs  "
Command: "add"
Title:   "Buy groceries"
Description: "Milk, eggs"
```

**Spec reference**: Console I/O research (research.md), FR-011 (title validation)

## Output Formatting

### Task List Format

**Single Task Line**:
```
[<ID>] <STATUS> <TITLE> - <DESCRIPTION>
```

**Components**:
- `[<ID>]`: Task ID in square brackets (e.g., `[1]`, `[42]`)
- `<STATUS>`: ✔ (complete) or ✖ (incomplete)
- `<TITLE>`: Task title (UTF-8 string)
- ` - `: Literal separator (space-dash-space)
- `<DESCRIPTION>`: Task description (empty string if none)

**Examples**:
```
[1] ✖ Buy groceries - Milk, eggs, bread
[2] ✔ Call dentist -
[3] ✖ Submit report - Q4 analysis
```

**Spec reference**: FR-006, US1-Scenario2

### Message Formatting

**Success Messages**:
- Format: `Task <id> <action> successfully.`
- Examples: `Task 1 added successfully.`, `Task 3 deleted successfully.`
- Always include task ID for confirmation

**Error Messages**:
- Format: `Error: <specific problem>.` or `Error: <problem>. <guidance>.`
- Examples: `Error: Task 5 not found.`, `Error: Title cannot be empty.`
- Clear, specific, actionable

**Info Messages**:
- Format: Simple statement
- Example: `No tasks found.`

**Spec reference**: FR-012, FR-013, Error message research (research.md)

## Error Handling Contract

### Error Categories

| Error Type | HTTP Analog | Example Scenario | User Message |
|------------|-------------|------------------|--------------|
| Validation Error | 400 Bad Request | Empty title, invalid ID format | `Error: Title cannot be empty.` |
| Not Found Error | 404 Not Found | Task ID doesn't exist | `Error: Task 5 not found.` |
| Unknown Command | 400 Bad Request | Typo in command | `Error: Unknown command 'addd'. Type 'help' for available commands.` |

### Error Response Format

**Structure**:
```
Error: <specific problem>. [optional guidance]
```

**Examples**:
```
Error: Task 5 not found.
Error: Title cannot be empty.
Error: Task ID must be a number.
Error: Unknown command 'addd'. Type 'help' for available commands.
```

**Guarantees**:
- No stack traces displayed to user (exceptions caught at UI boundary)
- Application never crashes on invalid input (SC-006, SC-008)
- Every error has a clear, actionable message (FR-012)

**Spec reference**: FR-012, FR-014, SC-006, Error handling research (research.md)

## Session Flow Example

```
Welcome to Todo Manager!
Type 'help' for available commands.

todo> add Buy groceries Milk, eggs, bread
Task 1 added successfully.

todo> add Call dentist
Task 2 added successfully.

todo> list
[1] ✖ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist -

todo> complete 1
Task 1 marked as complete.

todo> list
[1] ✔ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist -

todo> update 2 description Schedule for 3pm
Task 2 updated successfully.

todo> list
[1] ✔ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist - Schedule for 3pm

todo> delete 1
Task 1 deleted successfully.

todo> list
[2] ✖ Call dentist - Schedule for 3pm

todo> quit
Goodbye!
```

**Spec reference**: SC-009 (complete workflow under 30 seconds), User scenario examples

## Performance Requirements

| Operation | Response Time | Spec Reference |
|-----------|---------------|----------------|
| Add task | < 1 second | SC-001 (under 5 seconds) |
| View tasks | < 1 second | SC-002 (under 1 second) |
| Update task | < 1 second | SC-003 (clear feedback) |
| Toggle status | < 1 second | SC-004 (immediate feedback) |
| Delete task | < 1 second | SC-005 (immediate disappearance) |

**Note**: Actual performance expected to be sub-second for all operations with up to 1000 tasks (per Technical Context).

## Edge Cases

| Edge Case | Behavior | Output |
|-----------|----------|--------|
| Empty task list | View returns empty message | `No tasks found.` |
| Long title (1000+ chars) | Accept and display (may wrap) | Normal task format |
| UTF-8 emojis in title | Accept and display | `[1] ✖ ✅ Task - description` |
| Repeated toggle on same task | Toggle state each time | Alternates ✔/✖ status |
| Delete non-existent ID | Display error, don't crash | `Error: Task 999 not found.` |
| Update with no parameters | Display error | `Error: Please provide title or description to update.` |
| Command with leading/trailing spaces | Parse and execute normally | Standard output |

**Spec reference**: Edge cases section in spec.md, research.md

## Testing Contract

### Acceptance Test Mapping

Each acceptance scenario from spec.md must have a corresponding test that:
1. Mocks console input (simulates user typing command)
2. Captures console output (validates response message)
3. Verifies task state (confirms operation succeeded)

**Example Test Cases**:
- US1-Scenario1: Mock `add Buy groceries Milk, eggs, bread` → assert output contains "Task 1 added successfully" → mock `list` → assert task appears with correct details
- US2-Scenario1: Mock `toggle 1` → assert output contains "marked as complete" → mock `list` → assert task has ✔ status
- US3-Scenario4: Mock `update 999 title New` → assert output contains "Error: Task 999 not found."

**Spec reference**: Testing strategy (plan.md), Acceptance scenarios (spec.md)

## Implementation Checklist

- [ ] Console UI displays welcome message on start
- [ ] Console UI displays `todo> ` prompt for input
- [ ] Command parser extracts command and arguments
- [ ] All 7 commands implemented (add, list, update, toggle, delete, help, quit)
- [ ] Task list displays in correct format: `[ID] STATUS Title - Description`
- [ ] Success messages match format: `Task <id> <action> successfully.`
- [ ] Error messages match format: `Error: <problem>.`
- [ ] All error conditions handled without crashes
- [ ] UTF-8 characters (emojis) display correctly
- [ ] Empty task list shows "No tasks found."
- [ ] Session continues until user quits
- [ ] All acceptance scenarios pass automated tests

---

**Next Steps**: Proceed to Phase 1.3 (Quickstart Guide) to create user-facing documentation.
