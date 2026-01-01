# Tasks: Todo App Organization & Usability Enhancements

**Input**: Design documents from `/specs/002-todo-organization/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/task-service-api.md
**Branch**: `002-todo-organization`
**Date**: 2025-12-30

**Tests**: Tests are OPTIONAL for this feature. Since the spec doesn't explicitly request TDD and this is a learning project, test tasks are NOT included. Users can add tests manually if desired following the existing test structure in tests/.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story. Each story phase can be implemented, tested, and deployed independently.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **Checkbox**: Every task starts with `- [ ]`
- **[ID]**: Sequential task number (T001, T002, etc.)
- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: User story label (US1-US9) for story-phase tasks only
- **File path**: Exact file location included in description

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization - verify existing structure from 001-todo-basic is ready

- [x] T001 Verify existing project structure matches plan.md (src/domain/, src/storage/, src/commands/, src/ui/)
- [x] T002 Verify Python 3.11+ and pytest are available in environment
- [x] T003 Run existing 001-todo-basic tests to establish baseline (all should pass)

**Checkpoint**: ✅ Existing infrastructure verified - ready for feature work

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core domain model extensions that multiple user stories depend on

**⚠️ CRITICAL**: These tasks MUST be complete before ANY user story implementation

- [ ] T004 [P] Create Priority enum in src/domain/priority.py with HIGH, MEDIUM, LOW values
- [ ] T005 [P] Extend Task entity in src/domain/task.py to add priority attribute (default: Priority.MEDIUM)
- [ ] T006 [P] Extend Task entity in src/domain/task.py to add tags attribute (Set[str], default: empty set)
- [ ] T007 [P] Extend Task entity in src/domain/task.py to add created_at attribute (datetime, default: datetime.now())
- [ ] T008 Update Task.__init__() in src/domain/task.py to accept new optional parameters (priority, tags, created_at)
- [ ] T009 [P] Add add_tag(tag: str) method to Task in src/domain/task.py with validation
- [ ] T010 [P] Add remove_tag(tag: str) method to Task in src/domain/task.py (idempotent)
- [ ] T011 [P] Add has_tag(tag: str) method to Task in src/domain/task.py (case-insensitive check)
- [ ] T012 Update Task.__str__() in src/domain/task.py to display priority and tags with format: `[ID] [STATUS] [PRIORITY] Title #tags - Description`
- [ ] T013 [P] Create tag validation module in src/ui/validators.py with is_valid_tag(tag: str) function (alphanumeric + hyphen, 1-50 chars)
- [ ] T014 [P] Create priority validation function in src/ui/validators.py: parse_priority(input: str) → Priority (case-insensitive)
- [ ] T015 Update TaskRepository in src/storage/task_repository.py to handle new Task attributes (verify add/update/get methods work)
- [ ] T016 Run all existing 001-todo-basic tests again to verify backward compatibility (all must still pass)

**Checkpoint**: ✅ Foundation complete - user stories can now be implemented independently

---

## Phase 3: User Story 1 - Prioritize Tasks for Focus (Priority: P1) 🎯 MVP

**Goal**: Enable users to assign and update priority levels (High/Medium/Low) on tasks

**Independent Test**: Create task with priority, create task without priority (defaults to Medium), update task priority, list tasks and verify priorities display correctly, attempt invalid priority and see error message

**Why this is MVP**: Priority assignment is the foundation of organization - delivers immediate value for task management

### Implementation Tasks

- [ ] T017 [US1] Extend AddTaskCommand in src/commands/add_task.py to accept priority parameter (str, default="medium")
- [ ] T018 [US1] In AddTaskCommand.execute(), validate and convert priority string to Priority enum using validators.parse_priority()
- [ ] T019 [US1] Update AddTaskCommand to create Task with priority attribute
- [ ] T020 [US1] Extend UpdateTaskCommand in src/commands/update_task.py to accept optional priority parameter
- [ ] T021 [US1] In UpdateTaskCommand.execute(), validate priority if provided and update task.priority
- [ ] T022 [US1] Update console menu in src/ui/console.py to prompt for priority when adding task (show options: high/medium/low, default: medium)
- [ ] T023 [US1] Update console menu in src/ui/console.py to allow priority updates (option to update priority on existing task)
- [ ] T024 [US1] Enhance task formatter in src/ui/formatter.py to format priority display as [HIG], [MED], [LOW]
- [ ] T025 [US1] Add error handling in src/ui/console.py for invalid priority input with helpful message listing valid options

