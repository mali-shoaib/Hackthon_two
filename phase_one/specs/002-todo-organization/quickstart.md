# Quickstart Guide: Todo App Organization Features

**Feature**: 002-todo-organization
**Date**: 2025-12-30
**For**: Developers and users learning the organizational features

## Overview

The Todo App Organization & Usability Enhancements add powerful organizational tools to the basic todo application:

- **Priorities**: Classify tasks as High, Medium, or Low priority
- **Tags**: Categorize tasks with flexible labels (work, home, urgent, etc.)
- **Search**: Find tasks by title keywords
- **Filter**: Show only tasks matching criteria (priority, tags, completion status)
- **Sort**: Order tasks by priority or creation date

All features maintain full backward compatibility with the basic todo app.

---

## Quick Start

### Installation

```bash
# Clone or navigate to project
cd todo_phase1_s

# Install dependencies (pytest for testing)
pip install -r requirements.txt

# Run the application
python run.py
```

### First Steps

1. **Add a task with priority and tags**:
   ```text
   Menu: Add Task
   Title: Finish project proposal
   Description: Complete by Friday
   Priority: high
   Tags: work, urgent
   ```

2. **List all tasks**:
   ```text
   Menu: List All Tasks
   Output:
   [1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday
   ```

3. **Filter by priority**:
   ```text
   Menu: Filter Tasks → By Priority → High
   Output: Shows only HIGH priority tasks
   ```

4. **Search for keywords**:
   ```text
   Menu: Search Tasks
   Keyword: project
   Output: All tasks with "project" in title
   ```

---

## Feature Walkthrough

### 1. Working with Priorities

**What are priorities?**
- Three levels: **High** (urgent), **Medium** (normal), **Low** (defer)
- Default: Medium (if not specified)
- Can be changed anytime

**How to use**:

**Set priority when creating**:
```text
Add Task:
  Title: Call client
  Priority: high → Task created with HIGH priority
```

**Update priority on existing task**:
```text
Update Task:
  Task ID: 1
  New Priority: low → Priority changed to LOW
```

**Display**:
- Tasks show priority: `[HIG]`, `[MED]`, `[LOW]`
- Example: `[1] [ ] [HIG] Call client`

---

### 2. Working with Tags

**What are tags?**
- Flexible labels to categorize tasks
- Examples: work, home, urgent, shopping, learning
- Multiple tags per task allowed
- Case-insensitive: "Work" and "work" are the same

**How to use**:

**Add tags when creating**:
```text
Add Task:
  Title: Buy groceries
  Tags: home, shopping → Task has both tags
```

**Add tags to existing task**:
```text
Update Task:
  Task ID: 2
  Add Tags: urgent → Tag added to existing tags
```

**Remove tags**:
```text
Update Task:
  Task ID: 2
  Remove Tags: shopping → Tag removed
```

**Display**:
- Tags shown with # prefix: `#work #urgent`
- Example: `[2] [ ] [MED] Buy groceries #home #shopping`

**Tag Rules**:
- Only letters, numbers, and hyphens allowed
- 1-50 characters
- No spaces (use hyphens: `team-meeting`)
- Displayed in lowercase

---

### 3. Searching Tasks

**What is search?**
- Find tasks by keywords in title
- Case-insensitive
- Partial matches work

**How to use**:

```text
Menu: Search Tasks
Keyword: meeting

Results:
[3] [ ] [HIG] Team meeting prep #work
[7] [ ] [MED] Schedule dentist meeting #personal
```

**Search Tips**:
- Partial words work: "groc" finds "groceries"
- Case doesn't matter: "MEETING" finds "meeting"
- Searches title only (not description)

---

### 4. Filtering Tasks

**What is filtering?**
- Show only tasks matching specific criteria
- Can combine multiple filters (AND logic)

**Filter Options**:
- **By Priority**: Show only High, Medium, or Low
- **By Tag**: Show only tasks with specific tag
- **By Status**: Show only complete or incomplete

**How to use**:

**Filter by priority**:
```text
Menu: Filter Tasks → By Priority → High
Result: Only HIGH priority tasks shown
```

**Filter by tag**:
```text
Menu: Filter Tasks → By Tag
Tag: work
Result: Only tasks with #work tag shown
```

**Filter by status**:
```text
Menu: Filter Tasks → By Status → Incomplete
Result: Only incomplete tasks shown
```

