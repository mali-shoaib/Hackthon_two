# Implementation Plan: Todo Basic Level - Core Essentials

**Branch**: `001-todo-basic` | **Date**: 2025-12-30 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-basic/spec.md`

## Summary

This plan defines the implementation architecture for a console-based Python todo application with five core features: add tasks (title + description), view task list, update task details, toggle completion status, and delete tasks. The solution uses in-memory storage with a layered architecture (Console UI → Application Logic → Domain Model → In-Memory Storage) to ensure clean separation of concerns and testability. The implementation follows spec-driven development principles with research-concurrent execution, acceptance-criteria-based validation, and clear traceability from requirements to code.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (standard library only for Basic Level)
**Storage**: In-memory dictionary (no persistence for Basic Level)
**Testing**: pytest with acceptance-criteria-based test cases
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Sub-second response time for all operations with up to 1000 tasks
**Constraints**: UTF-8 character support, memory-only storage (no files/databases), single-user session
**Scale/Scope**: 5 core features, ~500 lines of code, single-session usage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Note**: The constitution file is currently a template with placeholders. Since no concrete principles are defined yet, this check will use baseline software engineering best practices:

| Principle | Status | Notes |
|-----------|--------|-------|
| Simplicity | ✓ PASS | In-memory storage, no external dependencies, standard library only |
| Testability | ✓ PASS | Layered architecture enables unit and integration testing |
| Single Responsibility | ✓ PASS | Separation: Domain model, storage, application logic, console UI |
| No Premature Optimization | ✓ PASS | Basic data structures (dict), no caching/indexing until needed |
| Clear Error Handling | ✓ PASS | All FR requirements include error cases and user-friendly messages |

**Constitution Status**: PASS ✓ (baseline principles satisfied; constitution customization recommended via `/sp.constitution`)

## Architecture Sketch

### Layered Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Console UI Layer                        │
│  (User interaction, input parsing, output formatting)        │
│  - Display menus and prompts                                 │
│  - Parse user commands                                       │
│  - Format task lists and messages                            │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  Application Logic Layer                     │
│  (Command handling, validation, orchestration)               │
│  - AddTaskCommand, ViewTasksCommand, etc.                    │
│  - Input validation (title required, ID exists)              │
│  - Error handling and user feedback                          │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    Domain Model Layer                        │
│  (Business entities and rules)                               │
│  - Task entity (id, title, description, is_complete)         │
│  - Business logic (validation rules, state transitions)      │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  In-Memory Storage Layer                     │
│  (Data persistence within session)                           │
│  - TaskRepository (CRUD operations)                          │
│  - Dictionary-based storage {id: Task}                       │
│  - Auto-incrementing ID generator                            │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow Examples

**Add Task Flow:**
```
User Input → Console UI (parse) → AddTaskCommand (validate)
→ Task (create) → TaskRepository (store) → Success Message → Console UI
```

**View Tasks Flow:**
```
User Input → Console UI → ViewTasksCommand → TaskRepository (fetch all)
→ Task list → Console UI (format with ✔/✖) → Display
```

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-basic/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── console-interface.md
├── checklists/
│   └── requirements.md  # Spec validation (complete)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created yet)
```

### Source Code (repository root)

```text
src/
├── domain/
│   ├── __init__.py
│   └── task.py              # Task entity with validation
├── storage/
│   ├── __init__.py
│   └── task_repository.py   # In-memory CRUD operations
├── commands/
│   ├── __init__.py
│   ├── add_task.py          # Add task command
│   ├── view_tasks.py        # View tasks command
│   ├── update_task.py       # Update task command
│   ├── toggle_complete.py   # Toggle completion command
│   └── delete_task.py       # Delete task command
├── ui/
│   ├── __init__.py
│   ├── console.py           # Console I/O handling
│   └── formatter.py         # Output formatting (task list, messages)
└── main.py                  # Application entry point and command loop

tests/
├── unit/
│   ├── test_task.py         # Domain model tests
│   ├── test_repository.py   # Storage layer tests
│   └── test_commands.py     # Command logic tests
├── integration/
│   └── test_workflows.py    # End-to-end workflow tests
└── acceptance/
    └── test_scenarios.py    # Spec acceptance criteria validation
```

**Structure Decision**: Single project structure selected. The Basic Level requires no web/mobile components, only a console application. The layered structure (domain, storage, commands, ui) provides clear separation of concerns and enables independent testing of each layer. This structure also supports future phases (Intermediate/Advanced) by allowing additional layers (e.g., persistence, API) without restructuring core components.

