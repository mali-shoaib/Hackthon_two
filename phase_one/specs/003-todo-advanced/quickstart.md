# Quick Start Guide: Todo App Advanced Features

**Feature**: 003-todo-advanced
**Date**: 2025-12-31
**Audience**: End users learning due dates, recurring tasks, and reminders

## Overview

This guide shows you how to use the new advanced features in the Todo console application:
- **Due Dates**: Set deadlines and track overdue tasks
- **Recurring Tasks**: Automate repetitive tasks (daily, weekly, monthly)
- **Reminders**: See upcoming deadlines when you start the app

---

## Basic Usage

### Adding a Task with a Due Date

Set a deadline for your task using `due YYYY-MM-DD` format:

```
todo> add Submit_report description Q4_summary priority high due 2025-12-31
Task 1 added successfully.

todo> list
!OVERDUE! [1] [ ] [HIG] Submit report #work Due: 2025-12-25 - Overdue by 6 days
[2] [ ] [MED] Daily standup #meeting ↻ Daily Due: 2025-12-30
[3] [ ] [LOW] Read docs #learning Due: 2026-01-15
```

**Key points**:
- Format: `add <title> due YYYY-MM-DD`
- Due dates are optional (tasks without due dates work like before)
- Overdue tasks show `!OVERDUE!` indicator automatically
- Due date appears as `Due: YYYY-MM-DD` at end of task

---

### Creating a Recurring Task

Automate tasks that repeat daily, weekly, or monthly:

```
todo> add Daily_standup description Team_sync recurrence daily due 2025-12-30
Task 5 added successfully.

todo> list
[5] [ ] [MED] Daily standup #meeting ↻ Daily Due: 2025-12-30 - Team sync
```

**When you complete a recurring task**, the app automatically creates the next occurrence:

```
todo> toggle 5
Task 5 marked as complete.
Task 10 added successfully.  (next occurrence auto-created)

todo> list
[5] [✔] [MED] Daily standup #meeting ↻ Daily Due: 2025-12-30 - Team sync
[10] [ ] [MED] Daily standup #meeting ↻ Daily Due: 2025-12-31 - Team sync
```

**Key points**:
- Format: `add <title> recurrence daily/weekly/monthly`
- Recurrence patterns: `daily`, `weekly`, `monthly`
- Completing a recurring task creates next occurrence automatically
- Recurrence indicator: `↻ Daily` / `↻ Weekly` / `↻ Monthly`

---

### Viewing Reminders at Startup

When you launch the app, you'll see a summary of tasks needing attention:

```
$ python run.py

⚠ REMINDERS:
  - 2 overdue tasks
  - 1 task due today
  - 3 tasks due within 3 days

Overdue details:
  - Submit report (Due: 2025-12-25)
  - Review PR (Due: 2025-12-28)

Welcome to Todo Manager!
Type 'help' for available commands.

todo>
```

**Key points**:
- Reminders show automatically when app starts
- No reminders = no message (goes straight to menu)
- Overdue tasks listed with titles and dates
- Counts shown for "due today" and "due within 3 days"

---

## Command Reference

### Adding Tasks

**Format**: `add <title> [description <desc>] [priority <p>] [tags <t1,t2>] [due <date>] [recurrence <pattern>]`

**Examples**:
```
# Simple due date
add Buy_groceries due 2025-12-30

# Due date + priority
add Submit_report priority high due 2025-12-31

# Recurring task (daily)
add Daily_standup recurrence daily due 2025-12-30

# Recurring task (weekly)
add Team_meeting recurrence weekly due 2025-12-30

# Recurring task (monthly)
add Pay_rent recurrence monthly due 2025-01-31

# All features combined
add Review_code description PR_#123 priority high tags work,code due 2025-12-31 recurrence weekly
```

---

### Updating Tasks

**Format**: `update <id> [due <date>] [recurrence <pattern>]`

**Examples**:
```
# Add due date to existing task
update 3 due 2025-12-31

# Change recurrence pattern
update 5 recurrence weekly

# Remove due date (set to none or empty)
update 3 due none

# Remove recurrence
update 5 recurrence none

# Update both
update 7 due 2025-12-30 recurrence daily
```

---

### Completing Recurring Tasks

**Format**: `toggle <id>`

**Behavior**:
- Regular task: Marks complete (no new task created)
- Recurring task: Marks complete AND creates next occurrence

**Example**:
```
# Complete recurring task
todo> toggle 5
Task 5 marked as complete.
Task 10 added successfully.  (auto-created next occurrence)

# Next occurrence has:
# - New ID (10)
# - Same title, description, priority, tags, recurrence
# - New due date (calculated based on recurrence)
# - is_complete = False
```

---

## Recurrence Patterns

### Daily
- **Next occurrence**: Tomorrow (current due date + 1 day)
- **Example**: Due 2025-12-30 → Next due 2025-12-31

### Weekly
- **Next occurrence**: Same day next week (current due date + 7 days)
- **Example**: Due 2025-12-30 (Mon) → Next due 2026-01-06 (Mon)

