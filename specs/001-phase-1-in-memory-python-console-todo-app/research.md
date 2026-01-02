# Research: Python Console Application Architecture

**Date**: 2026-01-02
**Feature**: 001-phase-1-in-memory-python-console-todo-app

## Objective

To determine the best architectural approach for a simple, in-memory Python console-based Todo application, prioritizing simplicity, clarity, and adherence to the project constitution.

## Research Summary

A web search was conducted for "python console application best practices layered architecture". The results consistently recommend a layered architecture to promote separation of concerns, making the application more maintainable, testable, and scalable in the future.

Commonly recommended layers are:
1.  **Presentation/UI Layer**: Handles all user input and output. For this project, this is the console interface.
2.  **Application/Service Layer**: Orchestrates the application's use cases.
3.  **Domain/Business Logic Layer**: Contains the core business rules and entities.
4.  **Data Access/Persistence Layer**: Manages data storage and retrieval.

## Decision & Rationale

For the initial phase of this project, a formal four-layer architecture is considered over-engineering. However, the principles of separation of concerns are critical for future evolution (web, AI, cloud phases).

Therefore, a simplified, three-part structure will be adopted, as initially proposed in the user's prompt. This structure provides a clean separation while remaining lightweight and appropriate for an in-memory application.

### Adopted Structure

-   **`cli/` (Presentation Layer)**: Responsible for command parsing, user prompts, and formatting output to the console. This layer will not contain any business logic.
-   **`core/` (Domain & Application Logic)**: A combined layer that contains the `Todo` data model (the entity) and the business logic for CRUD operations (add, update, delete, complete, view). This keeps the core logic isolated.
-   **`store/` (Data Access Layer)**: Responsible for managing the in-memory collection of `Todo` items. It will provide a simple API for the `core` layer to interact with the data, without exposing the underlying list/dictionary implementation.
-   **`main.py` (Entrypoint)**: A main script to initialize and wire the components together.

This approach directly aligns with the project constitution's principles of **Simplicity first** and **Clear separation of concerns**. It provides a solid foundation for **Incremental evolution** in subsequent phases, where the `store` can be replaced with a database and the `cli` with a web API without altering the `core` logic.