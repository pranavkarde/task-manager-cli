"""Command-line interface for Task Manager."""
import argparse
from pathlib import Path

from .storage import load_tasks, save_tasks
from .tasks import add_task, complete_task, delete_task, list_tasks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tasker", description="A simple local task manager")
    parser.add_argument("--data", type=Path, default=Path.home() / ".task-manager" / "tasks.json", help="task data file")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list tasks")
    add = commands.add_parser("add", help="add a task")
    add.add_argument("title", help="short task description")
    done = commands.add_parser("done", help="mark a task complete")
    done.add_argument("id", type=int, help="task ID")
    remove = commands.add_parser("delete", help="delete a task")
    remove.add_argument("id", type=int, help="task ID")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        tasks = load_tasks(args.data)
        if args.command == "list":
            list_tasks(tasks)
        elif args.command == "add":
            task = add_task(tasks, args.title)
            save_tasks(args.data, tasks)
            print(f"Added [{task['id']}] {task['title']}")
        elif args.command == "done":
            task = complete_task(tasks, args.id)
            save_tasks(args.data, tasks)
            print(f"Completed [{task['id']}] {task['title']}")
        elif args.command == "delete":
            task = delete_task(tasks, args.id)
            save_tasks(args.data, tasks)
            print(f"Deleted [{task['id']}] {task['title']}")
        return 0
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