**Story Validation**:
- Create task: "Test HIGH priority" with priority=high → displays `[HIG]`
- Create task: "Test default" without priority → displays `[MED]`
- Update task priority from Medium to Low → displays `[LOW]`
- Enter invalid priority "urgent" → see error: "Invalid priority. Choose from: High, Medium, Low"
- Mark task complete → priority preserved

**US1 Dependencies**: None (can start immediately after Phase 2)

---

## Phase 4: User Story 2 - Organize Tasks with Tags (Priority: P1)

**Goal**: Enable users to add, remove, and view tags on tasks for flexible categorization

**Independent Test**: Create task with tags, create task without tags, add tags to existing task, remove tags from task, list tasks and verify tags display, verify case-insensitive matching and duplicate prevention

**Why P1**: Tags are equally critical to priorities for organization - addresses "what category" while priorities address "what urgency"

### Implementation Tasks

- [ ] T026 [US2] Extend AddTaskCommand in src/commands/add_task.py to accept tags parameter (List[str], default=empty list)
- [ ] T027 [US2] In AddTaskCommand.execute(), validate each tag using validators.is_valid_tag() and normalize to lowercase
- [ ] T028 [US2] Update AddTaskCommand to create Task with validated tags (converted to Set)
- [ ] T029 [US2] Extend UpdateTaskCommand in src/commands/update_task.py to accept add_tags and remove_tags parameters
- [ ] T030 [US2] In UpdateTaskCommand.execute(), validate and add tags using task.add_tag() method
- [ ] T031 [US2] In UpdateTaskCommand.execute(), remove tags using task.remove_tag() method
- [ ] T032 [US2] Update console menu in src/ui/console.py to prompt for tags when adding task (comma-separated input)
- [ ] T033 [US2] Update console menu in src/ui/console.py to allow tag management (add tags, remove tags options)
- [ ] T034 [US2] Enhance task formatter in src/ui/formatter.py to format tags as #tag1 #tag2 (sorted, lowercase)
- [ ] T035 [US2] Add error handling in src/ui/console.py for invalid tag format with message explaining allowed characters

**Story Validation**:
- Create task with tags: "work, urgent" → displays `#urgent #work` (sorted)
- Create task without tags → no # symbols shown
- Add tag "home" to existing task → tag appears
- Remove tag "urgent" → tag disappears
- Add duplicate tag "work" when already exists → silently deduplicated (Set behavior)
- Add tag with space "my tag" → error: "Tag must contain only letters, numbers, and hyphens"
- Verify "Work" and "work" treated as same tag (lowercase)

**US2 Dependencies**: None (can run in parallel with US1 after Phase 2)

---

## Phase 5: User Story 3 - Search Tasks by Title (Priority: P2)

**Goal**: Enable users to search for tasks by title keywords (case-insensitive substring matching)

**Independent Test**: Create multiple tasks with different titles, search with keyword that matches one task, search with keyword matching multiple tasks, search with no matches, verify case-insensitive and substring matching work

**Why P2**: Search improves usability but isn't essential for MVP - filtering provides more comprehensive discovery

### Implementation Tasks

- [ ] T036 [US3] Add search(keyword: str) method to TaskRepository in src/storage/task_repository.py (case-insensitive substring match on title)
- [ ] T037 [US3] Create SearchTasksCommand in src/commands/search_tasks.py with execute(keyword: str) method
- [ ] T038 [US3] In SearchTasksCommand.execute(), call repository.search() and return matching tasks
- [ ] T039 [US3] Add search menu option in src/ui/console.py prompting for keyword
- [ ] T040 [US3] Display search results in src/ui/console.py with header showing keyword searched
- [ ] T041 [US3] Handle empty results in src/ui/console.py with message "No tasks found matching '{keyword}'"
- [ ] T042 [US3] Handle empty keyword input in src/ui/console.py (return all tasks or show prompt)

