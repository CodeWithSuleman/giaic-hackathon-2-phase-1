from typing import List, Optional
from src.core.model import Todo
from src.store.memory import TodoStore

class TodoService:
    def __init__(self, store: TodoStore):
        self._store = store

    def add_todo(self, description: str) -> Todo:
        if not description:
            raise ValueError("Description cannot be empty.")
        return self._store.add_todo(description)

    def get_all_todos(self) -> List[Todo]:
        return self._store.get_all_todos()

    def complete_todo(self, todo_id: int) -> Optional[Todo]:
        todo = self._store.get_todo_by_id(todo_id)
        if todo and not todo.completed:
            return self._store.update_todo(todo_id, completed=True)
        return None

    def update_todo(self, todo_id: int, new_description: str) -> Optional[Todo]:
        if not new_description:
            raise ValueError("Description cannot be empty.")
        return self._store.update_todo(todo_id, new_description=new_description)

    def delete_todo(self, todo_id: int) -> bool:
        return self._store.delete_todo(todo_id)

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        return self._store.get_todo_by_id(todo_id)
