# Implementation Tasks: Phase 1 In-Memory Todo CLI Application

**Feature**: 001-todo-cli-app
**Generated from**: plan.md, spec.md
**Date**: 2026-01-07

## Phase 1: Setup

Initialize project structure and environment for the todo CLI application.

- [X] T001 Create project directory structure with src/ folder
- [X] T002 Initialize Python project with uv and create pyproject.toml
- [X] T003 Create main application directory structure (models/, engine/, interface/)
- [X] T004 Set up .gitignore for Python project
- [X] T005 Create README.md with project overview

## Phase 2: Foundational Components

Create the core components that all user stories depend on.

- [X] T010 [P] Create Task data model in src/models.py with id, title, description, status fields
- [X] T011 Create TaskStore class in src/engine.py for in-memory storage
- [X] T012 Implement global ID counter in src/engine.py for unique task IDs
- [X] T013 Create base application class in src/main.py with initialization logic
- [X] T014 Create error handling utilities in src/utils.py for graceful input handling

## Phase 3: User Story 1 - Add Task (Priority: P1)

As a user, I want to add tasks to my todo list so that I can keep track of what I need to do.

**Goal**: Implement the ability to add tasks with a unique ID, title, and description.

**Independent Test Criteria**: Can be fully tested by adding a task with a title and description and verifying it appears in the task list.

- [X] T020 [P] [US1] Implement add_task method in src/engine.py TaskStore class
- [X] T021 [P] [US1] Create add_task function in src/engine.py that validates inputs and adds to storage
- [X] T022 [US1] Implement add task CLI command in src/interface.py with user prompts
- [X] T023 [US1] Add "Add Task" option to main menu in src/interface.py
- [X] T024 [US1] Test adding a task with title and description to verify it appears in storage
- [X] T025 [US1] Test adding a task with only a title (empty description) works correctly
- [X] T026 [US1] Test error handling when user provides invalid input during task creation

## Phase 4: User Story 2 - View Tasks (Priority: P1)

As a user, I want to view all my tasks in a formatted list so that I can see what I need to do and track my progress.

**Goal**: Implement the ability to display all tasks in a formatted list with status indicators.

**Independent Test Criteria**: Can be fully tested by viewing the task list after adding one or more tasks and verifying they are displayed correctly with their status indicators.

- [X] T030 [P] [US2] Implement get_all_tasks method in src/engine.py TaskStore class
- [X] T031 [P] [US2] Create view_tasks function in src/engine.py that returns formatted task list
- [X] T032 [US2] Implement view tasks CLI command in src/interface.py with formatted display
- [X] T033 [US2] Add "View Tasks" option to main menu in src/interface.py
- [X] T034 [US2] Test viewing tasks when task list is empty (shows appropriate message)
- [X] T035 [US2] Test viewing tasks when multiple tasks exist (displays with [ ] or [X] status)
- [X] T036 [US2] Test viewing tasks with different status values (pending vs completed)

## Phase 5: User Story 3 - Toggle Task Status (Priority: P2)

As a user, I want to mark tasks as completed or pending so that I can track my progress.

**Goal**: Implement the ability to toggle task status between pending and completed.

**Independent Test Criteria**: Can be fully tested by toggling the status of a task and verifying that the status changes correctly.

- [X] T040 [P] [US3] Implement toggle_task_status method in src/engine.py TaskStore class
- [X] T041 [P] [US3] Create toggle_task_status function in src/engine.py that validates ID and toggles status
- [X] T042 [US3] Implement toggle task CLI command in src/interface.py with user prompts for task ID
- [X] T043 [US3] Add "Toggle Task Status" option to main menu in src/interface.py
- [X] T044 [US3] Test toggling status of a pending task (changes to completed)
- [X] T045 [US3] Test toggling status of a completed task (changes to pending)
- [X] T046 [US3] Test error handling when toggling status of non-existent task ID

## Phase 6: User Story 4 - Update Task (Priority: P2)

As a user, I want to update the title and/or description of an existing task so that I can modify task details as needed.

**Goal**: Implement the ability to update task title and/or description using task ID.

**Independent Test Criteria**: Can be fully tested by updating a task's title and/or description and verifying the changes are reflected in the task list.

- [X] T050 [P] [US4] Implement update_task method in src/engine.py TaskStore class
- [X] T051 [P] [US4] Create update_task function in src/engine.py that validates ID and updates fields
- [X] T052 [US4] Implement update task CLI command in src/interface.py with user prompts for ID and new values
- [X] T053 [US4] Add "Update Task" option to main menu in src/interface.py
- [X] T054 [US4] Test updating task title while keeping description unchanged
- [X] T055 [US4] Test updating task description while keeping title unchanged
- [X] T056 [US4] Test updating both title and description of a task
- [X] T057 [US4] Test error handling when updating non-existent task ID

## Phase 7: User Story 5 - Delete Task (Priority: P2)

As a user, I want to remove tasks from my list so that I can clean up completed or unwanted tasks.

**Goal**: Implement the ability to delete tasks using their ID.

**Independent Test Criteria**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

- [X] T060 [P] [US5] Implement delete_task method in src/engine.py TaskStore class
- [X] T061 [P] [US5] Create delete_task function in src/engine.py that validates ID and removes task
- [X] T062 [US5] Implement delete task CLI command in src/interface.py with user prompts for task ID
- [X] T063 [US5] Add "Delete Task" option to main menu in src/interface.py
- [X] T064 [US5] Test deleting an existing task (removed from storage)
- [X] T065 [US5] Test deleting a non-existent task (shows error without crashing)
- [X] T066 [US5] Test deleting all tasks one by one (empty list handling)

## Phase 8: Polish & Cross-Cutting Concerns

Finalize the application with error handling, input validation, and user experience improvements.

- [X] T070 Implement comprehensive input validation across all CLI functions in src/interface.py
- [X] T071 Add try-except blocks to all user input handling to prevent application crashes
- [X] T072 Create consistent error messaging across all operations
- [X] T073 Implement graceful handling of non-numeric IDs when numeric input expected
- [X] T074 Add documentation strings to all functions in all modules
- [X] T075 Ensure all code follows PEP 8 standards
- [X] T076 Test edge cases: empty titles, very long text inputs, invalid IDs
- [X] T077 Create main application loop in src/main.py that runs the CLI interface
- [X] T078 Test complete workflow: add, view, update, toggle, delete tasks
- [X] T079 Verify all functional requirements (FR-001 through FR-009) are met

## Dependencies

- User Story 1 (Add Task) and User Story 2 (View Tasks) are foundational and should be completed before other stories
- User Story 3 (Toggle), User Story 4 (Update), and User Story 5 (Delete) depend on the foundational components

## Parallel Execution Opportunities

- T010 and T011 can run in parallel (different files: models.py vs engine.py)
- T020 and T021 can run in parallel (different functions in engine.py)
- T030 and T031 can run in parallel (different functions in engine.py)
- User Stories 3, 4, and 5 can be developed in parallel once foundational components exist

## Implementation Strategy

1. **MVP Scope**: Complete Phase 1, 2, 3, and 4 (Add Task and View Tasks) to have a minimally viable application
2. **Incremental Delivery**: Each user story provides value independently and can be tested separately
3. **Quality First**: Implement error handling and validation throughout development, not as an afterthought