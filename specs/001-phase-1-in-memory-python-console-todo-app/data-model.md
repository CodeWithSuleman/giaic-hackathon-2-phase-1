# Data Model: Todo Application

**Date**: 2026-01-02
**Feature**: 001-phase-1-in-memory-python-console-todo-app
**Source Spec**: `spec.md`

This document defines the core data entities for the Todo application, as extracted from the feature specification.

## Entity: Todo

Represents a single task or to-do item.

### Fields

| Field         | Type    | Description                   | Constraints / Default |
|---------------|---------|-------------------------------|-----------------------|
| `id`          | Integer | Unique identifier for the todo. | Primary Key, Auto-incrementing |
| `description` | String  | The text content of the task. | Required, Not empty   |
| `completed`   | Boolean | The completion status of the task. | Default: `False`      |

### State Transitions

A `Todo` item can be in one of two states:

1.  **Incomplete** (`completed: False`): The initial state when a todo is created.
2.  **Complete** (`completed: True`): The state after a user explicitly marks the todo as complete.

The state can only transition from Incomplete to Complete. For this phase, a transition from Complete back to Incomplete is not a specified requirement.

### Example

```json
{
  "id": 1,
  "description": "Write the data model for the todo app",
  "completed": false
}
```