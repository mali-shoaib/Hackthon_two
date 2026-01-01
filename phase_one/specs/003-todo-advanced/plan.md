# Implementation Plan: Todo App Advanced - Intelligent Features

**Branch**: `003-todo-advanced` | **Date**: 2025-12-31 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/003-todo-advanced/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan implements advanced intelligent features for the Todo console application, adding due dates with overdue highlighting, recurring tasks with automatic rescheduling, and console reminders for upcoming deadlines. The technical approach extends the existing Task domain model with `due_date` and `recurrence` attributes, adds date validation and recurrence calculation logic, implements automatic task creation upon recurring task completion, and enhances the console UI with startup reminders and overdue indicators. The architecture maintains the existing layered structure (domain → storage → commands → UI) while introducing date handling and recurrence automation to prepare for future cloud-native and AI-powered enhancements.

## Technical Context

**Language/Version**: Python 3.11+ (matches existing 001-todo-basic and 002-todo-organization)
**Primary Dependencies**: pytest (testing framework), Python standard library only (datetime, dateutil for month-end edge cases)
**Storage**: In-memory list-based storage (TaskRepository pattern, same as 001 and 002)
**Testing**: pytest with unit, integration, and acceptance test layers
**Target Platform**: Cross-platform console application (Windows, Linux, macOS)
**Project Type**: Single project (console application with layered architecture)
**Performance Goals**: Instant response (<100ms) for all operations including recurrence calculation, reminder summary display <2 seconds for 100 tasks
**Constraints**:
- No persistent storage (in-memory only per phase requirement)
- No external dependencies beyond pytest and standard library
- Console-only interface (no GUI, no background processes)
- Backward compatibility with all 001-todo-basic and 002-todo-organization features required
- Date-only support (no time-of-day, no timezones)
**Scale/Scope**: Designed for single-user, single-session use with up to 100 tasks typical, 1000 tasks maximum. Recurring tasks create new instances on completion (no history linking).

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Status**: Constitution file is template-only (not project-specific). Using general best practices from existing codebase:

### Inferred Principles from Existing Codebase (001-todo-basic + 002-todo-organization)

1. **Layered Architecture**: ✅ PASS
   - Current structure: domain/ → storage/ → commands/ → ui/
   - This feature extends Task domain with due_date and recurrence fields
   - Recurrence logic lives in domain layer (Task.create_next_occurrence method)
   - Reminder calculation lives in storage layer (TaskRepository.get_reminders)
   - No violations

2. **Test-First Development**: ⚠️ TO BE ENFORCED
   - 001-todo-basic has test structure (unit/, integration/, acceptance/)
   - 002-todo-organization follows TDD pattern
   - This feature must follow TDD: tests → approval → red → green → refactor
   - Validate during implementation phase

3. **Single Responsibility**: ✅ PASS
   - Task model handles domain logic (due date validation, recurrence calculation)
   - TaskRepository handles storage and queries (get_overdue, get_due_soon)
   - Commands handle use case orchestration (toggle with recurrence handling)
   - UI handles presentation (reminder display, overdue formatting)
   - This feature extends each layer independently

4. **No External Dependencies (for core features)**: ⚠️ ACCEPTABLE DEVIATION
   - Current: pytest only (dev dependency)
   - This feature: May need `python-dateutil` for month-end edge cases (Jan 31 → Feb 28/29)
   - Alternative: Implement manual month-end logic using standard library only
   - Decision: Start with standard library, add dateutil only if edge cases prove complex

5. **Console-First Interface**: ✅ PASS
   - stdin/stdout for I/O
   - Clear text-based menus
   - This feature adds startup reminders and overdue indicators
   - No changes to interface paradigm

**Violations**: None (dateutil dependency is conditional and can be avoided)

**Re-check Required**: After Phase 1 design artifacts (data-model.md, contracts/)

## Project Structure

### Documentation (this feature)