**Story Validation**:
- Create tasks: "Buy groceries", "Buy concert tickets", "Read documentation"
- Search "buy" → returns 2 tasks (groceries, tickets)
- Search "GROCERIES" (uppercase) → returns 1 task (case-insensitive)
- Search "groc" (partial) → returns 1 task (substring match)
- Search "xyz" → message "No tasks found matching 'xyz'"
- Search with empty keyword → prompt for valid input

**US3 Dependencies**: Requires US1 and US2 complete (to display priority/tags in results)

---

## Phase 6: User Story 4 - Filter Tasks by Priority (Priority: P2)

**Goal**: Enable users to show only tasks with specific priority level

**Independent Test**: Create tasks with different priorities, filter for High priority (only HIGH shown), filter for Low priority with no matches (message shown), clear filter (all tasks shown again)

**Why P2**: Filtering by priority makes the priority system useful - depends on US1 being complete

### Implementation Tasks

- [ ] T043 [US4] Add filter_by_priority(priority: Priority) method to TaskRepository in src/storage/task_repository.py
- [ ] T044 [US4] Add filter_tasks(priority=None, tag=None, is_complete=None) combined method to TaskRepository in src/storage/task_repository.py (AND logic)
- [ ] T045 [US4] Create FilterTasksCommand in src/commands/filter_tasks.py with execute method accepting priority, tag, is_complete parameters
- [ ] T046 [US4] In FilterTasksCommand.execute(), validate priority string and convert to Priority enum
- [ ] T047 [US4] In FilterTasksCommand.execute(), call repository.filter_tasks() with specified criteria
- [ ] T048 [US4] Add filter menu in src/ui/console.py with options: By Priority, By Tag, By Status, Combined Filters, Clear Filters
- [ ] T049 [US4] Implement "Filter by Priority" option in src/ui/console.py prompting for high/medium/low
- [ ] T050 [US4] Display filtered results in src/ui/console.py with header showing active filter "Filtered: priority=HIGH"
- [ ] T051 [US4] Handle empty results with message "No tasks match filter: priority={value}"
- [ ] T052 [US4] Implement "Clear Filters" option in src/ui/console.py returning to full task list

**Story Validation**:
- Create tasks with different priorities (2 HIGH, 1 MEDIUM, 1 LOW)
- Filter for HIGH → shows 2 tasks
- Filter for LOW → shows 1 task
- Filter for MEDIUM with no matches → "No tasks match filter: priority=MEDIUM"
- Filter header visible: "Filtered: priority=HIGH"
- Clear filter → all 4 tasks shown again

**US4 Dependencies**: Requires US1 complete (priority attribute must exist)

---

## Phase 7: User Story 5 - Filter Tasks by Tags (Priority: P2)

**Goal**: Enable users to show only tasks containing a specific tag

**Independent Test**: Create tasks with different tags, filter for "work" tag (only work tasks shown), filter for non-existent tag (message shown), verify case-insensitive matching

**Why P2**: Tag filtering leverages the tagging system - depends on US2 being complete

### Implementation Tasks

- [ ] T053 [US5] Add filter_by_tag(tag: str) method to TaskRepository in src/storage/task_repository.py (case-insensitive, matches if tag in task.tags)
- [ ] T054 [US5] Implement "Filter by Tag" option in src/ui/console.py prompting for tag name
- [ ] T055 [US5] In filter UI, normalize tag to lowercase before filtering
- [ ] T056 [US5] Display filtered results with header "Filtered: tag={tagname}"
- [ ] T057 [US5] Handle empty results with message "No tasks match filter: tag={tagname}"
- [ ] T058 [US5] Support case-insensitive tag filtering ("Work" and "work" return same results)

**Story Validation**:
- Create tasks with tags: Task1 #work #urgent, Task2 #work, Task3 #home
- Filter for "work" → shows Task1 and Task2
- Filter for "WORK" (uppercase) → shows Task1 and Task2 (case-insensitive)
- Filter for "xyz" → "No tasks match filter: tag=xyz"
- Task with multiple tags: filtering for "urgent" includes Task1

**US5 Dependencies**: Requires US2 complete (tags attribute must exist)

---

