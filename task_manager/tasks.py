"""Task operations and input validation."""
from typing import Any


def validate_title(title: str) -> str:
    cleaned = " ".join(title.split())
    if not cleaned:
        raise ValueError("task title cannot be empty")
    if len(cleaned) > 120:
        raise ValueError("task title must be 120 characters or fewer")
    return cleaned


def add_task(tasks: list[dict[str, Any]], title: str) -> dict[str, Any]:
    cleaned = validate_title(title)
    task = {"id": max((t["id"] for t in tasks), default=0) + 1, "title": cleaned, "completed": False}
    tasks.append(task)
    return task


def find_task(tasks: list[dict[str, Any]], task_id: int) -> dict[str, Any]:
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"no task found with ID {task_id}")


def complete_task(tasks: list[dict[str, Any]], task_id: int) -> dict[str, Any]:
    task = find_task(tasks, task_id)
    task["completed"] = True
    return task


def delete_task(tasks: list[dict[str, Any]], task_id: int) -> dict[str, Any]:
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


def list_tasks(tasks: list[dict[str, Any]]) -> None:
    if not tasks:
        print("No tasks yet. Add one with: tasker add \"your task\"")
        return
    for task in tasks:
        mark = "x" if task["completed"] else " "
        print(f"[{mark}] {task['id']:>3}  {task['title']}")
