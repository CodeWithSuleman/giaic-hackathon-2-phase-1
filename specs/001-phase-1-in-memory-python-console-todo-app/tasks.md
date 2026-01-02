# Tasks: Phase I: In-Memory Python Console Todo App

**Input**: Design documents from `specs/001-phase-1-in-memory-python-console-todo-app/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Paths are relative to the repository root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the basic project structure as defined in `plan.md`.

- [x] T001 Create the source directory `src/`
- [x] T002 [P] Create the `cli` package directory `src/cli/` and `src/cli/__init__.py`
- [x] T003 [P] Create the `core` package directory `src/core/` and `src/core/__init__.py`
- [x] T004 [P] Create the `store` package directory `src/store/` and `src/store/__init__.py`
- [x] T005 Create the main application entrypoint file `src/main.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the core data model and the in-memory store. These are required before any user story can be implemented.

- [x] T006 Define the `Todo` data model in `src/core/model.py` based on `data-model.md`.
- [x] T007 Create the `TodoStore` class skeleton in `src/store/memory.py` to manage the list of todos.

---

## Phase 3: User Stories 1 & 2 - Add & View Todos (Priority: P1) 🎯 MVP

**Goal**: Implement the most critical features: adding a new task and viewing the list of all tasks.
**Independent Test**: Run `python src/main.py add "My first task"` and then `python src/main.py list` to verify the task appears correctly.

### Implementation for User Stories 1 & 2

- [x] T008 [US1] Implement the `add_todo` method in `src/store/memory.py`.
- [x] T009 [US2] Implement the `get_all_todos` method in `src/store/memory.py`.
- [x] T010 [US1] Implement the `add_todo` service function in `src/core/services.py` that interacts with the store.
- [x] T011 [US2] Implement the `get_all_todos` service function in `src/core/services.py`.
- [x] T012 [P] [US1] Implement the `add` command logic in `src/cli/commands.py`.
- [x] T013 [P] [US2] Implement the `list` command logic and table formatting in `src/cli/commands.py`.

**Checkpoint**: User can add and view todos. The core loop is functional but not yet wired in `main.py`.

---

## Phase 4: User Story 3 - Mark a Todo as Complete (Priority: P2)

**Goal**: Allow users to mark a task as complete.
**Independent Test**: Add a task, then run `python src/main.py complete <id>` and `python src/main.py list` to verify the status has changed to 'Complete'.

### Implementation for User Story 3

- [x] T014 [US3] Implement the `update_todo_status` method in `src/store/memory.py`.
- [x] T015 [US3] Implement the `complete_todo` service function in `src/core/services.py`.
- [x] T016 [US3] Implement the `complete` command logic in `src/cli/commands.py`.

---

## Phase 5: User Stories 4 & 5 - Update & Delete Todos (Priority: P3)

**Goal**: Allow users to edit or remove existing tasks.
**Independent Test**: Add a task. Run `python src/main.py update <id> "New description"` and verify the change. Then run `python src/main.py delete <id>` and verify it's gone.

### Implementation for User Stories 4 & 5

- [x] T017 [US4] Implement the `update_todo_description` method in `src/store/memory.py`.
- [x] T018 [US5] Implement the `delete_todo` method in `src/store/memory.py`.
- [x] T019 [US4] Implement the `update_todo` service function in `src/core/services.py`.
- [x] T020 [US5] Implement the `delete_todo` service function in `src/core/services.py`.
- [x] T021 [P] [US4] Implement the `update` command logic in `src/cli/commands.py`.
- [x] T022 [P] [US5] Implement the `delete` command logic in `src/cli/commands.py`.

---

## Phase 6: Polish & Integration

**Purpose**: Wire all components together, handle command-line argument parsing, and manage errors gracefully.

- [x] T023 Implement argument parsing (e.g., using `sys.argv` or `argparse`) in `src/main.py`.
- [x] T024 Integrate the CLI commands from `src/cli/commands.py` with the service functions in `src/main.py`.
- [x] T025 Add error handling for invalid commands and non-existent todo IDs as specified in `contracts/console-api.md`.
- [x] T026 Perform a final manual validation by running through all scenarios described in `quickstart.md`.

---

## Dependencies & Execution Order

- **Setup (Phase 1)** must complete before **Foundational (Phase 2)**.
- **Foundational (Phase 2)** must complete before any user story phases (3, 4, 5).
- **User Story Phases (3, 4, 5)** can technically be done in parallel after Phase 2, but are ordered by priority.
- **Polish & Integration (Phase 6)** must be last, as it depends on all other components.