## Complexity Tracking

No constitution violations detected. All decisions align with simplicity and baseline best practices.

## Phase-Based Plan

### Phase 0: Outline & Research

**Goal**: Resolve technical unknowns and establish implementation patterns without large upfront research.

**Approach**: Research-concurrent (research happens while building, not before). Focus on just-in-time decision-making based on immediate needs.

**Research Tasks**:

1. **Python Console I/O Best Practices**
   - Question: What's the recommended pattern for console menu systems in Python?
   - Scope: Input validation, error handling, cross-platform compatibility
   - Output: Console I/O pattern decision in research.md

2. **Task ID Generation Strategy**
   - Question: How should task IDs be generated and managed in-memory?
   - Options: UUID, auto-increment integer, timestamp-based
   - Output: ID strategy decision in research.md

3. **In-Memory Storage Pattern**
   - Question: What data structure provides efficient CRUD for tasks?
   - Options: Dictionary (by ID), List with linear search, Custom index
   - Output: Storage pattern decision in research.md

4. **Testing Strategy for Console Apps**
   - Question: How to test console I/O without manual interaction?
   - Scope: Mock stdin/stdout, acceptance test patterns
   - Output: Testing approach in research.md

5. **Error Message Standards**
   - Question: What makes error messages "clear and user-friendly" (per FR-012)?
   - Scope: Message format, tone, actionability
   - Output: Error message guidelines in research.md

**Output Artifact**: `specs/001-todo-basic/research.md`

**Research Citation Rules**: All research findings must follow APA format if external sources are referenced. For internal design decisions based on spec requirements, cite the spec (e.g., "per FR-011, title validation is required").

### Phase 1: Foundation (Core Implementation Design)

**Prerequisites**: Phase 0 research.md complete

**Goal**: Define data model, contracts, and quickstart guide based on research findings.

#### 1.1 Data Model Definition

**Input**: Functional requirements FR-001 to FR-015 from spec.md

**Process**:
- Extract entities: Task (primary entity)
- Define attributes from requirements:
  - `id`: integer, unique, auto-generated, never reused (FR-003, Assumption: auto-increment)
  - `title`: string, required, non-empty (FR-001, FR-011)
  - `description`: string, optional, can be empty (FR-002)
  - `is_complete`: boolean, default False (FR-004, FR-009)
- Define validation rules:
  - Title validation: non-empty string
  - ID validation: positive integer, exists in storage
- Define state transitions:
  - Incomplete → Complete (FR-009)
  - Complete → Incomplete (FR-009)

**Output Artifact**: `specs/001-todo-basic/data-model.md`

#### 1.2 Console Interface Contract

**Input**: User stories and acceptance scenarios from spec.md

**Process**:
- Define command interface for each user action:
  - Add task: `add <title> [--description <desc>]`
  - View tasks: `list` or `view`
  - Update task: `update <id> [--title <new_title>] [--description <new_desc>]`
  - Toggle completion: `toggle <id>` or `complete <id>`
  - Delete task: `delete <id>`
  - Exit: `quit` or `exit`
- Define output formats:
  - Task list format: `[ID] [✔/✖] Title - Description`
  - Success messages: `Task <id> added/updated/deleted successfully`
  - Error messages: `Error: Task <id> not found` (per FR-012)
- Define input validation:
  - Required parameters (title for add, id for update/delete/toggle)
  - Error responses for invalid input

**Output Artifact**: `specs/001-todo-basic/contracts/console-interface.md`

#### 1.3 Quickstart Guide

**Input**: Success criteria SC-001 to SC-009 from spec.md

**Process**:
- Write user-facing quickstart covering:
  - How to run the application
  - Five core workflows (add, view, update, toggle, delete)
  - Example session demonstrating all features
  - Expected response times (SC-001, SC-002)
  - Common error scenarios

**Output Artifact**: `specs/001-todo-basic/quickstart.md`

#### 1.4 Agent Context Update

