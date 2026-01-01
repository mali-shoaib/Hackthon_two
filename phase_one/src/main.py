"""Main entry point for Todo Manager application."""

from src.storage.task_repository import TaskRepository
from src.commands.add_task import AddTaskCommand
from src.commands.update_task import UpdateTaskCommand
from src.commands.view_tasks import ViewTasksCommand
from src.ui.console import parse_command, parse_add_command, parse_update_command, get_help_text


def main():
    """Main application loop."""
    # Initialize repository (in-memory storage)
    repository = TaskRepository()

    # Initialize commands
    add_cmd = AddTaskCommand(repository)
    update_cmd = UpdateTaskCommand(repository)
    view_cmd = ViewTasksCommand(repository)

    # Welcome message
    print("Welcome to Todo Manager!")
    print("Type 'help' for available commands.\n")

    # REPL loop
    while True:
        try:
            # Get user input
            user_input = input("todo> ")

            # Parse command
            command, args = parse_command(user_input)

            if not command:
                continue

            # Handle commands
            if command in ["quit", "exit"]:
                print("Goodbye!")
                break

            elif command == "help":
                print(get_help_text())

            elif command == "add":
                if args:
                    title, description, priority, tags, due_date, recurrence = parse_add_command(args[0])
                    result = add_cmd.execute(title, description, priority, tags if tags else None, due_date, recurrence)
                    print(result["message"])
                else:
                    print("Error: Please provide a task title.")

            elif command == "update":
                if args:
                    task_id, title, description, priority, add_tags, remove_tags, due_date, recurrence = parse_update_command(args[0])
                    if task_id is None:
                        print("Error: Please provide a valid task ID.")
                    else:
                        result = update_cmd.execute(task_id, title, description, priority, add_tags, remove_tags, due_date, recurrence)
                        print(result["message"])
                else:
                    print("Error: Please provide a task ID and fields to update.")

            elif command in ["list", "view"]:
                result = view_cmd.execute()
                print(result["output"])

            else:
                print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            # Catch all exceptions to prevent crashes (FR-014, SC-006, SC-008)
            print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