## Phase 8: User Story 6 - Filter Tasks by Completion Status (Priority: P2)

**Goal**: Enable users to show only complete or incomplete tasks

**Independent Test**: Create mix of complete/incomplete tasks, filter for incomplete (only [ ] shown), filter for complete (only [✔] shown), clear filter (all shown)

**Why P2**: Status filtering helps focus on actionable items - leverages existing completion tracking

### Implementation Tasks

- [ ] T059 [US6] Add filter_by_status(is_complete: bool) method to TaskRepository in src/storage/task_repository.py
- [ ] T060 [US6] Implement "Filter by Status" option in src/ui/console.py with choices: Incomplete, Complete
- [ ] T061 [US6] Display filtered results with header "Filtered: status=incomplete" or "status=complete"
- [ ] T062 [US6] Handle empty results with message "No tasks match filter: status={value}"

**Story Validation**:
- Create 3 incomplete tasks, 2 complete tasks
- Filter for incomplete → shows 3 tasks with [ ]
- Filter for complete → shows 2 tasks with [✔]
- Filter header shows "Filtered: status=incomplete"
- Clear filter → all 5 tasks shown

**US6 Dependencies**: None beyond Phase 2 (uses existing is_complete attribute)

---

## Phase 9: User Story 7 - Sort Tasks by Priority (Priority: P3)

**Goal**: Enable users to order tasks by priority (High → Medium → Low or reverse)

**Independent Test**: Create tasks with mixed priorities, sort descending (HIGH first), sort ascending (LOW first), verify stable sort (same priority maintains creation order)

**Why P3**: Sorting enhances display but not essential - filtering is more valuable

### Implementation Tasks

- [ ] T063 [US7] Add PRIORITY_ORDER dict in src/domain/priority.py mapping Priority enum to int (HIGH=3, MEDIUM=2, LOW=1)
- [ ] T064 [US7] Add sort_tasks(tasks: List[Task], by: str, descending: bool) method to TaskRepository in src/storage/task_repository.py
- [ ] T065 [US7] Implement priority sorting in sort_tasks() using PRIORITY_ORDER with stable sort
- [ ] T066 [US7] Create SortTasksCommand in src/commands/sort_tasks.py with execute(by, descending) method
- [ ] T067 [US7] Add sort menu in src/ui/console.py with options: By Priority (High to Low), By Priority (Low to High), By Date (Newest First), By Date (Oldest First)
- [ ] T068 [US7] Implement "Sort by Priority" options calling SortTasksCommand
- [ ] T069 [US7] Display sorted results with header "Sorted: priority (descending)" or "(ascending)"
- [ ] T070 [US7] Verify stable sort: tasks with same priority maintain original order

**Story Validation**:
- Create: Task1 (HIGH), Task2 (LOW), Task3 (HIGH), Task4 (MEDIUM)
- Sort descending → order: Task1, Task3, Task4, Task2
- Sort ascending → order: Task2, Task4, Task1, Task3
- Two HIGH tasks maintain creation order (Task1 before Task3)
- Header shows "Sorted: priority (descending)"

**US7 Dependencies**: Requires US1 complete (priority attribute)

---

## Phase 10: User Story 8 - Sort Tasks by Creation Date (Priority: P3)

**Goal**: Enable users to order tasks by creation date (newest/oldest first)

**Independent Test**: Create tasks at different times, sort newest first, sort oldest first, verify chronological order

**Why P3**: Date sorting is nice-to-have for browsing - less critical than priority sort

### Implementation Tasks

- [ ] T071 [US8] Implement date sorting in sort_tasks() method in src/storage/task_repository.py using task.created_at
- [ ] T072 [US8] Add "Sort by Date (Newest First)" option in src/ui/console.py calling sort with descending=True
- [ ] T073 [US8] Add "Sort by Date (Oldest First)" option in src/ui/console.py calling sort with descending=False
- [ ] T074 [US8] Display sorted results with header "Sorted: date (newest first)" or "(oldest first)"

**Story Validation**:
- Create Task1 (now), wait, Task2 (now+1s), wait, Task3 (now+2s)
- Sort newest first → order: Task3, Task2, Task1
- Sort oldest first → order: Task1, Task2, Task3
- Header shows "Sorted: date (newest first)"

