# Console API Contract

**Date**: 2026-01-02
**Feature**: 001-phase-1-in-memory-python-console-todo-app

This document defines the command-line interface (CLI) for the in-memory Todo application. The interface is designed to be simple, predictable, and driven by explicit commands.

## Command Structure

The application is invoked via a main script. All commands are passed as arguments to this script.

```sh
python main.py [COMMAND] [ARGUMENTS...]
```

## Commands

### 1. Add a Todo

Adds a new todo item to the list.

-   **Command**: `add`
-   **Argument**: `<description>` (string, required) - The description of the todo, enclosed in quotes if it contains spaces.
-   **Usage**:
    ```sh
    python main.py add "Buy milk"
    ```
-   **Output**:
    -   Success: `Added todo: "Buy milk"`
    -   Error (No description): `Error: A description is required to add a todo.`

### 2. List Todos

Displays all existing todo items.

-   **Command**: `list`
-   **Arguments**: None
-   **Usage**:
    ```sh
    python main.py list
    ```
-   **Output**:
    -   With items:
        ```
        ID | Description  | Status
        ---|--------------|----------
        1  | Buy milk     | Incomplete
        2  | Code feature | Incomplete
        ```
    -   Empty list: `No todos found.`

### 3. Mark a Todo as Complete

Marks an existing todo item as complete.

-   **Command**: `complete`
-   **Argument**: `<id>` (integer, required) - The ID of the todo to mark as complete.
-   **Usage**:
    ```sh
    python main.py complete 1
    ```
-   **Output**:
    -   Success: `Todo 1 marked as complete.`
    -   Error (Not found): `Error: Todo with ID 1 not found.`
    -   Error (Invalid ID): `Error: Invalid ID. Please provide a number.`

### 4. Update a Todo

Updates the description of an existing todo item.

-   **Command**: `update`
-   **Arguments**:
    1.  `<id>` (integer, required) - The ID of the todo to update.
    2.  `<new_description>` (string, required) - The new description.
-   **Usage**:
    ```sh
    python main.py update 1 "Buy almond milk"
    ```
-   **Output**:
    -   Success: `Todo 1 updated.`
    -   Error (Not found): `Error: Todo with ID 1 not found.`
    -   Error (Invalid input): `Error: Please provide an ID and a new description.`

### 5. Delete a Todo

Removes a todo item from the list.

-   **Command**: `delete`
-   **Argument**: `<id>` (integer, required) - The ID of the todo to delete.
-   **Usage**:
    ```sh
    python main.py delete 2
    ```
-   **Output**:
    -   Success: `Todo 2 deleted.`
    -   Error (Not found): `Error: Todo with ID 2 not found.`
    -   Error (Invalid ID): `Error: Invalid ID. Please provide a number.`