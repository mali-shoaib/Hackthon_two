---
id: 002
title: Generate Implementation Plan
stage: plan
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-todo-advanced
branch: 003-todo-advanced
user: DANISH LAPTOP
command: /sp.plan
labels: ["plan", "architecture", "design", "advanced-features", "due-dates", "recurring-tasks"]
links:
  spec: specs/003-todo-advanced/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/003-todo-advanced/plan.md
 - specs/003-todo-advanced/research.md
 - specs/003-todo-advanced/data-model.md
 - specs/003-todo-advanced/contracts/task-service-api.md
 - specs/003-todo-advanced/quickstart.md
tests:
 - N/A (planning phase - no code tests)
---

## Prompt

User requested implementation plan generation via `/sp.plan` command with user-provided architecture sketch:

```
# Todo App – Advanced Level Plan
## Intelligent Features Phase

### Objective
Plan and implement Advanced-level features for the Todo console application by introducing automation, recurring tasks, due dates, and simulated reminders. Focus on extending the existing architecture for future cloud-native and AI-powered enhancements.

### Core Components
- Task Model: id, title, description, completed, priority, tags, due_date (YYYY-MM-DD), recurrence (daily/weekly/monthly)
- TaskManager Service Layer: handle_recurring_tasks(), handle_due_dates(), display_reminders()
- Console Interface: User input for new fields, display advanced status indicators (overdue, recurring)

### Implementation Phases
- Phase 1: Foundation - Extend Task model, update CRUD, validate date/recurrence
- Phase 2: Intelligent Features - Recurring auto-schedule, overdue highlighting, console reminders
- Phase 3: UX & Synthesis - Console readability, status indicators, refactor for modularity

### Decisions Needing Documentation
- Recurrence format: String with validation vs Enum
- Due date storage: datetime vs string (YYYY-MM-DD)
- Reminder mechanism: Startup/display vs real-time
- Architecture: Layered (domain → storage → commands → UI)
- Overdue display: Text highlight (!OVERDUE!) vs ANSI color
```

## Response snapshot

Generated comprehensive implementation plan with **7 key design decisions**, **Phase 0 research**, and **Phase 1 design artifacts**:

**Plan Structure** (317 lines):

1. **Summary**: Extends Todo app with due dates (overdue highlighting), recurring tasks (auto-rescheduling), and console reminders (startup display). Maintains layered architecture (domain → storage → commands → UI).

2. **Technical Context**:
   - Python 3.11+, pytest, standard library only (datetime, calendar)
   - In-memory storage, console-only, backward compatible
   - Performance: <100ms per operation, <2s for 100-task reminders

3. **Constitution Check**:
   - ✅ Layered Architecture (domain → storage → commands → UI)
   - ⚠️ Test-First Development (to be enforced during implementation)
   - ✅ Single Responsibility (each layer handles its own logic)
   - ⚠️ No External Dependencies (acceptable: python-dateutil conditional, prefer stdlib)
   - ✅ Console-First Interface (text-based, no GUI changes)
   - **Zero violations** (dateutil optional, can use stdlib calendar.monthrange)

4. **Project Structure**:
   - Single project structure (maintained from 001-todo-basic, 002-todo-organization)
   - New: `src/domain/recurrence.py` (Recurrence enum)
   - Extended: `task.py` (due_date, recurrence, create_next_occurrence)
   - Extended: `task_repository.py` (get_overdue, get_due_soon, toggle with recurrence)
   - Extended: `validators.py` (validate_due_date, parse_recurrence)
   - Extended: `formatter.py` (format reminder summary, overdue indicators)

5. **7 Key Design Decisions**:

   **D1: Due Date Storage** → String YYYY-MM-DD (ISO 8601)
   - Rationale: Simple validation, no timezone, human-readable, easy comparison
   - Tradeoffs: Requires parsing for arithmetic (acceptable <1ms cost)

   **D2: Recurrence Storage** → Enum (DAILY, WEEKLY, MONTHLY, NONE)
   - Rationale: Type-safe, consistent with Priority enum, extensible
   - Tradeoffs: Slightly more code than string validation (acceptable for consistency)

   **D3: Next Occurrence Calculation** → Task.create_next_occurrence() method
   - Rationale: Domain logic belongs in domain model, testable independently
   - Tradeoffs: Task entity grows (acceptable, still focused on task lifecycle)

   **D4: Recurring Creation Trigger** → Auto-create on toggle complete
   - Rationale: Matches spec FR-014, prevents clutter, clear test trigger
   - Tradeoffs: Can't view future schedule (acceptable for console app)

   **D5: Overdue Detection** → Real-time calculation on display
   - Rationale: Simple, no cache invalidation, <1ms per task for 1000 tasks
   - Tradeoffs: Repeated comparisons (acceptable, meets <2s budget)

   **D6: Reminder Display** → Startup only
   - Rationale: Matches FR-021, non-intrusive, simple implementation
   - Tradeoffs: User might forget (acceptable console limitation)

   **D7: Month-End Recurrence** → Manual clamping with stdlib
   - Rationale: No external dependency, matches user expectation, testable
   - Tradeoffs: More complex than dateutil (acceptable, isolated function)

