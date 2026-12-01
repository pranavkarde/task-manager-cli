"""JSON persistence with validation and atomic writes."""
import json
import os
from pathlib import Path
from typing import Any


def load_tasks(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError(f"cannot read task data in {path}: {exc}") from exc
    if not isinstance(data, list) or any(not _valid_task(item) for item in data):
        raise ValueError(f"task data in {path} has an invalid format")
    return data


def _valid_task(item: Any) -> bool:
    return (isinstance(item, dict) and isinstance(item.get("id"), int)
            and isinstance(item.get("title"), str) and isinstance(item.get("completed"), bool))


def save_tasks(path: Path, tasks: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(path.suffix + ".tmp")
    try:
        temp_path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")
        os.replace(temp_path, path)
    except OSError:
        try:
            temp_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise
