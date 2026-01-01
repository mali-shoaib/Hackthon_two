---
id: 003
title: Generate Implementation Tasks
stage: tasks
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-todo-advanced
branch: 003-todo-advanced
user: mali-shoaib
command: /sp.tasks
labels: ["tasks", "implementation", "user-stories", "due-dates", "recurring-tasks", "reminders"]
links:
  spec: specs/003-todo-advanced/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/003-todo-advanced/tasks.md
tests:
 - N/A (task planning phase - tests defined in tasks.md)
---

## Prompt

User requested task generation via `/sp.tasks` command (auto-invoked as continuation of /sp.plan workflow).

Context: Feature 003-todo-advanced (intelligent features phase) with complete design artifacts:
- spec.md: 3 user stories (P1: Due Dates MVP, P2: Recurring Tasks, P3: Reminders)
- plan.md: 7 key design decisions, technical context, project structure
- research.md: Phase 0 resolving 4 unknowns (date validation, recurrence edge cases, overdue display, reminder format)
- data-model.md: Extended Task entity, Recurrence enum, 7 validation rules
- contracts/task-service-api.md: Repository methods, validators, formatters with performance contracts
- quickstart.md: User guide with examples and troubleshooting

## Response snapshot

Generated comprehensive tasks.md with **59 tasks** organized into **6 phases**:

**Phase Structure**:

1. **Phase 1: Setup** (3 tasks)
   - T001: Create Recurrence enum
   - T002-T003: Add validators (due date, recurrence)

2. **Phase 2: Foundational** (13 tasks - CRITICAL BLOCKING)
   - T004-T005: Extend Task model (due_date, recurrence attributes)
   - T006-T008: Add Task methods (is_overdue, calculate_next_due_date, create_next_occurrence)
   - T009: Month-end edge case handling (calendar.monthrange)
   - T010-T011: Extend repository (add/update with new params)
   - T012: Validation integration
   - T013-T015: Unit tests (recurrence calculation, overdue, next occurrence)
   - T016: Backward compatibility validation

3. **Phase 3: User Story 1 - Due Dates (P1 MVP)** (9 tasks)
   - T017-T018 [P]: Console parsing (add/update commands for due date)
   - T019-T020: Command updates (pass due_date to repository)
   - T021: Format display ("Due: YYYY-MM-DD")
   - T022: Overdue indicator ("!OVERDUE!" prefix)
   - T023-T025: Acceptance tests (3 scenarios)
   - **Independent Test**: Create tasks with due dates, verify formatting and overdue highlighting

4. **Phase 4: User Story 2 - Recurring Tasks (P2)** (13 tasks)
   - T026-T027 [P]: Console parsing (recurrence keywords)
   - T028-T029: Command updates (pass recurrence)
   - T030-T032: Toggle complete auto-creation logic (check recurrence, call create_next_occurrence, store new instance)
   - T033: Format recurrence display ("↻ Daily/Weekly/Monthly")
   - T034-T037: Acceptance tests (4 scenarios including edge cases)
   - T038: Recurring without due_date validation
   - **Independent Test**: Create recurring task, mark complete, verify auto-creation with correct next due date

5. **Phase 5: User Story 3 - Reminders (P3)** (11 tasks)
   - T039-T041 [P]: Repository query methods (get_overdue, get_due_today, get_due_soon)
   - T042-T044: Format reminder summary (counts, overdue details if ≤5)
   - T045-T046: Main.py startup integration (display reminders, skip if none)
   - T047-T048: Acceptance tests (2 scenarios)
   - T049: Performance test (<2s for 100 tasks)
   - **Independent Test**: Create various due date tasks, verify startup reminder summary

6. **Phase 6: Polish** (10 tasks)
   - T050 [P]: Integration test (complete workflow)
   - T051 [P]: Error message validation
   - T052: Backward compatibility (existing tests pass)
   - T053-T055 [P]: Edge case tests (past dates, rapid completion, many overdue)
   - T056: Performance validation (<100ms operations)
   - T057: Quickstart guide validation
   - T058 [P]: README update
   - T059: Code cleanup

**Key Task Design Decisions**:

1. **Foundational Phase Blocking**: Tasks T004-T016 MUST complete before any user story work (Task model extensions required by all stories)

2. **User Story Independence**: Each user story (P1, P2, P3) can be implemented and tested independently after foundational phase
   - US1: Due dates standalone
   - US2: Recurring tasks (uses US1 formatters but independently testable)
   - US3: Reminders (uses due_date from US1 but independently testable)

3. **Parallel Opportunities Identified**:
   - Setup: T002-T003 can run in parallel
   - US1: T017-T018 (console parsing) can run in parallel
   - US2: T026-T027 (console parsing) can run in parallel
   - US3: T039-T041 (repository queries) can run in parallel
   - Polish: T050-T055, T058 can run in parallel

4. **MVP Strategy**: Phases 1 → 2 → 3 = minimal viable product (due dates only, 25 tasks)

5. **Success Criteria Mapping**: All 10 success criteria from spec.md mapped to specific tasks:
   - SC-001 (<10s due date set) → T017-T020
   - SC-002 (immediate overdue visible) → T022
   - SC-003 (100% auto-gen) → T031-T032
   - SC-004 (<2s reminders) → T049
   - SC-006 (zero data loss) → T016, T052
   - SC-007 (clear errors) → T002
   - SC-008 (100% edge cases) → T009, T013
   - SC-009 (100% reminder accuracy) → T039-T041
   - SC-010 (all combinations work) → T050

**Format Compliance**: All 59 tasks follow strict checklist format:
- ✅ Checkbox prefix `- [ ]`
- ✅ Sequential Task ID (T001-T059)
- ✅ [P] marker for 18 parallelizable tasks
- ✅ [US1/US2/US3] story labels for user story tasks (31 tasks)
- ✅ Clear descriptions with exact file paths
- ✅ No template placeholders remaining

## Outcome

- ✅ Impact: Complete implementation plan with 59 testable tasks organized by user story priority, enabling independent development and incremental delivery (MVP = 25 tasks, Full = 59 tasks)
- 🧪 Tests: Test tasks integrated throughout (T013-T015 foundational unit tests, T023-T025 US1 acceptance, T034-T037 US2 acceptance, T047-T049 US3 acceptance, T050-T056 integration/edge/performance)
- 📁 Files: 1 file created (tasks.md)
- 🔁 Next prompts: Ready for `/sp.implement` to execute tasks, or manual implementation following task order (Setup → Foundational → US1 → US2 → US3 → Polish)
- 🧠 Reflection: Task organization prioritizes foundational blocking work (Phase 2) before user story parallelization, with clear MVP path (Phases 1-3 = 25 tasks) and incremental value delivery per user story. Parallel opportunities maximize team efficiency (18 [P] tasks). All tasks include explicit file paths and acceptance criteria for LLM executability.

## Evaluation notes (flywheel)

- Failure modes observed: None - all tasks derived from design artifacts with clear dependencies and file paths
- Graders run and results (PASS/FAIL): Format validation - PASS (59/59 tasks follow checklist format), User story independence - PASS (each story testable independently), MVP viability - PASS (Phases 1-3 deliver working due dates feature)
- Prompt variant (if applicable): Standard /sp.tasks workflow with complete design artifacts from /sp.plan Phase 0 and Phase 1
- Next experiment (smallest change to try): Execute MVP path (Phases 1-3, 25 tasks) to validate foundational architecture before implementing P2/P3 features, confirm backward compatibility with 001-todo-basic and 002-todo-organization
