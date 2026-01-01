# Tasks: Todo Basic Level - Core Essentials

**Input**: Design documents from `/specs/001-todo-basic/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Test tasks are included based on the testing strategy in plan.md (acceptance-criteria-based validation with pytest).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (as specified in plan.md)
- All paths below follow the layered architecture: domain/, storage/, commands/, ui/

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: src/{domain,storage,commands,ui}/, tests/{unit,integration,acceptance}/
- [x] T002 Create __init__.py files for all Python packages
- [x] T003 [P] Create requirements.txt with pytest dependency
- [x] T004 [P] Create .gitignore for Python project (venv/, __pycache__/, *.pyc, .pytest_cache/)
- [x] T005 [P] Create README.md with project overview and setup instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Task entity class in src/domain/task.py with attributes (id, title, description, is_complete)
- [x] T007 Add title validation to Task entity (non-empty check, raise ValueError if empty)
- [x] T008 Add toggle_complete() method to Task entity for state transitions
- [x] T009 Create TaskRepository class in src/storage/task_repository.py with dictionary storage and _next_id counter
- [x] T010 Implement TaskRepository.add(title, description) method with ID generation and title validation
- [x] T011 [P] Implement TaskRepository.get(id) method with KeyError for non-existent IDs
- [x] T012 [P] Implement TaskRepository.get_all() method returning list of all tasks
- [x] T013 [P] Implement TaskRepository.update(id, title, description) method with validation
- [x] T014 [P] Implement TaskRepository.delete(id) method with existence check
- [x] T015 [P] Implement TaskRepository.toggle_complete(id) method calling task.toggle_complete()
- [x] T016 Create console UI formatter in src/ui/formatter.py with format_task_list() and format_message() functions
- [x] T017 Create command parser in src/ui/console.py with parse_command(input_string) function

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks with title and optional description, then view all tasks in a formatted list

**Independent Test**: Add multiple tasks (with/without descriptions), view list to verify all tasks displayed with correct IDs, titles, descriptions, and incomplete status (✖)

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T018 [P] [US1] Create acceptance test for US1-Scenario1 (add task with description) in tests/acceptance/test_scenarios.py
- [x] T019 [P] [US1] Create acceptance test for US1-Scenario2 (view task list) in tests/acceptance/test_scenarios.py
- [x] T020 [P] [US1] Create acceptance test for US1-Scenario3 (add task without description) in tests/acceptance/test_scenarios.py
- [x] T021 [P] [US1] Create acceptance test for US1-Scenario4 (add task with empty title error) in tests/acceptance/test_scenarios.py
- [x] T022 [P] [US1] Create unit tests for AddTaskCommand in tests/unit/test_commands.py
- [x] T023 [P] [US1] Create unit tests for ViewTasksCommand in tests/unit/test_commands.py

### Implementation for User Story 1

- [x] T024 [P] [US1] Create AddTaskCommand class in src/commands/add_task.py with execute(title, description) method
- [x] T025 [P] [US1] Create ViewTasksCommand class in src/commands/view_tasks.py with execute() method
- [x] T026 [US1] Integrate AddTaskCommand with TaskRepository (call repository.add, catch ValueError, return success message)
- [x] T027 [US1] Integrate ViewTasksCommand with TaskRepository and formatter (call repository.get_all, format with ✖ symbols)
- [x] T028 [US1] Add 'add' command handler to console.py command dispatcher (parse title and description from input)
- [x] T029 [US1] Add 'list' and 'view' command handlers to console.py command dispatcher
- [x] T030 [US1] Add error handling in console.py for AddTaskCommand (catch exceptions, display user-friendly error messages)
- [x] T031 [US1] Add empty list handling in ViewTasksCommand (display "No tasks found." when list is empty)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add tasks and view them.

---

## Phase 4: User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status to track which tasks are done (✔) vs pending (✖)

**Independent Test**: Create tasks, mark complete (verify ✔ status), mark incomplete (verify ✖ status), confirm status visible in task list

### Tests for User Story 2

- [ ] T032 [P] [US2] Create acceptance test for US2-Scenario1 (mark task complete) in tests/acceptance/test_scenarios.py
- [ ] T033 [P] [US2] Create acceptance test for US2-Scenario2 (mark task incomplete) in tests/acceptance/test_scenarios.py
- [ ] T034 [P] [US2] Create acceptance test for US2-Scenario3 (toggle non-existent ID error) in tests/acceptance/test_scenarios.py
- [ ] T035 [P] [US2] Create unit tests for ToggleCompleteCommand in tests/unit/test_commands.py

### Implementation for User Story 2

- [ ] T036 [US2] Create ToggleCompleteCommand class in src/commands/toggle_complete.py with execute(task_id) method
- [ ] T037 [US2] Integrate ToggleCompleteCommand with TaskRepository (call repository.toggle_complete, handle KeyError)
- [ ] T038 [US2] Add 'toggle', 'complete', and 'incomplete' command handlers to console.py dispatcher
- [ ] T039 [US2] Add task ID validation in console.py (check numeric format, display "Task ID must be a number" error)
- [ ] T040 [US2] Update formatter.py to display ✔ for complete and ✖ for incomplete tasks in format_task_list()
- [ ] T041 [US2] Add confirmation messages for toggle operations ("Task X marked as complete/incomplete")

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add, view, and toggle task completion.

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Users can update task title and/or description to correct mistakes or add details

**Independent Test**: Create task, update title only, update description only, update both together, verify changes reflected in task list

### Tests for User Story 3

- [ ] T042 [P] [US3] Create acceptance test for US3-Scenario1 (update task title) in tests/acceptance/test_scenarios.py
- [ ] T043 [P] [US3] Create acceptance test for US3-Scenario2 (update task description) in tests/acceptance/test_scenarios.py
- [ ] T044 [P] [US3] Create acceptance test for US3-Scenario3 (update both fields) in tests/acceptance/test_scenarios.py
- [ ] T045 [P] [US3] Create acceptance test for US3-Scenario4 (update non-existent ID error) in tests/acceptance/test_scenarios.py
- [ ] T046 [P] [US3] Create acceptance test for US3-Scenario5 (update with empty title error) in tests/acceptance/test_scenarios.py
- [ ] T047 [P] [US3] Create unit tests for UpdateTaskCommand in tests/unit/test_commands.py

### Implementation for User Story 3

- [ ] T048 [US3] Create UpdateTaskCommand class in src/commands/update_task.py with execute(task_id, title, description) method
- [ ] T049 [US3] Integrate UpdateTaskCommand with TaskRepository (call repository.update, handle KeyError and ValueError)
- [ ] T050 [US3] Add 'update' command handler to console.py dispatcher (parse task ID, title, and/or description)
- [ ] T051 [US3] Add parameter validation for update command (require at least title or description to be provided)
- [ ] T052 [US3] Add error handling for empty title on update (display "Title cannot be empty" message)
- [ ] T053 [US3] Add confirmation message for successful updates ("Task X updated successfully")

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, toggle, and update tasks.

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Users can delete tasks that are no longer relevant to keep task list clean

**Independent Test**: Create tasks, delete by ID, verify task no longer in list, confirm appropriate messages shown

### Tests for User Story 4

- [ ] T054 [P] [US4] Create acceptance test for US4-Scenario1 (delete task) in tests/acceptance/test_scenarios.py
- [ ] T055 [P] [US4] Create acceptance test for US4-Scenario2 (delete non-existent ID error) in tests/acceptance/test_scenarios.py
- [ ] T056 [P] [US4] Create acceptance test for US4-Scenario3 (deleted task not in list) in tests/acceptance/test_scenarios.py
- [ ] T057 [P] [US4] Create unit tests for DeleteTaskCommand in tests/unit/test_commands.py

### Implementation for User Story 4

- [ ] T058 [US4] Create DeleteTaskCommand class in src/commands/delete_task.py with execute(task_id) method
- [ ] T059 [US4] Integrate DeleteTaskCommand with TaskRepository (call repository.delete, handle KeyError)
- [ ] T060 [US4] Add 'delete' command handler to console.py dispatcher (parse task ID)
- [ ] T061 [US4] Add confirmation message for successful deletion ("Task X deleted successfully")
- [ ] T062 [US4] Add error message for non-existent task ID ("Error: Task X not found")

**Checkpoint**: All user stories (1-4) should now be independently functional. Full CRUD + toggle operations available.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Application entry point, help system, and quality improvements

- [x] T063 [P] Create main.py application entry point with welcome message and REPL loop
- [x] T064 [P] Add command dispatcher integration in main.py (route commands to appropriate command classes)
- [x] T065 [P] Add 'help' command handler displaying all available commands
- [x] T066 [P] Add 'quit' and 'exit' command handlers with goodbye message
- [x] T067 [P] Add exception handling at UI boundary in main.py (catch all exceptions, suppress stack traces)
- [ ] T068 [P] Create integration tests for complete workflows in tests/integration/test_workflows.py
- [ ] T069 [P] Add unit tests for Task entity in tests/unit/test_task.py
- [ ] T070 [P] Add unit tests for TaskRepository in tests/unit/test_repository.py
- [ ] T071 [P] Add edge case tests (long titles, UTF-8 characters, repeated operations) in tests/acceptance/test_edge_cases.py
- [ ] T072 Validate quickstart.md examples manually (run through all scenarios from quickstart guide)
- [ ] T073 Run full test suite with pytest and verify 100% acceptance scenario coverage
- [ ] T074 [P] Add docstrings to all public classes and methods
- [ ] T075 [P] Code cleanup: Remove any TODOs, debug prints, unused imports

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed) OR sequentially in priority order (P1 → P2 → P3 → P4)
  - **Recommended MVP**: Complete only Phase 3 (User Story 1) first, validate, then add others incrementally
- **Polish (Phase 7)**: Depends on desired user stories being complete (minimum: User Story 1 for MVP)

### User Story Dependencies

- **User Story 1 (P1) - Add and View**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2) - Toggle Complete**: Can start after Foundational (Phase 2) - Independent (but integrates with US1 for viewing status)
- **User Story 3 (P3) - Update Tasks**: Can start after Foundational (Phase 2) - Independent (but integrates with US1 for viewing updates)
- **User Story 4 (P4) - Delete Tasks**: Can start after Foundational (Phase 2) - Independent (but integrates with US1 for viewing deletions)

**Key Insight**: All user stories are independently testable. US2, US3, US4 integrate with US1's view functionality but can be developed in parallel.

### Within Each User Story

1. **Tests FIRST**: Write acceptance tests, ensure they FAIL
2. **Command classes**: Create command classes (can be parallel if different files)
3. **Integration**: Integrate commands with repository and UI
4. **Error handling**: Add validation and error messages
5. **Verify tests PASS**: All acceptance tests for that story should now pass

### Parallel Opportunities

**Within Foundational Phase (T006-T017)**:
- T011, T012, T013, T014, T015 can run in parallel (different repository methods)

**Within User Story 1 (T018-T031)**:
- T018, T019, T020, T021, T022, T023 can run in parallel (different test files/methods)
- T024, T025 can run in parallel (different command classes)

**Within User Story 2 (T032-T041)**:
- T032, T033, T034, T035 can run in parallel (different test files/methods)

**Within User Story 3 (T042-T053)**:
- T042, T043, T044, T045, T046, T047 can run in parallel (different test files/methods)

**Within User Story 4 (T054-T062)**:
- T054, T055, T056, T057 can run in parallel (different test files/methods)

**Within Polish Phase (T063-T075)**:
- T063, T064, T065, T066, T067, T068, T069, T070, T071, T074, T075 can run in parallel (different files)

**Across User Stories**: Once Foundational (Phase 2) is complete, ALL user stories (Phases 3-6) can be developed in parallel by different team members.

---

## Parallel Example: User Story 1

Launch all test tasks together:
```bash
Task: "Create acceptance test for US1-Scenario1 (add task with description) in tests/acceptance/test_scenarios.py"
Task: "Create acceptance test for US1-Scenario2 (view task list) in tests/acceptance/test_scenarios.py"
Task: "Create acceptance test for US1-Scenario3 (add task without description) in tests/acceptance/test_scenarios.py"
Task: "Create acceptance test for US1-Scenario4 (add task with empty title error) in tests/acceptance/test_scenarios.py"
Task: "Create unit tests for AddTaskCommand in tests/unit/test_commands.py"
Task: "Create unit tests for ViewTasksCommand in tests/unit/test_commands.py"
```

Launch all command implementation tasks together:
```bash
Task: "Create AddTaskCommand class in src/commands/add_task.py with execute(title, description) method"
Task: "Create ViewTasksCommand class in src/commands/view_tasks.py with execute() method"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

