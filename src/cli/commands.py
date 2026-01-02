from typing import List
from src.core.model import Todo
from src.core.services import TodoService

class CLICommands:
    def __init__(self, service: TodoService):
        self._service = service

    def add_todo_command(self, description: str):
        try:
            todo = self._service.add_todo(description)
            print(f"Added todo: \"{todo.description}\"")
        except ValueError as e:
            print(f"Error: {e}")

    def list_todos_command(self):
        todos = self._service.get_all_todos()
        if not todos:
            print("No todos found.")
            return

        print("ID | Description           | Status")
        print("---|-----------------------|----------")
        for todo in todos:
            status = "Complete" if todo.completed else "Incomplete"
            print(f"{todo.id:<2} | {todo.description:<21} | {status}")

    def complete_todo_command(self, todo_id: int):
        try:
            todo = self._service.complete_todo(todo_id)
            if todo:
                print(f"Todo {todo_id} marked as complete.")
            else:
                print(f"Error: Todo with ID {todo_id} not found or already completed.")
        except ValueError as e:
            print(f"Error: {e}")
        except TypeError: # Raised if todo_id is not convertible to int
            print("Error: Invalid ID. Please provide a number.")

    def update_todo_command(self, todo_id: int, new_description: str):
        try:
            todo = self._service.update_todo(todo_id, new_description)
            if todo:
                print(f"Todo {todo_id} updated.")
            else:
                print(f"Error: Todo with ID {todo_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")
        except TypeError: # Raised if todo_id is not convertible to int
            print("Error: Invalid ID. Please provide a number.")

    def delete_todo_command(self, todo_id: int):
        try:
            if self._service.delete_todo(todo_id):
                print(f"Todo {todo_id} deleted.")
            else:
                print(f"Error: Todo with ID {todo_id} not found.")
        except TypeError: # Raised if todo_id is not convertible to int
            print("Error: Invalid ID. Please provide a number.")
