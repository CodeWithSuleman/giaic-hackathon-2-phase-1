from typing import List, Optional
from src.core.model import Todo

class TodoStore:
    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id: int = 1

    def _generate_id(self) -> int:
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_todo(self, description: str) -> Todo:
        todo = Todo(id=self._generate_id(), description=description)
        self._todos.append(todo)
        return todo

    def get_all_todos(self) -> List[Todo]:
        return list(self._todos)

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        return next((todo for todo in self._todos if todo.id == todo_id), None)

    def update_todo(self, todo_id: int, new_description: Optional[str] = None, completed: Optional[bool] = None) -> Optional[Todo]:
        todo = self.get_todo_by_id(todo_id)
        if todo:
            if new_description is not None:
                todo.description = new_description
            if completed is not None:
                todo.completed = completed
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        initial_count = len(self._todos)
        self._todos = [todo for todo in self._todos if todo.id != todo_id]
        return len(self._todos) < initial_count
