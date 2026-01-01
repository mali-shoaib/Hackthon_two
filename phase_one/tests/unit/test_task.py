"""Unit tests for Task entity with due dates and recurrence."""

import pytest
from datetime import date
from src.domain.task import Task
from src.domain.priority import Priority
from src.domain.recurrence import Recurrence


class TestTaskDueDateRecurrence:
    """Test Task model with due dates and recurrence (T013-T015)."""

    def test_calculate_next_due_date_daily(self):
        """T013: Test daily recurrence calculation."""
        task = Task(
            id=1,
            title="Daily standup",
            due_date="2025-12-30",
            recurrence=Recurrence.DAILY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2025-12-31"

    def test_calculate_next_due_date_weekly(self):
        """T013: Test weekly recurrence calculation."""
        task = Task(
            id=1,
            title="Weekly meeting",
            due_date="2025-12-30",
            recurrence=Recurrence.WEEKLY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2026-01-06"  # 7 days later

    def test_calculate_next_due_date_monthly_standard(self):
        """T013: Test monthly recurrence calculation (standard case)."""
        task = Task(
            id=1,
            title="Monthly report",
            due_date="2025-01-15",
            recurrence=Recurrence.MONTHLY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2025-02-15"

    def test_calculate_next_due_date_monthly_jan31_to_feb28(self):
        """T013: Test monthly edge case: Jan 31 → Feb 28 (non-leap year)."""
        task = Task(
            id=1,
            title="Monthly bill",
            due_date="2025-01-31",
            recurrence=Recurrence.MONTHLY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2025-02-28"  # Clamped to last day of Feb

    def test_calculate_next_due_date_monthly_jan31_to_feb29_leap(self):
        """T013: Test monthly edge case: Jan 31 → Feb 29 (leap year)."""
        task = Task(
            id=1,
            title="Monthly bill",
            due_date="2024-01-31",
            recurrence=Recurrence.MONTHLY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2024-02-29"  # Leap year

    def test_calculate_next_due_date_monthly_may31_to_jun30(self):
        """T013: Test monthly edge case: May 31 → Jun 30."""
        task = Task(
            id=1,
            title="Monthly bill",
            due_date="2025-05-31",
            recurrence=Recurrence.MONTHLY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2025-06-30"  # Clamped to last day of Jun

    def test_calculate_next_due_date_monthly_year_rollover(self):
        """T013: Test monthly edge case: Dec 31 → Jan 31 (year rollover)."""
        task = Task(
            id=1,
            title="Monthly bill",
            due_date="2025-12-31",
            recurrence=Recurrence.MONTHLY
        )
        next_date = task.calculate_next_due_date()
        assert next_date == "2026-01-31"  # Year increments

    def test_calculate_next_due_date_no_recurrence_raises_error(self):
        """T013: Test calculate_next_due_date raises error if not recurring."""
        task = Task(
            id=1,
            title="One-time task",
            due_date="2025-12-30",
            recurrence=None
        )
        with pytest.raises(ValueError, match="not recurring"):
            task.calculate_next_due_date()

    def test_calculate_next_due_date_no_due_date_raises_error(self):
        """T013: Test calculate_next_due_date raises error if no due date."""
        task = Task(
            id=1,
            title="Recurring without date",
            recurrence=Recurrence.DAILY
        )
        with pytest.raises(ValueError, match="no due date"):
            task.calculate_next_due_date()

    def test_is_overdue_past_date(self):
        """T014: Test is_overdue returns True for past due date."""
        task = Task(
            id=1,
            title="Overdue task",
            due_date="2025-12-25",
            is_complete=False
        )
        assert task.is_overdue(today=date(2025, 12, 26)) is True

    def test_is_overdue_future_date(self):
        """T014: Test is_overdue returns False for future due date."""
        task = Task(
            id=1,
            title="Future task",
            due_date="2025-12-31",
            is_complete=False
        )
        assert task.is_overdue(today=date(2025, 12, 25)) is False

    def test_is_overdue_today(self):
        """T014: Test is_overdue returns False for today (not yet overdue)."""
        task = Task(
            id=1,
            title="Due today",
            due_date="2025-12-25",
            is_complete=False
        )
        assert task.is_overdue(today=date(2025, 12, 25)) is False

    def test_is_overdue_completed_task(self):
        """T014: Test is_overdue returns False for completed task (even if past due)."""
        task = Task(
            id=1,
            title="Completed late",
            due_date="2025-12-25",
            is_complete=True
        )
        assert task.is_overdue(today=date(2025, 12, 26)) is False

    def test_is_overdue_no_due_date(self):
        """T014: Test is_overdue returns False for task without due date."""
        task = Task(
            id=1,
            title="No deadline",
            is_complete=False
        )
        assert task.is_overdue(today=date(2025, 12, 26)) is False

    def test_create_next_occurrence_daily(self):
        """T015: Test create_next_occurrence creates new task instance."""
        original = Task(
            id=1,
            title="Daily standup",
            description="Team sync",
            priority=Priority.HIGH,
            tags={"work", "meeting"},
            due_date="2025-12-30",
            recurrence=Recurrence.DAILY
        )
        next_task = original.create_next_occurrence(next_id=10)

        # Check copied attributes
        assert next_task.title == "Daily standup"
        assert next_task.description == "Team sync"
        assert next_task.priority == Priority.HIGH
        assert next_task.tags == {"work", "meeting"}
        assert next_task.recurrence == Recurrence.DAILY

        # Check new attributes
        assert next_task.id == 10
        assert next_task.is_complete is False
        assert next_task.due_date == "2025-12-31"

    def test_create_next_occurrence_not_recurring_raises_error(self):
        """T015: Test create_next_occurrence raises error if not recurring."""
        task = Task(
            id=1,
            title="One-time task",
            due_date="2025-12-30"
        )
        with pytest.raises(ValueError, match="not recurring"):
            task.create_next_occurrence(next_id=2)

    def test_backward_compatibility_no_due_date_recurrence(self):
        """T016: Test tasks without due_date/recurrence work unchanged."""
        task = Task(
            id=1,
            title="Basic task",
            description="Old style",
            priority=Priority.MEDIUM,
            tags={"test"}
        )
        assert task.due_date is None
        assert task.recurrence is None
        assert task.is_overdue() is False