```text
specs/003-todo-advanced/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── task-service-api.md
├── checklists/
│   └── requirements.md  # Quality validation (already created)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── domain/
│   ├── __init__.py
│   ├── task.py          # EXTEND: Add due_date, recurrence, create_next_occurrence()
│   ├── priority.py      # EXISTING: From 002-todo-organization
│   └── recurrence.py    # NEW: Recurrence enum (DAILY, WEEKLY, MONTHLY, NONE)
├── storage/
│   ├── __init__.py
│   └── task_repository.py  # EXTEND: Add get_overdue(), get_due_soon(), toggle with recurrence
├── commands/
│   ├── __init__.py
│   ├── add_task.py      # EXTEND: Accept due_date and recurrence
│   ├── update_task.py   # EXTEND: Update due_date and recurrence
│   ├── toggle_complete.py  # EXTEND: Handle recurring task auto-creation
│   ├── view_tasks.py    # EXISTING: No changes needed
│   └── ... (other commands from 001/002)
├── ui/
│   ├── __init__.py
│   ├── console.py       # EXTEND: Parse due_date and recurrence, show reminders
│   ├── formatter.py     # EXTEND: Format due dates and recurrence indicators
│   └── validators.py    # EXTEND: Validate YYYY-MM-DD format, validate recurrence
└── main.py              # EXTEND: Display reminders on startup

tests/
├── unit/
│   ├── test_task.py     # EXTEND: Test recurrence calculation, overdue detection
│   ├── test_recurrence.py  # NEW: Test recurrence enum and date calculations
│   ├── test_repository.py  # EXTEND: Test get_overdue, get_due_soon
│   └── test_commands.py # EXTEND: Test recurring task toggle behavior
├── integration/
│   └── test_workflows.py  # EXTEND: Test end-to-end recurring task flow
└── acceptance/
    └── test_scenarios.py  # EXTEND: Test user stories (due dates, recurrence, reminders)
```

**Structure Decision**: Single project structure (Option 1) maintained from 001-todo-basic and 002-todo-organization. Layered architecture with domain → storage → commands → UI separation ensures modularity for future extensions (e.g., persistent storage, cloud sync, AI scheduling). New Recurrence enum follows same pattern as Priority enum from 002.

## Complexity Tracking

**No violations requiring justification**. All design decisions align with existing architecture patterns.

## Key Design Decisions

### Decision 1: Due Date Storage Format

**Options Considered**:
1. Store as Python `date` object
2. Store as string in YYYY-MM-DD format
3. Store as Unix timestamp

**Chosen**: String in YYYY-MM-DD format (Option 2)

**Rationale**:
- Simple input/output validation (single regex pattern)
- No timezone concerns (date-only, no datetime)
- Human-readable in debug/logs
- Easy comparison for overdue detection using string comparison or date.fromisoformat()
- Matches ISO 8601 standard (international compatibility)

**Tradeoffs**:
- Requires parsing to date object for date arithmetic
- Slightly more storage than timestamp (10 bytes vs 8)
- Acceptable: Performance impact negligible for <1000 tasks

### Decision 2: Recurrence Pattern Storage

**Options Considered**:
1. Enum with DAILY, WEEKLY, MONTHLY, NONE
2. String with validation ("daily", "weekly", "monthly", "none")
3. Integer code (1=daily, 2=weekly, 3=monthly, 0=none)

**Chosen**: Enum with Recurrence.DAILY, Recurrence.WEEKLY, Recurrence.MONTHLY, Recurrence.NONE (Option 1)

**Rationale**:
- Type-safe (prevents invalid values at compile time)
- Consistent with Priority enum pattern from 002-todo-organization
- Enum.value provides string for display ("Daily", "Weekly", "Monthly")
- Easy to extend in future (e.g., add YEARLY, CUSTOM)

**Tradeoffs**:
- Slightly more code than string validation
- Acceptable: Consistency and type safety outweigh minimal complexity

### Decision 3: Recurring Task Next Occurrence Calculation

**Options Considered**:
1. Calculate in TaskRepository when task is toggled complete
2. Calculate in ToggleCompleteCommand
3. Calculate in Task entity itself (domain logic)

**Chosen**: Calculate in Task entity with `create_next_occurrence()` method (Option 3)

**Rationale**:
- Domain logic belongs in domain model (Single Responsibility)
- Task knows its own recurrence pattern and due date
- Testable independently of storage and commands
- Enables future enhancements (e.g., skip weekends, custom patterns)

**Tradeoffs**:
- Task entity grows slightly larger
- Acceptable: Still focused on task lifecycle logic

### Decision 4: Recurring Task Creation Trigger

**Options Considered**:
1. Auto-create on toggle complete (when task marked complete)
2. Auto-create on delete (when task deleted)
3. Auto-create on view (lazy creation when list is viewed)
4. Batch creation (create all future occurrences upfront)

**Chosen**: Auto-create on toggle complete (Option 1)

**Rationale**:
- Matches user expectation (FR-014: "When a recurring task is marked complete, system MUST automatically create a new instance")
- Prevents clutter (no future tasks until current is done)
- Enables skipping (user can delete recurring task without creating futures)
- Clear trigger point for testing