**Combine filters**:
```text
Filter: Priority=HIGH + Tag=work + Status=incomplete
Result: Incomplete HIGH priority work tasks
```

**Clear filters**:
```text
Menu: Clear Filters → Back to full task list
```

---

### 5. Sorting Tasks

**What is sorting?**
- Reorder tasks by priority or creation date
- Ascending or descending order

**Sort Options**:
- **By Priority**: High → Medium → Low (or reverse)
- **By Date**: Newest first or oldest first

**How to use**:

**Sort by priority (descending)**:
```text
Menu: Sort Tasks → By Priority → High to Low

Result:
[1] [ ] [HIG] Urgent task #work
[2] [ ] [HIG] Another urgent task #personal
[3] [ ] [MED] Normal task #home
[4] [ ] [LOW] Defer this #learning
```

**Sort by date (newest first)**:
```text
Menu: Sort Tasks → By Date → Newest First

Result:
[5] [ ] [MED] Task added today
[4] [ ] [LOW] Task added yesterday
[1] [ ] [HIG] Task added last week
```

---

## Common Workflows

### Workflow 1: Daily Planning

```text
1. Filter by status: Incomplete
2. Sort by priority: High to Low
3. Review top HIGH priority tasks
4. Work through list in order
```

**Result**: Focus on most important incomplete tasks

---

### Workflow 2: Context Switching

```text
1. Filter by tag: work → Focus on work tasks
2. Complete work tasks
3. Clear filter
4. Filter by tag: home → Switch to personal tasks
```

**Result**: Organize time by context

---

### Workflow 3: Finding Old Tasks

```text
1. Sort by date: Oldest First
2. Review old incomplete tasks
3. Either complete or delete
```

**Result**: Clean up stale tasks

---

### Workflow 4: Priority Triage

```text
1. List all tasks
2. Update priorities based on urgency
3. Sort by priority
4. Add "urgent" tag to time-sensitive HIGH tasks
5. Filter: Priority=HIGH + Tag=urgent
```

**Result**: Identify most critical tasks

---

## Complete Example Session

### Starting Fresh

```text
$ python run.py

=== Todo App ===
1. Add Task
2. List All Tasks
3. Search Tasks
4. Filter Tasks
5. Sort Tasks
6. Update Task
7. Delete Task
8. Mark Complete/Incomplete
9. Exit

Choice: 1

--- Add Task ---
Title: Finish project proposal
Description: Complete by Friday EOD
Priority (high/medium/low): high
Tags (comma-separated): work, urgent

✓ Task added: [1] [ ] [HIG] Finish project proposal #work #urgent
```

### Adding More Tasks

```text
Choice: 1

Title: Buy groceries
Description: Milk, eggs, bread
Priority: medium
Tags: home, shopping

✓ Task added: [2] [ ] [MED] Buy groceries #home #shopping

---

Title: Review code changes
Priority: high
Tags: work, code-review

✓ Task added: [3] [ ] [HIG] Review code changes #work #code-review

---

Title: Read documentation
Priority: low
Tags: learning

✓ Task added: [4] [ ] [LOW] Read documentation #learning
```

### Viewing All Tasks

```text
Choice: 2

--- All Tasks ---
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday EOD
[2] [ ] [MED] Buy groceries #home #shopping - Milk, eggs, bread
[3] [ ] [HIG] Review code changes #work #code-review
[4] [ ] [LOW] Read documentation #learning

Total: 4 tasks
```

### Filtering by Priority

```text
Choice: 4

--- Filter Tasks ---
1. By Priority
2. By Tag
3. By Status
4. Combine Filters
5. Clear Filters

Filter Choice: 1

Priority (high/medium/low): high

--- Filtered Tasks (Priority: HIGH) ---
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday EOD
[3] [ ] [HIG] Review code changes #work #code-review

Total: 2 tasks
```

### Filtering by Tag

```text
Choice: 4 → Filter Choice: 2

Tag: work

--- Filtered Tasks (Tag: work) ---
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday EOD
[3] [ ] [HIG] Review code changes #work #code-review

Total: 2 tasks
```

### Searching Tasks

```text
Choice: 3

--- Search Tasks ---
Keyword: project

--- Search Results: "project" ---
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday EOD

Total: 1 task
```

### Sorting Tasks

