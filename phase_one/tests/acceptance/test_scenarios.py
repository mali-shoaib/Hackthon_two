"""Acceptance tests for todo application - Spec scenario validation.

These tests map directly to acceptance scenarios in spec.md to ensure
100% traceability from requirements to implementation.
"""

import pytest
from unittest.mock import MagicMock
from src.domain.task import Task
from src.storage.task_repository import TaskRepository
from src.commands.add_task import AddTaskCommand
from src.commands.view_tasks import ViewTasksCommand


class TestUserStory1_AddAndViewTasks:
    """Acceptance tests for User Story 1: Add and View Tasks (Priority P1)."""

    def setup_method(self):
        """Set up test fixtures for each test method."""
        self.repository = TaskRepository()

    # US1-Scenario1: Add task with description
    def test_add_task_with_title_and_description(self):
        """Given the application is running,
        When I add a task with title "Buy groceries" and description "Milk, eggs, bread",
        Then the task is created with a unique ID, status is Incomplete,
        and a confirmation message is shown.
        """
        command = AddTaskCommand(self.repository)

        result = command.execute("Buy groceries", "Milk, eggs, bread")

        # Verify task created with unique ID
        assert result["success"] is True
        task_id = result["task_id"]
        assert task_id == 1

        # Verify task exists in repository
        task = self.repository.get(task_id)
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.is_complete is False  # Status is Incomplete

        # Verify confirmation message
        assert result["message"] == f"Task {task_id} added successfully."

    # US1-Scenario2: View task list
    def test_view_all_tasks_displays_correct_format(self):
        """Given I have added multiple tasks,
        When I view the task list,
        Then all tasks are displayed with their ID, title, description,
        and completion status (✔ for complete, ✖ for incomplete).
        """
        # Add multiple tasks
        self.repository.add("Buy groceries", "Milk, eggs, bread")
        task2 = self.repository.add("Call dentist", "")
        # Mark second task as complete
        self.repository.toggle_complete(task2.id)

        command = ViewTasksCommand(self.repository)
        result = command.execute()

        # Verify result contains all tasks
        assert result["success"] is True
        output = result["output"]

        # Verify format: [ID] STATUS Title - Description
        assert "[1] ✖ Buy groceries - Milk, eggs, bread" in output
        assert "[2] ✔ Call dentist -" in output

    # US1-Scenario3: Add task without description
    def test_add_task_with_title_only(self):
        """Given the application is running,
        When I add a task with only a title "Call dentist" and no description,
        Then the task is created successfully with an empty description.
        """
        command = AddTaskCommand(self.repository)

        result = command.execute("Call dentist", "")

        # Verify task created
        assert result["success"] is True
        task_id = result["task_id"]

        # Verify task has empty description
        task = self.repository.get(task_id)
        assert task.title == "Call dentist"
        assert task.description == ""
        assert task.is_complete is False

    # US1-Scenario4: Add task without title (error)
    def test_add_task_without_title_shows_error(self):
        """Given I try to add a task without a title,
        When I submit the request,
        Then I receive a clear error message stating that title is required.
        """
        command = AddTaskCommand(self.repository)

        result = command.execute("", "Some description")

        # Verify error response
        assert result["success"] is False
        assert "Title cannot be empty" in result["message"]

    def test_view_empty_task_list(self):
        """Given no tasks exist,
        When I view the task list,
        Then I see "No tasks found."
        """
        command = ViewTasksCommand(self.repository)

        result = command.execute()

        assert result["success"] is True
        assert result["output"] == "No tasks found."