**Tradeoffs**:
- User must complete task to see next occurrence (can't view future schedule)
- Acceptable: Matches spec requirement and console app simplicity

### Decision 5: Overdue Detection

**Options Considered**:
1. Check on every task display (real-time calculation)
2. Cache overdue status on task (updated on date change)
3. Separate service layer for date comparisons

**Chosen**: Real-time calculation on every task display (Option 1)

**Rationale**:
- Simple: Single source of truth (current date vs due_date)
- No state management complexity
- Performance negligible for <1000 tasks (<1ms per task)
- Always accurate (no cache invalidation issues)

**Tradeoffs**:
- Repeated date comparisons (once per task per display)
- Acceptable: Performance budget <2 seconds for 100 tasks easily met

### Decision 6: Reminder Display Location

**Options Considered**:
1. Display on app startup only
2. Display on every task list view
3. Display on both startup and list view
4. Separate "reminders" command

**Chosen**: Display on app startup only (Option 1)

**Rationale**:
- Matches FR-021: "System MUST display reminder summary when application starts"
- Non-intrusive (user sees once per session)
- Encourages action (first thing user sees)
- Simple implementation (single call in main.py startup)

**Tradeoffs**:
- User might forget after startup (no persistent reminder)
- Acceptable: Console app limitation, matches spec requirement

### Decision 7: Month-End Recurrence Handling

**Options Considered**:
1. Use python-dateutil for robust month arithmetic
2. Manual implementation with edge case handling
3. Clamp to last day of month (Jan 31 → Feb 28)
4. Skip invalid dates (Jan 31 → Mar 31, skip Feb)

**Chosen**: Manual implementation with clamping (Option 2 + Option 3 combined)

**Rationale**:
- No external dependency (meets Constitution principle)
- Clamping matches user expectation (monthly bill due on 31st → due on last day of Feb)
- Python standard library calendar module provides monthrange for last day
- Testable with clear edge cases (Jan 31, May 31, Dec 31)

**Tradeoffs**:
- More complex than dateutil (requires manual month/year increment and clamping)
- Acceptable: Complexity isolated in single function, well-tested

## Research Phase 0 Findings

The following unknowns were identified and will be researched in Phase 0:

1. **Date Validation Best Practices**: Research Python date validation patterns (strptime vs fromisoformat, error messages)
2. **Recurrence Calculation Edge Cases**: Identify all edge cases for monthly recurrence (Feb 28/29, 30-day months, 31-day months)
3. **Overdue Display Patterns**: Research console formatting for visual highlighting (ANSI colors vs text markers)
4. **Reminder Summary Format**: Best practices for concise reminder messages (counts vs lists, emoji indicators)

**Output**: Phase 0 will generate `research.md` with findings and concrete decisions.

## Phase 1 Design Artifacts

Phase 1 will generate:

1. **data-model.md**:
   - Extended Task entity with due_date, recurrence, is_overdue() method, create_next_occurrence() method
   - Recurrence enum definition
   - Reminder view specification

2. **contracts/task-service-api.md**:
   - Repository method signatures: get_overdue(), get_due_soon(days=3), toggle_with_recurrence(task_id)
   - Validator signatures: validate_due_date(date_str), validate_recurrence(recurrence_str)
   - Formatter signatures: format_due_date(date_str), format_recurrence(recurrence)

3. **quickstart.md**:
   - User guide with examples: creating tasks with due dates, setting recurrence, viewing reminders
   - Console output examples showing overdue indicators and recurrence symbols

## Phase 2 Task Generation

Phase 2 (`/sp.tasks` command) will break down implementation into testable tasks organized by user story:

- **US1 - Due Dates (P1/MVP)**: ~15 tasks (extend Task, add validators, update commands, format display, test overdue)
- **US2 - Recurring Tasks (P2)**: ~20 tasks (add Recurrence enum, implement create_next_occurrence, modify toggle, test edge cases)
- **US3 - Reminders (P3)**: ~10 tasks (add get_overdue/get_due_soon, implement startup display, format reminder messages)
- **Polish & Integration**: ~5 tasks (backward compatibility tests, performance validation, documentation)

**Total estimated**: ~50 tasks with clear acceptance criteria and independent testability per user story.

---

**Next Command**: `/sp.tasks` to generate detailed task breakdown, or continue with Phase 0 research if unknowns require resolution first.
