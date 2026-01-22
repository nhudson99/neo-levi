"""Task management for Neo Leviathan agent."""

from typing import Optional, List
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class TodoItem:
    """Represents a single todo item within a task."""
    id: str
    title: str
    status: str = "pending"  # pending, in_progress, completed
    description: str = ""
    
    def to_dict(self):
        """Convert todo item to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "description": self.description,
        }


@dataclass
class Task:
    """Represents an agent task."""
    id: str
    title: str
    description: str
    created_at: str
    status: str = "pending"  # pending, in_progress, completed, failed
    result: Optional[str] = None
    todo_items: List[TodoItem] = field(default_factory=list)

    def to_dict(self):
        """Convert task to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at,
            "status": self.status,
            "result": self.result,
            "todo_items": [item.to_dict() for item in self.todo_items],
        }
    
    def set_todo_items(self, items: List[dict]):
        """Set or replace todo items from a list of dicts."""
        self.todo_items = []
        for idx, item in enumerate(items):
            todo_item = TodoItem(
                id=f"todo_{idx + 1}",
                title=item.get("title", ""),
                status=item.get("status", "pending"),
                description=item.get("description", "")
            )
            self.todo_items.append(todo_item)
    
    def update_todo_item_status(self, todo_id: str, status: str) -> bool:
        """Update status of a specific todo item. Returns True if found."""
        for item in self.todo_items:
            if item.id == todo_id:
                item.status = status
                return True
        return False


# Simple in-memory task store
_tasks: dict = {}
_task_counter: int = 0


def create_task(title: str, description: str) -> Task:
    """Create a new task and return it."""
    global _task_counter
    _task_counter += 1
    task_id = f"task_{_task_counter}"
    task = Task(
        id=task_id,
        title=title,
        description=description,
        created_at=datetime.now().isoformat(),
        status="pending",
    )
    _tasks[task_id] = task
    return task


def get_task(task_id: str) -> Optional[Task]:
    """Get a task by ID."""
    return _tasks.get(task_id)


def update_task_status(task_id: str, status: str, result: Optional[str] = None) -> Optional[Task]:
    """Update task status and optional result."""
    task = _tasks.get(task_id)
    if task:
        task.status = status
        if result:
            task.result = result
    return task


def list_tasks() -> list:
    """Return all tasks."""
    return list(_tasks.values())


def get_all_tasks_dict() -> dict:
    """Return all tasks as dict list."""
    return [task.to_dict() for task in _tasks.values()]