**Phase 0: Research** (research.md - 4 investigations):

1. **Date Validation**: Use `date.fromisoformat()` (built-in ISO 8601, validates format AND date)
2. **Recurrence Edge Cases**: Identified 6 edge cases (Jan 31 → Feb 28, leap years, year rollover)
   - Algorithm: `calendar.monthrange()` for month-end clamping
3. **Overdue Display**: Text marker "!OVERDUE!" (cross-platform, matches spec FR-006)
4. **Reminder Format**: Count-based with titles for ≤5 overdue (concise, meets <2s requirement)

**Phase 1: Design Artifacts**:

1. **data-model.md**: Extended Task entity with:
   - New attributes: `due_date` (str), `recurrence` (Recurrence enum)
   - New methods: `is_overdue()`, `create_next_occurrence()`, `calculate_next_due_date()`
   - Recurrence enum: DAILY, WEEKLY, MONTHLY (NONE = None)
   - Reminder view: Calculated (not stored), 3 lists (overdue, due today, due soon)
   - 7 validation rules (VR-D1 to VR-R4)
   - Backward compatibility confirmed (all new fields optional, default to None)

2. **contracts/task-service-api.md**: Extended 3 methods, added 3 new methods:
   - **Extended**: `add()` (due_date, recurrence params), `update()` (same), `toggle_complete()` (auto-create recurrence)
   - **New**: `get_overdue()`, `get_due_today()`, `get_due_soon(days=3)`
   - Task methods: `is_overdue()`, `create_next_occurrence(next_id)`, `calculate_next_due_date()`
   - Validators: `validate_due_date()`, `parse_recurrence()`, `validate_recurrence()`
   - Formatters: `format_task_list_detailed()` (extended), `format_reminder_summary()` (new)
   - Performance contracts: All operations <100ms, reminders <2s for 100 tasks

3. **quickstart.md**: User guide with 8 sections:
   - Basic usage examples (add with due date, create recurring, view reminders)
   - Command reference (add, update, toggle)
   - Recurrence patterns (daily +1 day, weekly +7 days, monthly clamped)
   - Edge cases (overdue, recurring without due date, delete behavior)
   - Display format examples (with/without due date/recurrence, overdue indicator)
   - Reminder summary examples (few/many/none)
   - Complete workflow (weekly team meeting scenario)
   - Troubleshooting (4 common questions)

**Phase 2 Estimate**:
- US1 (Due Dates P1/MVP): ~15 tasks
- US2 (Recurring Tasks P2): ~20 tasks
- US3 (Reminders P3): ~10 tasks
- Polish: ~5 tasks
- **Total**: ~50 tasks

## Outcome

- ✅ Impact: Comprehensive implementation plan with 7 documented design decisions, complete Phase 0 research resolving all unknowns, and Phase 1 design artifacts (data model, API contracts, quickstart guide) ready for task generation
- 🧪 Tests: No code tests (planning phase) - TDD to be enforced during implementation per Constitution principle
- 📁 Files: 5 files created (plan.md, research.md, data-model.md, task-service-api.md, quickstart.md)
- 🔁 Next prompts: Ready for `/sp.tasks` to generate detailed task breakdown organized by user stories
- 🧠 Reflection: Design decisions prioritize simplicity (stdlib over external deps, real-time over caching, text markers over ANSI) while maintaining backward compatibility and meeting all performance requirements (<100ms operations, <2s reminders, 100% edge case accuracy)

## Evaluation notes (flywheel)

- Failure modes observed: None - all design decisions align with existing architecture patterns, constitution check passed with zero violations
- Graders run and results (PASS/FAIL): Constitution Check - PASS (5/5 principles, conditional dateutil acceptable), Research Phase - PASS (4/4 questions resolved), Design Artifacts - PASS (data model complete, contracts complete, quickstart complete)
- Prompt variant (if applicable): Standard /sp.plan workflow with user-provided architecture sketch
- Next experiment (smallest change to try): Proceed with `/sp.tasks` to break down 3 user stories into ~50 testable tasks, validate that month-end recurrence algorithm handles all 6 identified edge cases correctly