**US8 Dependencies**: Requires Phase 2 complete (created_at attribute)

---

## Phase 11: User Story 9 - Clear Visual Task Display (Priority: P3)

**Goal**: Ensure task display is readable, structured, and consistent across all views

**Independent Test**: Create tasks with all attributes, list/filter/search/sort and verify display format consistent, test long titles/tags, verify error messages are helpful

**Why P3**: Display polish is important but core functionality more critical - can iterate

### Implementation Tasks

- [ ] T075 [US9] Review and refine task formatter in src/ui/formatter.py for consistent format across all views
- [ ] T076 [US9] Ensure completion status displays correctly: [ ] for incomplete, [✔] for complete
- [ ] T077 [US9] Ensure priority displays as [HIG], [MED], [LOW] in all contexts
- [ ] T078 [US9] Ensure tags display as #tag1 #tag2 (sorted, lowercase) in all contexts
- [ ] T079 [US9] Test and handle long titles (truncate or wrap gracefully on 80-column terminal)
- [ ] T080 [US9] Test and handle many tags (ensure readable display)
- [ ] T081 [US9] Review all error messages in src/ui/console.py for clarity and helpfulness
- [ ] T082 [US9] Ensure all error messages explain what went wrong AND how to fix it
- [ ] T083 [US9] Add consistent formatting for filter/sort status headers in src/ui/console.py

**Story Validation**:
- Create task with all attributes: priority, multiple tags, description
- List tasks → format: `[ID] [STATUS] [PRIORITY] Title #tags - Description`
- Filter tasks → same format maintained
- Search tasks → same format maintained
- Sort tasks → same format maintained
- Long title (100 chars) → displays gracefully (wrap or truncate with ...)
- Many tags (10+) → displays readably
- Invalid priority input → error: "Invalid priority. Choose from: High, Medium, Low"
- Invalid tag input → error: "Tag must contain only letters, numbers, and hyphens (e.g., work, team-meeting)"

**US9 Dependencies**: Requires all previous stories (tests display of all features)

---

## Phase 12: Polish & Cross-Cutting Concerns

**Purpose**: Final integration, edge case handling, and user experience refinement

- [ ] T084 Handle empty task list gracefully in all views (list, filter, search, sort) with message "No tasks. Add a task to get started!"
- [ ] T085 Handle edge case: filter with no matches shows helpful message with suggestion to adjust filter
- [ ] T086 Handle edge case: search with empty string prompts for keyword or returns all tasks
- [ ] T087 Add input validation for combining multiple filters (priority + tag + status AND logic)
- [ ] T088 Test backward compatibility: run all 001-todo-basic tests to ensure no regression
- [ ] T089 Test edge case: very long tag name (50+ chars) is truncated or rejected with clear error
- [ ] T090 Test edge case: special characters in tag input (spaces, symbols) rejected with helpful error
- [ ] T091 Manual console testing: test all menu flows end-to-end
- [ ] T092 Manual testing: create, update, search, filter, sort workflow with 20+ tasks
- [ ] T093 Performance validation: test all operations with 100 tasks (should be <100ms)
- [ ] T094 Update main menu in src/main.py to include all new menu options (Search, Filter, Sort)
- [ ] T095 Review and update __init__.py files to export new classes (Priority, validators, new commands)
- [ ] T096 Final code review: verify all files follow existing code style and patterns from 001-todo-basic

**Checkpoint**: ✅ All user stories complete, polished, and tested

---

## Implementation Strategy

### MVP Definition (Minimum Viable Product)

**MVP = Phase 1 + Phase 2 + Phase 3 (User Story 1 only)**

This delivers immediate value:
- Users can assign priorities to tasks
- Tasks display with priority indicators
- Backward compatible with basic app

**MVP Test**:
1. Create task with HIGH priority
2. Create task with default (MEDIUM) priority
3. Update priority on existing task
4. List tasks and see priorities displayed

### Incremental Delivery Plan

**Iteration 1**: MVP (US1 - Priority Management)
- Delivers: Priority assignment and display
- Time: ~10-15 tasks
- Value: Foundation for organization