**Fastest path to working application:**

1. ✅ Complete Phase 1: Setup (T001-T005) → 5 tasks
2. ✅ Complete Phase 2: Foundational (T006-T017) → 12 tasks
3. ✅ Complete Phase 3: User Story 1 (T018-T031) → 14 tasks
4. ✅ Complete minimal Polish (T063-T067) → 5 tasks for entry point and help
5. **STOP and VALIDATE**: Test User Story 1 independently
6. **Total MVP tasks**: 36 tasks (Setup + Foundational + US1 + Basic Polish)

**MVP delivers**: Add tasks, view tasks, basic console interface, help command, error handling

### Incremental Delivery

**After MVP (User Story 1) is validated:**

1. Add User Story 2 (T032-T041) → 10 tasks → Deploy/Demo: Add + View + Toggle
2. Add User Story 3 (T042-T053) → 12 tasks → Deploy/Demo: Add + View + Toggle + Update
3. Add User Story 4 (T054-T062) → 9 tasks → Deploy/Demo: Full CRUD + Toggle
4. Complete remaining Polish (T068-T075) → 8 tasks → Final quality pass

**Each increment adds value without breaking previous stories.**

### Parallel Team Strategy

With multiple developers, once Foundational (Phase 2) is complete:

- **Developer A**: User Story 1 (T018-T031)
- **Developer B**: User Story 2 (T032-T041)
- **Developer C**: User Story 3 (T042-T053)
- **Developer D**: User Story 4 (T054-T062)

