# Task Manager CLI

A small Python command-line task manager. Tasks are stored locally in JSON; no third-party runtime dependencies are needed.

## Requirements

Python 3.10 or newer.

## Install

From this directory, run:

```bash
python -m pip install .
```

## Use

```bash
tasker add "Write project proposal"
tasker list
tasker done 1
tasker delete 1
```

You can also run it without installing:

```bash
python -m task_manager.cli --data ./tasks.json add "Buy groceries"
python -m task_manager.cli --data ./tasks.json list
```

By default, data is stored at `~/.task-manager/tasks.json`. Use `--data PATH` before the command to select another file. Titles are trimmed, internal whitespace is normalized, and empty or overlong titles are rejected. Invalid task files and missing IDs produce clear errors.