**Iteration 2**: Add US2 (Tag Management)
- Delivers: Flexible categorization
- Builds on: US1 (both P1 features complete)
- Time: ~10 tasks
- Value: Complete basic organization toolkit

**Iteration 3**: Add US3-US6 (Search & Filter - P2 features)
- Delivers: Discovery and focus tools
- Builds on: US1+US2 (requires priority/tags to exist)
- Time: ~27 tasks
- Value: Power user features for large task lists

**Iteration 4**: Add US7-US9 (Sort & Display - P3 features)
- Delivers: Polish and UX refinement
- Builds on: All P1+P2 features
- Time: ~22 tasks
- Value: Complete feature set

**Iteration 5**: Polish (Phase 12)
- Delivers: Edge case handling, performance, final integration
- Time: ~13 tasks
- Value: Production-ready quality

### Parallel Execution Opportunities

**Phase 2 (Foundation)**: Tasks T004-T014 can all run in parallel (marked with [P]) - different files, no dependencies

**Between User Stories**:
- US1 and US2 are INDEPENDENT (can implement in parallel after Phase 2)
- US3 should wait for US1+US2 (to display results with priority/tags)
- US4 can start as soon as US1 complete
- US5 can start as soon as US2 complete
- US6 is independent (can run parallel to US4/US5)
- US7 requires US1 complete
- US8 is independent after Phase 2
- US9 requires all previous stories (tests display of everything)

**Optimal Parallel Schedule**:
1. Phase 1-2: Sequential (foundation)
2. US1 + US2: Parallel (both P1, independent)
3. US4 (after US1) + US5 (after US2) + US6: Parallel
4. US3 (after US1+US2) + US7 (after US1) + US8: Parallel
5. US9: Sequential (after all)
6. Phase 12: Sequential (polish)

### Dependencies Visualization

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundation)
    ↓
    ├─→ US1 (Priority) ────→ US4 (Filter by Priority) ──→ US7 (Sort by Priority)
    │                                 ↓
    └─→ US2 (Tags) ────────→ US5 (Filter by Tags) ───────┘
                                     ↓                      ↓
    US1 + US2 ─────→ US3 (Search) ──┴──→ US6 (Filter Status) ──→ US9 (Display)
                                                                    ↓
    Phase 2 ─────→ US8 (Sort by Date) ──────────────────────────→ US9
                                                                    ↓
                                                            Phase 12 (Polish)
```

### Task Statistics

- **Total Tasks**: 96 tasks
- **Phase 1 (Setup)**: 3 tasks
- **Phase 2 (Foundation)**: 13 tasks (10 parallelizable)
- **US1 (P1 - Priority)**: 9 tasks
- **US2 (P1 - Tags)**: 10 tasks
- **US3 (P2 - Search)**: 7 tasks
- **US4 (P2 - Filter Priority)**: 10 tasks
- **US5 (P2 - Filter Tags)**: 6 tasks
- **US6 (P2 - Filter Status)**: 4 tasks
- **US7 (P3 - Sort Priority)**: 8 tasks
- **US8 (P3 - Sort Date)**: 4 tasks
- **US9 (P3 - Display)**: 9 tasks
- **Phase 12 (Polish)**: 13 tasks

**Parallelizable Tasks**: 10 tasks marked with [P] in Phase 2

**MVP Scope**: 25 tasks (Phase 1 + Phase 2 + US1)

---

## Validation Checklist

Before marking feature complete, verify:

- [ ] All 96 tasks completed
- [ ] All 9 user stories independently testable
- [ ] All 001-todo-basic tests still pass (backward compatibility)
- [ ] All FR-001 through FR-036 functional requirements validated
- [ ] All 14 success criteria (SC-001 through SC-014) met
- [ ] All 10 edge cases handled correctly
- [ ] Performance targets met (<100ms for 100 tasks)
- [ ] Console display consistent across all views
- [ ] Error messages helpful and actionable
- [ ] Code follows existing patterns from 001-todo-basic

---

**Task Generation Complete**: 96 tasks across 12 phases, organized by 9 user stories
**Format Validated**: All tasks follow `- [ ] [ID] [P?] [Story?] Description with file path`
**Ready for**: Sequential or parallel implementation as per dependency graph
