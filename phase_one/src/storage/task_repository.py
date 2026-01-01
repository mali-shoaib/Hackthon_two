"""TaskRepository - In-memory storage for tasks."""

from typing import List, Optional, Set
from src.domain.task import Task
from src.domain.priority import Priority
from src.domain.recurrence import Recurrence


class TaskRepository:
    """In-memory repository for CRUD operations on tasks.

    Uses a dictionary for O(1) lookup by ID and maintains an auto-incrementing
    ID counter that never reuses IDs (monotonically increasing).

    Attributes:
        _tasks (dict): Dictionary mapping task IDs to Task objects
        _next_id (int): Next available task ID (starts at 1, never decrements)
    """

    def __init__(self):
        """Initialize an empty task repository."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(
        self,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        tags: Optional[Set[str]] = None,
        due_date: Optional[str] = None,
        recurrence: Optional[Recurrence] = None
    ) -> Task:
        """Add a new task to the repository (T010 - extended).

        Args:
            title: Task title (required, non-empty)
            description: Task description (optional, defaults to empty string)
            priority: Task priority (optional, defaults to Priority.MEDIUM)
            tags: Set of category tags (optional, defaults to empty set)
            due_date: Deadline in YYYY-MM-DD format (optional, defaults to None)
            recurrence: Repetition pattern (optional, defaults to None)

        Returns:
            The created Task object with auto-generated ID

        Raises:
            ValueError: If title is empty (validation from Task entity)
            ValueError: If due_date is invalid format
        """
        # Create task with auto-generated ID (FR-003)
        # Task constructor handles title and due_date validation (FR-011, FR-003)
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence=recurrence
        )

        # Store task and increment ID counter
        self._tasks[task.id] = task
        self._next_id += 1

        return task

    def get(self, task_id: int) -> Task:
        """Retrieve a task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object with the specified ID

        Raises:
            KeyError: If no task exists with the specified ID (FR-014)
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task {task_id} not found")
        return self._tasks[task_id]

    def get_all(self) -> List[Task]:
        """Retrieve all tasks.

        Returns:
            List of all Task objects in insertion order (Python 3.7+ dict ordering)
            Empty list if no tasks exist
        """
        return list(self._tasks.values())

    def update(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        due_date: Optional[str] = None,
        recurrence: Optional[Recurrence] = None
    ) -> Task:
        """Update a task's title, description, priority, due_date, and/or recurrence (T011 - extended).

        Args:
            task_id: The ID of the task to update
            title: New title (optional, None means no change)
            description: New description (optional, None means no change)
            priority: New priority (optional, None means no change)
            due_date: New due date or "" to clear (optional, None means no change)
            recurrence: New recurrence or Recurrence.NONE to clear (optional, None means no change)

        Returns:
            The updated Task object

        Raises:
            KeyError: If no task exists with the specified ID (FR-014)
            ValueError: If title is provided but empty (validation from Task entity)
            ValueError: If due_date is invalid format
        """
        # Check task exists (FR-014)
        task = self.get(task_id)

        # Update title if provided
        if title is not None:
            # Validate title (FR-011)
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip() if description else ""

        # Update priority if provided
        if priority is not None:
            task.priority = priority

        # Update due_date if provided (empty string clears it)
        if due_date is not None:
            if due_date == "":
                task.due_date = None
            else:
                # Validate due date
                from ..ui.validators import validate_due_date
                validate_due_date(due_date)
                task.due_date = due_date

        # Update recurrence if provided
        if recurrence is not None:
            task.recurrence = recurrence

        return task

    def delete(self, task_id: int) -> None:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Raises:
            KeyError: If no task exists with the specified ID (FR-014)

        Note:
            Deleted task IDs are never reused (per spec assumption)
        """
        # Check task exists before deletion (FR-014)
        if task_id not in self._tasks:
            raise KeyError(f"Task {task_id} not found")

        del self._tasks[task_id]

    def toggle_complete(self, task_id: int) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The Task object with updated status

        Raises:
            KeyError: If no task exists with the specified ID (FR-014)
        """
        # Get task (raises KeyError if not found)
        task = self.get(task_id)

        # Toggle status using Task entity method (FR-009)
        task.toggle_complete()

        return task
