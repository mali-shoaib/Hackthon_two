"""Task entity - Domain model for todo items."""

import calendar
from datetime import datetime, date, timedelta
from typing import Optional, Set

from .priority import Priority
from .recurrence import Recurrence


class Task:
    """Represents a todo task with title, description, and completion status.

    Attributes:
        id (int): Unique task identifier (auto-generated, never reused)
        title (str): Task title (required, non-empty)
        description (str): Task description (optional, can be empty)
        is_complete (bool): Completion status (True = complete, False = incomplete)
        priority (Priority): Priority level (High, Medium, or Low, defaults to Medium)
        tags (Set[str]): Category labels (set of lowercase strings, can be empty)
        created_at (datetime): Creation timestamp (auto-set on creation)
        due_date (Optional[str]): Deadline in YYYY-MM-DD format (None if no deadline)
        recurrence (Optional[Recurrence]): Repetition pattern (None if one-time task)
    """

    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        is_complete: bool = False,
        priority: Priority = Priority.MEDIUM,
        tags: Optional[Set[str]] = None,
        created_at: Optional[datetime] = None,
        due_date: Optional[str] = None,
        recurrence: Optional[Recurrence] = None
    ):
        """Initialize a Task entity.

        Args:
            id: Unique task identifier
            title: Task title (must be non-empty)
            description: Task description (optional, defaults to empty string)
            is_complete: Completion status (defaults to False)
            priority: Priority level (defaults to Priority.MEDIUM)
            tags: Set of category tags (defaults to empty set)
            created_at: Creation timestamp (defaults to current time)
            due_date: Deadline in YYYY-MM-DD format (optional, None = no deadline)
            recurrence: Repetition pattern (optional, None = one-time task)

        Raises:
            ValueError: If title is empty or contains only whitespace
            ValueError: If due_date is invalid format
        """
        # Title validation (FR-011: title must not be empty)
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Due date validation (T012)
        if due_date is not None:
            # Import here to avoid circular dependency
            from ..ui.validators import validate_due_date
            validate_due_date(due_date)  # Raises ValueError if invalid

        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.is_complete = is_complete
        self.priority = priority
        self.tags = tags if tags is not None else set()
        self.created_at = created_at if created_at is not None else datetime.now()
        self.due_date = due_date
        self.recurrence = recurrence

    def toggle_complete(self):
        """Toggle the task's completion status.

        Changes incomplete → complete or complete → incomplete.
        Supports idempotent state transitions per FR-009.
        """
        self.is_complete = not self.is_complete

    def add_tag(self, tag: str) -> None:
        """Add a tag to the task.

        Args:
            tag: Tag to add (will be normalized to lowercase)

        Raises:
            ValueError: If tag format is invalid
        """
        import re

        # Normalize to lowercase
        normalized_tag = tag.lower().strip()

        # Validate tag format (alphanumeric + hyphen, 1-50 chars)
        if not normalized_tag:
            raise ValueError("Tag cannot be empty")
        if len(normalized_tag) > 50:
            raise ValueError(f"Tag too long: {tag} (max 50 characters)")
        if not re.match(r'^[a-z0-9-]+$', normalized_tag):
            raise ValueError(f"Invalid tag format: {tag}. Tags must contain only letters, numbers, and hyphens")

        # Add to set (automatically handles duplicates)
        self.tags.add(normalized_tag)

    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the task (case-insensitive).

        Args:
            tag: Tag to remove

        Note:
            No error if tag doesn't exist (idempotent)
        """
        # Normalize to lowercase for case-insensitive removal
        normalized_tag = tag.lower().strip()
        # discard() doesn't raise error if tag doesn't exist
        self.tags.discard(normalized_tag)

    def has_tag(self, tag: str) -> bool:
        """Check if task has a specific tag (case-insensitive).

        Args:
            tag: Tag to check

        Returns:
            True if tag exists, False otherwise
        """
        normalized_tag = tag.lower().strip()
        return normalized_tag in self.tags

    def format_detailed(self, today: Optional[date] = None) -> str:
        """Detailed string representation with priority, tags, due date, and recurrence (T021-T022).

        Args:
            today: Reference date for overdue detection (defaults to date.today())

        Returns:
            String in format: "[!OVERDUE!] [ID] [STATUS] [PRIORITY] Title #tags ↻ Recurrence Due: YYYY-MM-DD - Description"
        """
        # Overdue indicator (T022)
        overdue_prefix = "!OVERDUE! " if self.is_overdue(today) else ""

        # Status indicator
        status = "✔" if self.is_complete else " "

        # Priority display (first 3 chars uppercase)
        priority_str = f"[{self.priority.value.upper()[:3]}]"

        # Tags display (sorted, with # prefix)
        tags_str = " ".join(f"#{tag}" for tag in sorted(self.tags)) if self.tags else ""

        # Recurrence display (T021)
        recurrence_str = f"↻ {self.recurrence.value}" if self.recurrence else ""

        # Due date display (T021)
        due_str = f"Due: {self.due_date}" if self.due_date else ""

        # Build result
        result = f"{overdue_prefix}[{self.id}] [{status}] {priority_str} {self.title}"
        if tags_str:
            result += f" {tags_str}"
        if recurrence_str:
            result += f" {recurrence_str}"
        if due_str:
            result += f" {due_str}"
        if self.description:
            result += f" - {self.description}"

        return result

    def __str__(self):
        """String representation of the task (backward compatible format).

        Returns:
            String in format: "[ID] STATUS Title - Description"
        """
        # Status indicator (backward compatible: ✖ for incomplete, ✔ for complete)
        status = "✔" if self.is_complete else "✖"

        # Build result (old format without priority/tags)
        # Note: Always include " - " separator for backward compatibility,
        # even when description is empty
        result = f"[{self.id}] {status} {self.title} - {self.description}"

        return result

    def __repr__(self):
        """Developer-friendly representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', is_complete={self.is_complete}, priority={self.priority}, tags={self.tags}, due_date={self.due_date}, recurrence={self.recurrence})"

    def is_overdue(self, today: Optional[date] = None) -> bool:
        """Check if task is overdue (T006).

        Args:
            today: Reference date (defaults to date.today())

        Returns:
            True if task has due_date, is incomplete, and due_date < today
            False otherwise

        Examples:
            task = Task(..., due_date="2025-12-25", is_complete=False)
            task.is_overdue(date(2025, 12, 26))  # True
            task.is_overdue(date(2025, 12, 24))  # False
        """
        if not self.due_date or self.is_complete:
            return False

        if today is None:
            today = date.today()

        task_due_date = date.fromisoformat(self.due_date)
        return task_due_date < today

    def calculate_next_due_date(self) -> str:
        """Calculate next due date based on recurrence pattern (T007).

        Returns:
            Next due date in YYYY-MM-DD format:
            - DAILY: current due_date + 1 day
            - WEEKLY: current due_date + 7 days
            - MONTHLY: same day next month (clamped to last valid day)

        Raises:
            ValueError: If recurrence is None or due_date is None

        Examples:
            # Daily
            task.due_date = "2025-12-30"
            task.recurrence = Recurrence.DAILY
            task.calculate_next_due_date()  # "2025-12-31"

            # Monthly edge case (T009)
            task.due_date = "2025-01-31"
            task.recurrence = Recurrence.MONTHLY
            task.calculate_next_due_date()  # "2025-02-28" (or "2025-02-29" in leap year)
        """
        if self.recurrence is None:
            raise ValueError("Cannot calculate next occurrence: task is not recurring")

        if self.due_date is None:
            raise ValueError("Cannot calculate next occurrence: task has no due date")

        current_date = date.fromisoformat(self.due_date)

        if self.recurrence == Recurrence.DAILY:
            next_date = current_date + timedelta(days=1)
            return next_date.isoformat()

        elif self.recurrence == Recurrence.WEEKLY:
            next_date = current_date + timedelta(days=7)
            return next_date.isoformat()

        elif self.recurrence == Recurrence.MONTHLY:
            # Monthly recurrence with edge case handling (T009)
            # Increment month
            next_month = current_date.month + 1
            next_year = current_date.year

            if next_month > 12:
                next_month = 1
                next_year += 1

            # Get last day of target month using calendar.monthrange
            last_day = calendar.monthrange(next_year, next_month)[1]

            # Clamp day to last valid day
            # Example: Jan 31 → Feb has only 28/29 days → clamp to Feb 28/29
            next_day = min(current_date.day, last_day)

            next_date = date(next_year, next_month, next_day)
            return next_date.isoformat()

        else:
            raise ValueError(f"Unknown recurrence pattern: {self.recurrence}")

    def create_next_occurrence(self, next_id: int) -> 'Task':
        """Create next instance of recurring task (T008).

        Args:
            next_id: ID for new task instance

        Returns:
            New Task instance with:
            - Copied: title, description, priority, tags, recurrence
            - New: id (next_id), created_at (now), is_complete (False)
            - Calculated: due_date (based on recurrence pattern)

        Raises:
            ValueError: If recurrence is None (not a recurring task)

        Example:
            original = Task(..., due_date="2025-12-30", recurrence=Recurrence.DAILY)
            next_task = original.create_next_occurrence(next_id=10)
            # next_task.due_date = "2025-12-31"
        """
        if self.recurrence is None:
            raise ValueError("Cannot create next occurrence: task is not recurring")

        # Calculate next due date
        next_due_date = self.calculate_next_due_date()

        # Create new task instance with copied attributes
        return Task(
            id=next_id,
            title=self.title,
            description=self.description,
            is_complete=False,  # New occurrence starts incomplete
            priority=self.priority,
            tags=self.tags.copy(),  # Copy tags set
            created_at=datetime.now(),  # New timestamp
            due_date=next_due_date,  # Calculated next due date
            recurrence=self.recurrence  # Same recurrence pattern
        )
