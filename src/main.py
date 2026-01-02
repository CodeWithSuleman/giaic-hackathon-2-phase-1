import sys
from src.store.memory import TodoStore
from src.core.services import TodoService
from src.cli.commands import CLICommands
#.
def main():
    store = TodoStore()
    service = TodoService(store)
    cli_commands = CLICommands(service)

    if len(sys.argv) < 2:
        print("Usage: python main.py [command] [arguments]")
        print("Commands: add, list, complete, update, delete")
        return

    command = sys.argv[1]
    args = sys.argv[2:]

    try:
        if command == "add":
            if len(args) < 1:
                print("Error: Description is required for 'add' command.")
                return
            description = " ".join(args)
            cli_commands.add_todo_command(description)
        elif command == "list":
            cli_commands.list_todos_command()
        elif command == "complete":
            if len(args) < 1:
                print("Error: Todo ID is required for 'complete' command.")
                return
            todo_id = int(args[0])
            cli_commands.complete_todo_command(todo_id)
        elif command == "update":
            if len(args) < 2:
                print("Error: Todo ID and new description are required for 'update' command.")
                return
            todo_id = int(args[0])
            new_description = " ".join(args[1:])
            cli_commands.update_todo_command(todo_id, new_description)
        elif command == "delete":
            if len(args) < 1:
                print("Error: Todo ID is required for 'delete' command.")
                return
            todo_id = int(args[0])
            cli_commands.delete_todo_command(todo_id)
        else:
            print(f"Error: Unknown command '{command}'")
    except ValueError:
        print("Error: Invalid ID. Please provide a number.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
    
# Project refactored and ready for merge