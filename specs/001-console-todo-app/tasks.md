---

description: "Task list template for feature implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are OPTIONAL - not required by feature specification. Only include if explicitly requested.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with src/ and tests/ directories
- [x] T003 [P] Create __init__.py files for all packages (src, src/models, src/storage, src/services, src/cli, tests, tests/unit)

**Checkpoint**: Setup complete - Moving to Foundational phase

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create exception hierarchy in src/exceptions.py (TodoError, ValidationError, NotFoundError)
- [x] T005 [P] Create Task entity in src/models/task.py with id, description, completed attributes
- [x] T006 [P] Create TaskStore in src/storage/task_store.py with dict-based storage
- [x] T007 Create TodoService in src/services/todo_service.py with validation logic
- [x] T008 [P] Create CLI base using cmd.Cmd in src/cli/commands.py
- [x] T009 Create display formatter in src/cli/display.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks and view all tasks in the list

**Independent Test**: Create multiple tasks and verify they all appear in task list. Can run application, execute `add` commands, execute `list` command, and see all tasks displayed.

### Implementation for User Story 1

- [x] T010 [P] [US1] Implement add_task method in TodoService in src/services/todo_service.py
- [x] T011 [P] [US1] Implement list_tasks method in TodoService in src/services/todo_service.py
- [x] T012 [P] [US1] Implement add command in CLI src/cli/commands.py with argument parsing
- [x] T013 [P] [US1] Implement list command in CLI src/cli/commands.py
- [x] T014 [P] [US1] Implement task list display in src/cli/display.py
- [x] T015 [P] [US1] Implement success messages in src/cli/display.py
- [x] T016 [US1] Implement error handling for empty descriptions in TodoService
- [x] T017 [US1] Integrate add/list commands with service layer
- [x] T018 [US1] Create main entry point in src/main.py with welcome message

**Checkpoint**: At this point, users can add tasks and view the task list - MVP is complete and testable

---

## Phase 4: User Story 2 - Update Task Information (Priority: P2)

**Goal**: Users can modify task descriptions after adding them

**Independent Test**: Create a task, update its description, and verify the change appears in the list.

### Implementation for User Story 2

- [x] T019 [P] [US2] Implement update_task method in TodoService in src/services/todo_service.py
- [x] T020 [P] [US2] Implement update command in CLI src/cli/commands.py with ID and description parsing
- [x] T021 [P] [US2] Implement update success message in src/cli/display.py
- [x] T022 [US2] Implement error handling for invalid task IDs in update operation
- [x] T023 [US2] Integrate update command with service layer

**Checkpoint**: At this point, users can add, view, and update tasks independently

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Users can remove tasks from the list when no longer needed

**Independent Test**: Create tasks, delete one, and verify it no longer appears while others remain.

### Implementation for User Story 3

- [x] T024 [P] [US3] Implement delete_task method in TodoService in src/services/todo_service.py
- [x] T025 [P] [US3] Implement delete command in CLI src/cli/commands.py with ID parsing
- [x] T026 [P] [US3] Implement delete success message in src/cli/display.py
- [x] T027 [US3] Implement error handling for invalid task IDs in delete operation
- [x] T028 [US3] Integrate delete command with service layer

**Checkpoint**: At this point, users can add, view, update, and delete tasks

---

## Phase 6: User Story 4 - Mark Tasks Complete (Priority: P4)

**Goal**: Users can mark tasks as complete with visual feedback in the task list

**Independent Test**: Create tasks, mark some as complete, and verify they show [X] in the list while incomplete tasks show [ ].

### Implementation for User Story 4

- [x] T029 [P] [US4] Implement complete_task method in TodoService in src/services/todo_service.py
- [x] T030 [P] [US4] Implement complete command in CLI src/cli/commands.py with ID parsing
- [x] T031 [P] [US4] Implement visual distinction for completed tasks in src/cli/display.py ([X] vs [ ])
- [x] T032 [P] [US4] Implement complete success message in src/cli/display.py
- [x] T033 [US4] Implement error handling for invalid task IDs in complete operation
- [x] T034 [US4] Integrate complete command with service layer

**Checkpoint**: At this point, all 4 user stories are independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T035 [P] Implement help command in CLI src/cli/commands.py with command descriptions
- [x] T036 [P] Implement exit command in CLI src/cli/commands.py with farewell message
- [x] T037 [P] Implement error message formatting in src/cli/display.py (✗ Error: prefix)
- [x] T038 [P] Add docstrings to all public classes and methods
- [x] T039 Validate all operations complete in under 1 second
- [x] T040 Validate empty list display shows appropriate message
- [x] T041 Update README.md with quickstart instructions
- [x] T042 Verify all success criteria from spec are met

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Methods before commands
- Commands before integration
- Integration before validation
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All display methods for a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all methods for User Story 1 together:
Task: "Implement add_task method in TodoService in src/services/todo_service.py"
Task: "Implement list_tasks method in TodoService in src/services/todo_service.py"

# Launch all display methods together:
Task: "Implement task list display in src/cli/display.py"
Task: "Implement success messages in src/cli/display.py"

# Launch all CLI command methods together:
Task: "Implement add command in CLI src/cli/commands.py"
Task: "Implement list command in CLI src/cli/commands.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

**MVP Validation**:
```
python -m src.main
# Welcome message appears
todo> add Buy groceries
# ✓ Task added: "Buy groceries"
todo> add Call mom
# ✓ Task added: "Call mom"
todo> list
# Todo List (2 tasks):
#   1. [ ] Buy groceries
#   2. [ ] Call mom
todo> exit
# Goodbye!
```

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Polish → Final release
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Tests are optional - not required by specification
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Task Count Summary

- **Phase 1 (Setup)**: 3 tasks
- **Phase 2 (Foundational)**: 6 tasks
- **Phase 3 (User Story 1)**: 9 tasks
- **Phase 4 (User Story 2)**: 5 tasks
- **Phase 5 (User Story 3)**: 5 tasks
- **Phase 6 (User Story 4)**: 6 tasks
- **Phase 7 (Polish)**: 8 tasks
- **TOTAL**: 42 tasks

**MVP (Phase 1-3)**: 18 tasks for full add/view functionality
**Increment per Story**: 5-9 tasks per additional user story