Stories complete independently and integrate naturally (all use same foundation: Task, TaskRepository, console UI).

---

## Task Summary

**Total Tasks**: 75

**Tasks by Phase**:
- Phase 1 (Setup): 5 tasks
- Phase 2 (Foundational): 12 tasks
- Phase 3 (User Story 1): 14 tasks
- Phase 4 (User Story 2): 10 tasks
- Phase 5 (User Story 3): 12 tasks
- Phase 6 (User Story 4): 9 tasks
- Phase 7 (Polish): 13 tasks

**Tasks by User Story**:
- User Story 1 (Add/View): 14 tasks (6 tests + 8 implementation)
- User Story 2 (Toggle): 10 tasks (4 tests + 6 implementation)
- User Story 3 (Update): 12 tasks (6 tests + 6 implementation)
- User Story 4 (Delete): 9 tasks (4 tests + 5 implementation)

**Parallel Opportunities**: 47 tasks marked [P] can run in parallel with other tasks in the same phase

**MVP Scope** (Recommended): 36 tasks (Phases 1, 2, 3, and T063-T067 from Phase 7)

**Independent Testing**: Each user story has clear acceptance criteria and independent test verification

---

## Notes

- **[P] tasks**: Different files, no dependencies, can run in parallel
- **[Story] labels**: Map tasks to specific user stories (US1, US2, US3, US4) for traceability
- **Test-first approach**: Write tests before implementation, verify they fail, then implement
- **Incremental validation**: Each user story checkpoint allows independent testing
- **Commit strategy**: Commit after completing each task or logical group (e.g., all tests for a story)
- **Flexibility**: Stop at any checkpoint to validate, demo, or pivot based on feedback

---

## Validation Checklist

Before marking tasks.md as complete, verify:

- [x] All tasks follow checklist format: `- [ ] [ID] [P?] [Story?] Description with file path`
- [x] All user stories from spec.md are represented (US1, US2, US3, US4)
- [x] Task IDs are sequential (T001-T075)
- [x] [P] markers only on truly parallelizable tasks
- [x] [Story] labels on all user story phase tasks (Phases 3-6)
- [x] File paths included in all implementation tasks
- [x] Clear phase separation (Setup → Foundational → User Stories → Polish)
- [x] Dependencies documented
- [x] MVP scope identified (User Story 1 + minimal polish)
- [x] Parallel opportunities highlighted
- [x] Independent test criteria for each user story
- [x] Test tasks included based on plan.md testing strategy