### Monthly
- **Next occurrence**: Same day next month (with month-end handling)
- **Examples**:
  - Due 2025-01-15 → Next due 2025-02-15
  - Due 2025-01-31 → Next due 2025-02-28 (clamped to last day of Feb)
  - Due 2025-02-28 → Next due 2025-03-28
  - Due 2025-05-31 → Next due 2025-06-30 (clamped to last day of Jun)

---

## Edge Cases & Tips

### Overdue Tasks
- Tasks past due date show `!OVERDUE!` automatically
- Completing overdue task still creates next occurrence (if recurring)
- You can set due dates in the past (they become immediately overdue)

### Recurring Without Due Date
- If you create recurring task without due date, next occurrence uses completion date
- Example: Complete "Daily standup" (no due date) on 2025-12-30 → Next occurrence due 2025-12-31

### Deleting Recurring Tasks
- Deleting a recurring task only deletes that instance
- No future occurrences exist until current is completed
- Safe to delete: won't create future tasks

### Invalid Input
```
# Invalid date format
add Report due 31-12-2025
Error: Invalid date format. Use YYYY-MM-DD

# Invalid date (doesn't exist)
add Report due 2025-02-30
Error: Invalid date format. Use YYYY-MM-DD

# Invalid recurrence
add Task recurrence yearly
Error: Invalid recurrence. Choose: daily, weekly, monthly, none
```

---

## Display Format

### Task List Display

**Without due date/recurrence** (same as before):
```
[1] [ ] [MED] Buy groceries - Milk, eggs, bread
```

**With due date only**:
```
[2] [ ] [HIG] Submit report Due: 2025-12-31 - Q4 summary
```

**With recurrence only**:
```
[3] [ ] [MED] Daily standup ↻ Daily - Team sync
```

**With both due date and recurrence**:
```
[4] [ ] [MED] Weekly review ↻ Weekly Due: 2025-12-30 - Team meeting
```

**Overdue task**:
```
!OVERDUE! [5] [ ] [HIG] Submit report Due: 2025-12-25 - 6 days overdue
```

---

## Reminder Summary Examples

### Few Reminders
```
⚠ REMINDERS:
  - 2 overdue tasks
  - 1 task due today

Overdue details:
  - Submit report (Due: 2025-12-25)
  - Review PR (Due: 2025-12-28)
```

### Many Reminders
```
⚠ REMINDERS:
  - 15 overdue tasks
  - 3 tasks due today
  - 7 tasks due within 3 days
```

### No Reminders
```
(No message - goes straight to main menu)

Welcome to Todo Manager!
Type 'help' for available commands.
```

---

## Complete Workflow Example

### Scenario: Weekly Team Meeting

1. **Create recurring meeting**:
```
todo> add Team_meeting description Weekly_sync priority medium tags work,meeting recurrence weekly due 2025-12-30
Task 10 added successfully.
```

2. **View task**:
```
todo> list
[10] [ ] [MED] Team meeting #meeting #work ↻ Weekly Due: 2025-12-30 - Weekly sync
```

3. **Complete after meeting**:
```
todo> toggle 10
Task 10 marked as complete.
Task 11 added successfully.
```

4. **Next occurrence auto-created**:
```
todo> list
[10] [✔] [MED] Team meeting #meeting #work ↻ Weekly Due: 2025-12-30 - Weekly sync
[11] [ ] [MED] Team meeting #meeting #work ↻ Weekly Due: 2026-01-06 - Weekly sync
```

5. **See reminder next week**:
```
$ python run.py

⚠ REMINDERS:
  - 1 task due today

Welcome to Todo Manager!

todo> list
[11] [ ] [MED] Team meeting #meeting #work ↻ Weekly Due: 2026-01-06 - Weekly sync
```

---

## Troubleshooting

**Q: I don't see the due date in my task list**
- A: Make sure you're using `list` command (old tasks without due dates show normally)

**Q: Recurring task didn't create next occurrence**
- A: Check that recurrence was set correctly (`list` should show `↻ Daily/Weekly/Monthly`)
- A: Make sure you toggled to complete (not just deleted)

**Q: Overdue indicator not showing**
- A: Task must be incomplete AND due date must be in past
- A: Completed tasks don't show overdue (even if completed late)

**Q: Monthly recurrence seems wrong**
- A: Month-end dates clamp to last valid day (Jan 31 → Feb 28 is correct)
- A: See "Recurrence Patterns" section above for examples

---

## Compatibility

All existing features from 001-todo-basic and 002-todo-organization work unchanged:
- ✅ Add tasks without due dates (works like before)
- ✅ Priority and tags still work
- ✅ Search, filter, sort commands unchanged
- ✅ Tasks created before this feature still display correctly

New fields are optional - you can use the app exactly as before if you don't need due dates or recurrence.

---

## Next Steps

- Try creating a daily recurring task for your routine
- Set due dates on your important tasks
- Check reminders when you start the app each day
- Experiment with monthly recurrence for bills/reports

For more details, see the full specification at `specs/003-todo-advanced/spec.md`.