**Process**:
- Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType claude`
- Add Python 3.11+, pytest, console application context
- Preserve manual additions between markers

**Output**: Updated agent context file (`.claude/` or `.specify/agent/`)

### Phase 2: Analysis (Edge Cases & Behavior)

**Prerequisites**: Phase 1 artifacts complete

**Goal**: Document edge case handling and system behavior boundaries.

**Analysis Tasks**:

1. **Edge Case Matrix** (from spec.md edge cases section):
   - Long titles (1000+ characters): behavior decision needed
   - Special characters/emojis: UTF-8 support confirmed (Assumption: UTF-8 encoding)
   - Invalid input types: validation and error handling
   - Empty task list: display message "No tasks found"
   - Repeated operations: idempotent behavior
   - Task ID reuse: never reused (Assumption: monotonic increment)

2. **Error Handling Inventory**:
   - Map each error scenario to FR-012 requirement
   - Define error message for each case
   - Confirm no crashes (SC-006, SC-008)

3. **Validation Coverage**:
   - Cross-reference FR-011 (title validation) with all operations
   - Confirm ID validation for update/delete/toggle operations

**Output**: Edge case documentation added to plan.md and data-model.md

### Phase 3: Synthesis (User Experience & Outputs)

**Prerequisites**: Phase 2 analysis complete

**Goal**: Define complete user interaction flows and output specifications.

**Synthesis Tasks**:

1. **User Workflow Documentation**:
   - End-to-end scenario: add → view → toggle → update → delete (SC-009: under 30 seconds)
   - Confirm each workflow step matches acceptance scenarios
   - Validate output formats match console-interface contract

2. **Output Specification**:
   - Task list rendering with ✔/✖ symbols (FR-006)
   - Confirmation messages (FR-013)
   - Error messages (FR-012)
   - Response time expectations (SC-001, SC-002)

3. **Traceability Matrix**:
   - Map each FR to code module/function
   - Map each acceptance scenario to test case
   - Confirm 100% requirement coverage

**Output**: Traceability documentation added to plan.md

## Decisions Needing Documentation

### Decision 1: In-Memory Storage Implementation

**Decision Name**: In-Memory Storage Data Structure

**Options Considered**:
1. Dictionary with integer keys: `{1: Task, 2: Task, ...}`
2. List with linear search: `[Task, Task, ...]`
3. Custom class with indexed access

**Chosen Option**: Dictionary with integer keys (Option 1)

**Rationale**:
- O(1) lookup by ID for update/delete/toggle operations (performance goal: sub-second)
- Simple implementation with Python's built-in `dict`
- Direct mapping from task ID to task object
- Efficient for scale target (up to 1000 tasks)

**Tradeoffs**:
- Memory overhead: Dictionary uses more memory than list, but negligible for 1000 tasks
- Order preservation: Python 3.7+ dicts maintain insertion order, supporting chronological view
- ID gaps: Deleted tasks leave gaps in ID sequence, but IDs never reused (per assumption)

### Decision 2: Task ID Strategy

**Decision Name**: Task Identification and Generation

**Options Considered**:
1. Auto-incrementing integer starting from 1
2. UUID (universally unique identifier)
3. Timestamp-based ID

**Chosen Option**: Auto-incrementing integer starting from 1 (Option 1)

**Rationale**:
- Spec assumption: "Task IDs are auto-incremented integers starting from 1"
- User-friendly: Short, memorable IDs for console interaction
- Deterministic ordering: IDs reflect creation order
- Simple implementation: Single counter variable

**Tradeoffs**:
- Not globally unique: IDs only unique within session (acceptable for in-memory, single-session app)
- ID gaps after deletion: Gaps exist but IDs never reused (per spec assumption)
- Predictability: Sequential IDs are predictable (not a security concern for Basic Level)

### Decision 3: Module/File Separation

**Decision Name**: Code Organization and Module Structure

**Options Considered**:
1. Single file: All code in `main.py`
2. Layer-based modules: Separate domain, storage, commands, UI
3. Feature-based modules: One module per user story

**Chosen Option**: Layer-based modules (Option 2)

**Rationale**:
- Separation of concerns: Each layer has single responsibility
- Testability: Each layer can be tested independently
- Future extensibility: Easy to add persistence layer, API layer, etc. in future phases
- Code clarity: Non-functional success criterion from spec.md

**Tradeoffs**:
- More files: ~10 files vs 1, but improves maintainability
- Import overhead: Minimal for small application
- Over-engineering risk: Mitigated by keeping modules simple (no abstractions beyond needed)

### Decision 4: Command Pattern vs Procedural

**Decision Name**: Application Logic Architecture

**Options Considered**:
1. Command pattern: Separate command classes for each operation
2. Procedural: Functions for each operation
3. Class-based service: Single TodoService with methods

**Chosen Option**: Command pattern (Option 1)

**Rationale**:
- Extensibility: Easy to add new commands in future phases
- Testability: Each command is independently testable
- Separation: Each command encapsulates validation, execution, error handling
- Consistency: Matches layered architecture approach

**Tradeoffs**:
- More classes: 5 command classes vs 5 functions, slightly more boilerplate
- Overkill for basic CRUD: True, but provides clean structure for future growth
- Learning curve: Minimal, standard pattern in Python

### Decision 5: Console Interface Design

**Decision Name**: User Interaction Pattern

**Options Considered**:
1. Command-line arguments: `python todo.py add "Task title"`
2. Interactive menu: Numbered menu with input prompts
3. REPL-style: Command prompt with typed commands

**Chosen Option**: REPL-style command prompt (Option 3)

**Rationale**:
- Continuous session: Aligns with "application runs in a single session" assumption
- Natural workflow: Users perform multiple operations without restarting app
- User-friendly: Clear prompts, immediate feedback
- Testing: Easier to mock stdin/stdout for automated tests

**Tradeoffs**:
- Session-based only: Not suitable for scripting (acceptable for Basic Level)
- More complex input parsing: Requires command parser, but manageable
- No batch operations: Each command executed individually (acceptable per spec)

### Decision 6: Error Handling Strategy

**Decision Name**: Error Handling and User Feedback

**Options Considered**:
1. Exceptions with try/catch at UI layer
2. Result objects with success/error states
3. Return codes with error messages

**Chosen Option**: Exceptions with try/catch at UI layer (Option 1)

**Rationale**:
- Python idiomatic: Standard exception handling pattern
- Clear separation: Domain/commands raise exceptions, UI catches and displays
- FR-012 compliance: All invalid operations display clear error messages
- SC-006: No crashes, exceptions caught at UI boundary

**Tradeoffs**:
- Exception performance: Negligible for console app with human interaction speed
- Stack traces: Must suppress stack traces in user-facing output, show friendly messages only

## Testing Strategy

### Acceptance-Criteria-Based Validation

All tests directly map to acceptance scenarios in spec.md to ensure full traceability.

**Test Levels**:

1. **Unit Tests** (Domain, Storage, Commands):
   - Test Task entity validation (title required, status toggle)
   - Test TaskRepository CRUD operations
   - Test command validation and execution logic
   - Fast execution (< 1 second total)

2. **Integration Tests** (Workflows):
   - Test complete workflows: add → view → update → delete
   - Test command integration with repository
   - Test error propagation from domain to UI

3. **Acceptance Tests** (Scenarios):
   - One test per acceptance scenario in spec.md
   - Test complete user interactions (mocked console I/O)
   - Validate output format (✔/✖ symbols, messages)

### Manual Console Checks

**Pre-release validation**:
- Interactive testing of all five features
- Verify response times (SC-001, SC-002)
- Test with international characters (UTF-8)
- Test edge cases (long titles, special characters)
- Confirm error messages are clear and actionable

### Validation Mapping Table

| Feature | Functional Req | Acceptance Scenario | Test File | Test Method |
|---------|----------------|---------------------|-----------|-------------|
| Add task with title + desc | FR-001, FR-002 | US1-Scenario1 | test_scenarios.py | test_add_task_with_description |
| Add task with title only | FR-001 | US1-Scenario3 | test_scenarios.py | test_add_task_without_description |
| View all tasks | FR-005, FR-006 | US1-Scenario2 | test_scenarios.py | test_view_task_list |
| Add task without title (error) | FR-011 | US1-Scenario4 | test_scenarios.py | test_add_task_empty_title_error |
| Toggle task complete | FR-009 | US2-Scenario1 | test_scenarios.py | test_mark_task_complete |
| Toggle task incomplete | FR-009 | US2-Scenario2 | test_scenarios.py | test_mark_task_incomplete |
| Toggle invalid ID (error) | FR-014 | US2-Scenario3 | test_scenarios.py | test_toggle_invalid_id_error |
| Update task title | FR-007 | US3-Scenario1 | test_scenarios.py | test_update_task_title |
| Update task description | FR-008 | US3-Scenario2 | test_scenarios.py | test_update_task_description |
| Update task both fields | FR-007, FR-008 | US3-Scenario3 | test_scenarios.py | test_update_task_both_fields |
| Update invalid ID (error) | FR-014 | US3-Scenario4 | test_scenarios.py | test_update_invalid_id_error |
| Update with empty title (error) | FR-011 | US3-Scenario5 | test_scenarios.py | test_update_empty_title_error |
| Delete task | FR-010 | US4-Scenario1 | test_scenarios.py | test_delete_task |
| Delete invalid ID (error) | FR-014 | US4-Scenario2 | test_scenarios.py | test_delete_invalid_id_error |
| Deleted task not in list | FR-010 | US4-Scenario3 | test_scenarios.py | test_deleted_task_not_visible |

**Coverage Target**: 100% of acceptance scenarios (15 scenarios = 15 tests minimum)

### Test Execution Strategy

**During Implementation** (/sp.implement):
- Red-Green-Refactor cycle per task
- Write failing test first (acceptance scenario)
- Implement minimum code to pass
- Refactor for clarity

**Pre-Commit**:
- Run full test suite: `pytest tests/`
- Verify all 15 acceptance tests pass
- Check manual console smoke test

**Definition of Done**:
- All acceptance tests passing
- Manual console validation complete
- No unhandled exceptions in normal/edge cases

## Quality Validation Checklist

### MVP Completeness
- [ ] All 5 core features implemented (add, view, update, toggle, delete)
- [ ] All 15 functional requirements satisfied (FR-001 to FR-015)
- [ ] All 4 user stories with acceptance scenarios passing
- [ ] All edge cases handled gracefully

### Code Clarity
- [ ] Layered architecture implemented (domain, storage, commands, UI)
- [ ] Single Responsibility Principle followed in each module
- [ ] No code duplication (DRY principle)
- [ ] Clear naming conventions (descriptive variable/function names)
- [ ] Docstrings for public classes/methods

### Spec Traceability
- [ ] Each FR maps to code module/function
- [ ] Each acceptance scenario maps to test case
- [ ] Validation mapping table complete (see Testing Strategy section)
- [ ] All assumptions from spec documented in code comments

### Console Reliability
- [ ] No crashes on invalid input (SC-006)
- [ ] Continuous operation during session (SC-008)
- [ ] Sub-second response times (SC-001, SC-002)
- [ ] Clear error messages for all failures (FR-012)
- [ ] Confirmation messages for all successes (FR-013)
- [ ] UTF-8 character support verified
- [ ] Cross-platform compatibility (Windows, macOS, Linux)

### Test Coverage
- [ ] All 15 acceptance scenarios have passing tests
- [ ] Unit tests for domain model, repository, commands
- [ ] Integration tests for workflows
- [ ] Manual console validation completed
- [ ] Edge case tests passing

## Exit Criteria (Definition of Done)

The `/sp.plan` command is complete when ALL of the following artifacts are delivered:

### Phase 0 Deliverables
- [x] `specs/001-todo-basic/research.md` created
- [ ] All NEEDS CLARIFICATION items resolved
- [ ] Research findings documented with decisions and rationale

### Phase 1 Deliverables
- [ ] `specs/001-todo-basic/data-model.md` created with Task entity definition
- [ ] `specs/001-todo-basic/contracts/console-interface.md` created with command specifications
- [ ] `specs/001-todo-basic/quickstart.md` created with user guide
- [ ] Agent context updated with Python/pytest/console context

### Plan Quality Gates
- [x] Technical Context section complete (no NEEDS CLARIFICATION remaining)
- [x] Constitution Check passed
- [x] All 6 architectural decisions documented with options, rationale, tradeoffs
- [x] Testing strategy defined with validation mapping table
- [x] Quality checklist complete
- [x] Project structure defined (source code + documentation)
- [x] Phase-based plan with clear prerequisites and outputs

### Traceability
- [x] All 15 functional requirements addressed in architecture
- [x] All 4 user stories mapped to features/commands
- [x] All edge cases from spec identified in Analysis phase
- [x] Success criteria mapped to testing strategy

### Ready for Next Phase
- [ ] Plan reviewed and approved (awaiting user confirmation)
- [ ] Ready for `/sp.tasks` (task breakdown from this plan)

---

**Next Steps**:
1. Execute Phase 0 research tasks → generate `research.md`
2. Execute Phase 1 design tasks → generate `data-model.md`, `contracts/`, `quickstart.md`
3. Update agent context
4. Report completion and request user approval
5. Proceed to `/sp.tasks` for task breakdown

**Status**: Plan structure complete, proceeding to Phase 0 research
