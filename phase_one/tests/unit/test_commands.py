"""Unit tests for command classes."""

import pytest
from src.domain.task import Task
from src.storage.task_repository import TaskRepository
from src.commands.add_task import AddTaskCommand
from src.commands.view_tasks import ViewTasksCommand


class TestAddTaskCommand:
    """Unit tests for AddTaskCommand."""

    def setup_method(self):
        """Set up test fixtures."""
        self.repository = TaskRepository()
        self.command = AddTaskCommand(self.repository)

    def test_execute_with_valid_title_and_description(self):
        """Test adding a task with both title and description."""
        result = self.command.execute("Test Task", "Test Description")

        assert result["success"] is True
        assert result["task_id"] == 1
        assert "added successfully" in result["message"]

    def test_execute_with_title_only(self):
        """Test adding a task with title but no description."""
        result = self.command.execute("Test Task", "")

        assert result["success"] is True
        assert result["task_id"] == 1

        # Verify task in repository
        task = self.repository.get(1)
        assert task.title == "Test Task"
        assert task.description == ""

    def test_execute_with_empty_title_returns_error(self):
        """Test that empty title returns error."""
        result = self.command.execute("", "Some description")

        assert result["success"] is False
        assert "Title cannot be empty" in result["message"]

    def test_execute_with_whitespace_only_title_returns_error(self):
        """Test that whitespace-only title returns error."""
        result = self.command.execute("   ", "Some description")

        assert result["success"] is False
        assert "Title cannot be empty" in result["message"]

    def test_multiple_tasks_get_unique_ids(self):
        """Test that multiple tasks get unique, incrementing IDs."""
        result1 = self.command.execute("Task 1", "")
        result2 = self.command.execute("Task 2", "")
        result3 = self.command.execute("Task 3", "")

        assert result1["task_id"] == 1
        assert result2["task_id"] == 2
        assert result3["task_id"] == 3


class TestViewTasksCommand:
    """Unit tests for ViewTasksCommand."""

    def setup_method(self):
        """Set up test fixtures."""
        self.repository = TaskRepository()
        self.command = ViewTasksCommand(self.repository)

    def test_execute_with_empty_repository(self):
        """Test viewing tasks when repository is empty."""
        result = self.command.execute()

        assert result["success"] is True
        assert result["output"] == "No tasks found."

    def test_execute_with_one_task(self):
        """Test viewing tasks with one task in repository."""
        self.repository.add("Test Task", "Test Description")

        result = self.command.execute()

        assert result["success"] is True
        assert "[1] ✖ Test Task - Test Description" in result["output"]

    def test_execute_with_multiple_tasks(self):
        """Test viewing tasks with multiple tasks."""
        self.repository.add("Task 1", "Desc 1")
        self.repository.add("Task 2", "Desc 2")
        self.repository.add("Task 3", "")

        result = self.command.execute()

        assert result["success"] is True
        output = result["output"]
        assert "[1] ✖ Task 1 - Desc 1" in output
        assert "[2] ✖ Task 2 - Desc 2" in output
        assert "[3] ✖ Task 3 -" in output

    def test_execute_displays_completion_status(self):
        """Test that completed tasks show ✔ and incomplete show ✖."""
        task1 = self.repository.add("Incomplete Task", "")
        task2 = self.repository.add("Complete Task", "")
        self.repository.toggle_complete(task2.id)

        result = self.command.execute()

        assert "[1] ✖ Incomplete Task" in result["output"]
        assert "[2] ✔ Complete Task" in result["output"]

    def test_execute_preserves_task_order(self):
        """Test that tasks are displayed in insertion order."""
        self.repository.add("First", "")
        self.repository.add("Second", "")
        self.repository.add("Third", "")

        result = self.command.execute()

        # Verify order by checking indices
        lines = result["output"].split("\n")
        assert lines[0].startswith("[1]")
        assert lines[1].startswith("[2]")
        assert lines[2].startswith("[3]")
