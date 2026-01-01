# Tasks: Todo App Advanced - Intelligent Features

**Input**: Design documents from `/specs/003-todo-advanced/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/task-service-api.md, quickstart.md

**Tests**: NOT included per spec (TDD enforcement during implementation but test tasks not pre-generated)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow existing structure from 001-todo-basic and 002-todo-organization

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and recurrence infrastructure

- [X] T001 Create Recurrence enum in src/domain/recurrence.py with DAILY, WEEKLY, MONTHLY values
- [X] T002 [P] Add date validation helper validate_due_date() in src/ui/validators.py
- [X] T003 [P] Add recurrence validation helpers parse_recurrence() and validate_recurrence() in src/ui/validators.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core Task model extensions that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Extend Task model in src/domain/task.py to add due_date attribute (Optional[str], default None)
- [ ] T005 Extend Task model in src/domain/task.py to add recurrence attribute (Optional[Recurrence], default None)
- [ ] T006 Add is_overdue() method to Task model in src/domain/task.py with today parameter
- [ ] T007 Add calculate_next_due_date() method to Task model in src/domain/task.py for recurrence calculation
- [ ] T008 Add create_next_occurrence() method to Task model in src/domain/task.py with next_id parameter
- [ ] T009 Implement monthly recurrence edge case handling using calendar.monthrange() in src/domain/task.py
- [ ] T010 Extend TaskRepository.add() in src/storage/task_repository.py to accept due_date and recurrence parameters
- [ ] T011 Extend TaskRepository.update() in src/storage/task_repository.py to accept due_date and recurrence parameters
- [ ] T012 Update Task.__init__() validation in src/domain/task.py to call validate_due_date() if due_date provided
- [ ] T013 Add unit tests for Task.calculate_next_due_date() covering all 6 edge cases in tests/unit/test_task.py
- [ ] T014 Add unit tests for Task.is_overdue() in tests/unit/test_task.py
- [ ] T015 Add unit tests for Task.create_next_occurrence() in tests/unit/test_task.py
- [ ] T016 Verify backward compatibility: tasks without due_date/recurrence work unchanged

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Assign Due Dates to Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can set deadlines for tasks and see which ones are overdue

**Independent Test**: Create tasks with due dates, view them in the list with formatted dates, and verify that overdue tasks are visually highlighted when the due date has passed

### Implementation for User Story 1

- [ ] T017 [P] [US1] Extend parse_add_command() in src/ui/console.py to parse "due YYYY-MM-DD" keyword
- [ ] T018 [P] [US1] Extend parse_update_command() in src/ui/console.py to parse "due YYYY-MM-DD" keyword
- [ ] T019 [US1] Update AddTaskCommand in src/commands/add_task.py to pass due_date to repository
- [ ] T020 [US1] Update UpdateTaskCommand in src/commands/update_task.py to pass due_date to repository
- [ ] T021 [US1] Extend format_task_list_detailed() in src/ui/formatter.py to display "Due: YYYY-MM-DD" when due_date exists
- [ ] T022 [US1] Add overdue indicator "!OVERDUE!" prefix in format_task_list_detailed() in src/ui/formatter.py for tasks where is_overdue() returns True
- [ ] T023 [US1] Add acceptance test for US1 Scenario 1 (add task with due date) in tests/acceptance/test_scenarios.py
- [ ] T024 [US1] Add acceptance test for US1 Scenario 2 (overdue indicator) in tests/acceptance/test_scenarios.py
- [ ] T025 [US1] Add acceptance test for US1 Scenario 4 (invalid date format error) in tests/acceptance/test_scenarios.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Create Recurring Tasks (Priority: P2)

**Goal**: Users can automate repetitive tasks that occur at regular intervals (daily, weekly, monthly)

**Independent Test**: Create a task with recurrence "daily", mark it complete, and verify that a new instance is automatically created for the next occurrence with the correct next due date

### Implementation for User Story 2

- [ ] T026 [P] [US2] Extend parse_add_command() in src/ui/console.py to parse "recurrence daily/weekly/monthly" keyword
- [ ] T027 [P] [US2] Extend parse_update_command() in src/ui/console.py to parse "recurrence daily/weekly/monthly/none" keyword
- [ ] T028 [US2] Update AddTaskCommand in src/commands/add_task.py to pass recurrence to repository
- [ ] T029 [US2] Update UpdateTaskCommand in src/commands/update_task.py to pass recurrence to repository
- [ ] T030 [US2] Extend TaskRepository.toggle_complete() in src/storage/task_repository.py to check for recurrence
- [ ] T031 [US2] Implement auto-creation logic in TaskRepository.toggle_complete() in src/storage/task_repository.py: call task.create_next_occurrence() if recurrence is not None
- [ ] T032 [US2] Add recurrence to TaskRepository.toggle_complete() in src/storage/task_repository.py to store new instance with next ID
- [ ] T033 [US2] Extend format_task_list_detailed() in src/ui/formatter.py to display "↻ Daily/Weekly/Monthly" when recurrence exists
- [ ] T034 [US2] Add acceptance test for US2 Scenario 1 (create recurring task) in tests/acceptance/test_scenarios.py
- [ ] T035 [US2] Add acceptance test for US2 Scenario 2 (weekly recurrence auto-creation) in tests/acceptance/test_scenarios.py
- [ ] T036 [US2] Add acceptance test for US2 Scenario 3 (monthly recurrence edge case) in tests/acceptance/test_scenarios.py
- [ ] T037 [US2] Add acceptance test for US2 Scenario 4 (invalid recurrence error) in tests/acceptance/test_scenarios.py
- [ ] T038 [US2] Verify recurring task without due_date uses completion date for next occurrence calculation

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Deadline Reminders at Startup (Priority: P3)

**Goal**: Users are notified about upcoming and overdue deadlines when they start the application

**Independent Test**: Create tasks with various due dates (overdue, due today, due soon), start the application, and verify that a summary of reminders is displayed before the main menu

### Implementation for User Story 3

- [ ] T039 [P] [US3] Add get_overdue() method to TaskRepository in src/storage/task_repository.py with today parameter (returns tasks where is_overdue() is True)
- [ ] T040 [P] [US3] Add get_due_today() method to TaskRepository in src/storage/task_repository.py with today parameter (returns incomplete tasks where due_date equals today)
- [ ] T041 [P] [US3] Add get_due_soon() method to TaskRepository in src/storage/task_repository.py with days=3 and today parameters (returns incomplete tasks where today < due_date <= today + days)
- [ ] T042 [US3] Implement format_reminder_summary() in src/ui/formatter.py accepting overdue_tasks, due_today_tasks, due_soon_tasks lists
- [ ] T043 [US3] Add reminder count display logic to format_reminder_summary() in src/ui/formatter.py (show "⚠ REMINDERS: X overdue tasks, Y due today, Z due within 3 days")
- [ ] T044 [US3] Add overdue detail logic to format_reminder_summary() in src/ui/formatter.py (show titles + dates if overdue count <= 5)
- [ ] T045 [US3] Add reminder display call in main.py startup sequence before main menu using repository.get_overdue(), get_due_today(), get_due_soon()
- [ ] T046 [US3] Implement "no reminders" skip logic in main.py (if all reminder lists empty, skip display per FR-026)
- [ ] T047 [US3] Add acceptance test for US3 Scenario 1 (reminders with overdue and due today) in tests/acceptance/test_scenarios.py
- [ ] T048 [US3] Add acceptance test for US3 Scenario 3 (no reminders skip display) in tests/acceptance/test_scenarios.py
- [ ] T049 [US3] Verify reminder performance: <2 seconds for 100 tasks (SC-004)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T050 [P] Add integration test for complete workflow (add due date task, create recurring, view reminders, toggle recurring) in tests/integration/test_workflows.py
- [ ] T051 [P] Verify all error messages match spec requirements (FR-003, FR-012) in tests/acceptance/test_scenarios.py
- [ ] T052 Verify backward compatibility: existing 001-todo-basic and 002-todo-organization tests still pass
- [ ] T053 [P] Add edge case test for due date in past (becomes immediately overdue) in tests/unit/test_task.py
- [ ] T054 [P] Add edge case test for recurring task rapid completion (multiple future instances) in tests/integration/test_workflows.py
- [ ] T055 [P] Add edge case test for many overdue tasks (>10) reminder display in tests/acceptance/test_scenarios.py
- [ ] T056 Verify performance: all operations <100ms per SC-001, SC-002, SC-003 requirements
- [ ] T057 Run quickstart.md validation (manually test all examples from quickstart guide)
- [ ] T058 [P] Update project README with advanced features documentation
- [ ] T059 Code cleanup and refactoring (remove any debug code, ensure consistent style)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 formatters but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses due_date from US1 but independently testable

### Within Each User Story

- Console parsing before commands
- Commands before formatters
- Core implementation before acceptance tests
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T002, T003)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Within US1: T017, T018 can run in parallel
- Within US2: T026, T027 can run in parallel
- Within US3: T039, T040, T041 can run in parallel
- Polish tasks marked [P] can run in parallel (T050-T055, T058)

---

## Parallel Example: User Story 1

```bash
# Launch all console parsing for User Story 1 together:
Task: "Extend parse_add_command() in src/ui/console.py to parse 'due YYYY-MM-DD' keyword"
Task: "Extend parse_update_command() in src/ui/console.py to parse 'due YYYY-MM-DD' keyword"
```

## Parallel Example: User Story 3

```bash
# Launch all repository query methods for User Story 3 together:
Task: "Add get_overdue() method to TaskRepository in src/storage/task_repository.py"
Task: "Add get_due_today() method to TaskRepository in src/storage/task_repository.py"
Task: "Add get_due_soon() method to TaskRepository in src/storage/task_repository.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Polish → Final validation
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Due Dates)
   - Developer B: User Story 2 (Recurring Tasks)
   - Developer C: User Story 3 (Reminders)
3. Stories complete and integrate independently

---

## Success Criteria Mapping

**SC-001**: Users can set due date in <10 seconds → T017-T020 (console parsing + commands)
**SC-002**: Overdue tasks immediately visible → T022 (overdue indicator)
**SC-003**: 100% recurring completions auto-generate next → T031-T032 (toggle logic)
**SC-004**: Reminder display <2 seconds for 100 tasks → T049 (performance test)
**SC-006**: Zero data loss on upgrade → T016, T052 (backward compatibility)
**SC-007**: Clear date validation errors → T002 (validate_due_date with error message)
**SC-008**: 100% recurrence edge case accuracy → T009, T013 (month-end clamping + tests)
**SC-009**: 100% reminder count accuracy → T039-T041 (repository query methods)
**SC-010**: All feature combinations work → T050 (integration test)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- TDD enforced: write tests first (RED), implement (GREEN), refactor
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Total tasks: 59 (Setup: 3, Foundational: 13, US1: 9, US2: 13, US3: 11, Polish: 10)
