# Quickstart Guide: In-Memory Python Console Todo App

**Date**: 2026-01-02
**Feature**: 001-phase-1-in-memory-python-console-todo-app

This guide provides instructions on how to set up and run the console-based Todo application.

## Prerequisites

-   Python 3.9 or higher

## Setup

1.  **No installation needed**: The application is designed to run directly from the source code with no external dependencies for this phase.

2.  **Navigate to the project directory**: Open your terminal and change into the root directory of this project.

## How to Run

The application is operated through a single entrypoint, `main.py`, by passing commands and arguments to it.

### 1. Add a Todo

To add a new task, use the `add` command followed by the task description in quotes.

```sh
python main.py add "Create a quickstart guide"
```

### 2. List All Todos

To see all the tasks currently in your list, use the `list` command.

```sh
python main.py list
```
**Example Output**:
```
ID | Description             | Status
---|-------------------------|----------
1  | Create a quickstart guide | Incomplete
```

### 3. Mark a Todo as Complete

To mark a task as done, use the `complete` command followed by the task's ID number.

```sh
python main.py complete 1
```

### 4. Update a Todo

To change the description of a task, use the `update` command with the task's ID and the new description.

```sh
python main.py update 1 "Write and finalize the quickstart guide"
```

### 5. Delete a Todo

To remove a task from the list, use the `delete` command with the task's ID.

```sh
python main.py delete 1
```

## Important Notes

-   **In-Memory Storage**: This application is for demonstration and Phase I planning. All tasks are stored in memory and will be lost when the program exits.
-   **Error Handling**: The application will provide simple error messages for invalid commands or non-existent task IDs.