```text
Choice: 5

--- Sort Tasks ---
1. By Priority (High to Low)
2. By Priority (Low to High)
3. By Date (Newest First)
4. By Date (Oldest First)

Sort Choice: 1

--- Sorted Tasks (Priority: High → Low) ---
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday EOD
[3] [ ] [HIG] Review code changes #work #code-review
[2] [ ] [MED] Buy groceries #home #shopping - Milk, eggs, bread
[4] [ ] [LOW] Read documentation #learning

Total: 4 tasks
```

### Completing a Task

```text
Choice: 8

--- Mark Complete/Incomplete ---
Task ID: 3

✓ Task marked complete: [3] [✔] [HIG] Review code changes #work #code-review
```

### Viewing Updated List

```text
Choice: 2

--- All Tasks ---
[1] [ ] [HIG] Finish project proposal #work #urgent - Complete by Friday EOD
[2] [ ] [MED] Buy groceries #home #shopping - Milk, eggs, bread
[3] [✔] [HIG] Review code changes #work #code-review
[4] [ ] [LOW] Read documentation #learning

Total: 4 tasks (1 complete, 3 incomplete)
```

---

## Tips & Best Practices

### Priority Guidelines

- **High**: Must be done today, time-sensitive, blocking others
- **Medium**: Important but flexible timing, most regular tasks
- **Low**: Nice to have, can defer, low impact if delayed

### Tag Strategies

**By Context**:
- `#work`, `#home`, `#personal`, `#study`

**By Project**:
- `#project-alpha`, `#project-beta`

**By Action Type**:
- `#urgent`, `#waiting`, `#someday`, `#review`

**By Time**:
- `#today`, `#this-week`, `#next-week`

**Combine Tags**:
- Task can have multiple tags: `#work #urgent #project-alpha`

### Search Tips

- Use partial words for faster search: "proj" instead of "project"
- Search is fast - don't hesitate to try different keywords
- Search finds tasks you can then filter or sort

### Filter Tips

- Start with one filter, then add more if needed
- Clear filters when done to see full list
- Combine Priority + Tag filters for powerful context focus

### Sort Tips

- Sort by priority when planning your day
- Sort by date to find old/new tasks
- Sort applies to current view (filtered or all tasks)

---

## Error Messages

### Common Errors & Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| "Invalid priority. Choose from: High, Medium, Low" | Typo in priority | Use only: high, medium, or low (case-insensitive) |
| "Tag must contain only letters, numbers, and hyphens" | Special characters in tag | Remove spaces, use hyphens: `team-meeting` |
| "Tag must be between 1 and 50 characters" | Tag too long | Shorten tag name |
| "Task with ID X not found" | Invalid task ID | Check task list for correct ID |
| "Title cannot be empty" | No title provided | Enter a task title |

---

## Keyboard Shortcuts

*(If implemented in CLI)*

| Key | Action |
|-----|--------|
| `Ctrl+C` | Exit application |
| `Ctrl+L` | Clear screen |

---

## Next Steps

Once comfortable with organization features, explore:

1. **Develop a tagging system**: Create personal tag taxonomy
2. **Build daily routines**: Use filters to create focused views
3. **Experiment with priorities**: Find what works for your workflow
4. **Combine features**: Search → Filter → Sort for powerful task management

---

## Troubleshooting

**Q: Tags not showing up?**
A: Check that tags were added correctly (comma-separated, valid format)

**Q: Filter not working?**
A: Verify filter criteria match your tasks exactly (case-insensitive for tags)

**Q: Can't find a task?**
A: Try broader search terms or clear all filters first

**Q: Priority not changing?**
A: Ensure you're using valid priority values (high, medium, low)

**Q: Tasks in wrong order?**
A: Check active sort option - may need to re-sort or clear sort

---

## Reference

### Priority Values
- `high` or `HIGH` → [HIG]
- `medium` or `MEDIUM` → [MED]
- `low` or `LOW` → [LOW]

### Tag Format
- Valid: `work`, `home`, `team-meeting`, `project-123`
- Invalid: `my tag` (space), `work!` (special char)

### Status Indicators
- `[ ]` → Incomplete
- `[✔]` → Complete

---

**Quickstart Status**: ✅ Complete
**Ready for**: User testing and implementation

For detailed technical information, see:
- [spec.md](spec.md) - Full requirements
- [plan.md](plan.md) - Implementation plan
- [data-model.md](data-model.md) - Data structures
- [contracts/task-service-api.md](contracts/task-service-api.md) - API reference
