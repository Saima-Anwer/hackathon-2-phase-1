---

description: "Task list for implementing the in-memory console todo app"
---

# Tasks: Todo App

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Project structure**: Files are organized in src/ directory with subdirectories for models, services, cli, and lib
- **Models**: src/models/ - Contains data models like todo.py
- **Services**: src/services/ - Contains business logic like service.py
- **CLI**: src/cli/ - Contains command-line interface like main.py
- **Lib**: src/lib/ - Contains utilities and repositories like repository.py and utils.py
- Paths shown below refer to the new src structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python project with proper imports and dependencies
- [ ] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Create Todo data model in todo.py with id, title, completed, created_at fields
- [X] T005 [P] Implement in-memory repository in repository.py with add, get_all, get_by_id, update, delete operations
- [X] T006 [P] Create utility functions in utils.py for validation and input sanitization
- [X] T007 Implement TodoService in service.py with business logic layer
- [X] T008 Create main CLI class in main.py with command routing structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todos (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new todo items with titles

**Independent Test**: User can run the app, enter 'add Buy groceries', and see the new todo in the list with an ID

### Implementation for User Story 1

- [X] T009 [P] [US1] Implement add method in TodoRepository to store new todos with auto-incrementing IDs in repository.py
- [X] T010 [US1] Implement add_todo method in TodoService with validation in service.py
- [X] T011 [US1] Implement add_todo method in TodoCLI to handle 'add' command in main.py
- [X] T012 [US1] Add input validation for todo titles in utils.py
- [X] T013 [US1] Add error handling for empty or invalid titles in service.py and main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List Todos (Priority: P2)

**Goal**: Allow users to view all todos with their completion status

**Independent Test**: User can run the app, add a few todos, then enter 'list' command and see all todos with status indicators

### Implementation for User Story 2

- [X] T014 [P] [US2] Implement get_all method in TodoRepository to return all todos in repository.py
- [X] T015 [US2] Implement list_todos method in TodoService in service.py
- [X] T016 [US2] Implement list_todos method in TodoCLI to handle 'list' command in main.py
- [X] T017 [US2] Implement string representation for Todo with status indicator in todo.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Complete/Uncomplete Todos (Priority: P3)

**Goal**: Allow users to mark todos as completed or uncompleted

**Independent Test**: User can run the app, add a todo, then enter 'complete 1' and see the status change, then 'uncomplete 1' to revert

### Implementation for User Story 3

- [X] T018 [P] [US3] Implement complete and update methods in TodoRepository in repository.py
- [X] T019 [US3] Implement complete_todo and uncomplete_todo methods in TodoService in service.py
- [X] T020 [US3] Implement complete_todo and uncomplete_todo methods in TodoCLI to handle respective commands in main.py
- [X] T021 [US3] Add validation for valid todo IDs in service.py and main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Allow users to delete specific todos by ID

**Independent Test**: User can run the app, add a few todos, then enter 'delete 1' and see that todo removed from the list

### Implementation for User Story 4

- [X] T022 [P] [US4] Implement delete method in TodoRepository in repository.py
- [X] T023 [US4] Implement delete_todo method in TodoService in service.py
- [X] T024 [US4] Implement delete_todo method in TodoCLI to handle 'delete' command in main.py
- [X] T025 [US4] Add error handling for non-existent todo IDs in service.py and main.py

---

## Phase 7: User Story 5 - Clear Completed Todos (Priority: P5)

**Goal**: Allow users to remove all completed todos at once

**Independent Test**: User can run the app, add and complete a few todos, then enter 'clear' and see completed todos removed

### Implementation for User Story 5

- [X] T026 [P] [US5] Implement clear_completed method in TodoRepository in repository.py
- [X] T027 [US5] Implement clear_completed_todos method in TodoService in service.py
- [X] T028 [US5] Implement clear_completed method in TodoCLI to handle 'clear' command in main.py

---

## Phase 8: User Story 6 - Input Validation & Error Handling (Priority: P6)

**Goal**: Ensure all user inputs are validated and errors are handled gracefully

**Independent Test**: User can enter invalid commands or data and receive appropriate error messages instead of crashes

### Implementation for User Story 6

- [X] T029 [P] [US6] Enhance validation functions in utils.py for titles and IDs
- [X] T030 [US6] Add comprehensive error handling in TodoService methods in service.py
- [X] T031 [US6] Add comprehensive error handling in TodoCLI command handlers in main.py
- [X] T032 [US6] Implement input sanitization for all user inputs in main.py

---

## Phase 9: User Story 7 - Help & Quit Functionality (Priority: P7)

**Goal**: Provide help information and clean exit functionality

**Independent Test**: User can enter 'help' to see available commands and 'quit' to exit the application cleanly

### Implementation for User Story 7

- [X] T033 [P] [US7] Implement show_help method in TodoCLI to display command information in main.py
- [X] T034 [US7] Implement quit method in TodoCLI to handle exit commands in main.py
- [X] T035 [P] [US7] Add command routing for help and quit/exit/q commands in main.py
- [X] T036 [US7] Add welcome message and initial help text in main.py

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T037 [P] Documentation updates in README.md
- [X] T038 Code cleanup and refactoring
- [X] T039 Performance optimization across all components
- [X] T040 [P] Additional unit tests in test_app.py
- [X] T041 Security hardening
- [X] T042 Run quickstart validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 6 (P6)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 7 (P7)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI layer
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Implement add method in TodoRepository to store new todos with auto-incrementing IDs in repository.py"
Task: "Implement add_todo method in TodoService with validation in service.py"
Task: "Implement add_todo method in TodoCLI to handle 'add' command in main.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1-2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Todos)
4. Complete Phase 4: User Story 2 (List Todos)
5. **STOP and VALIDATE**: Test User Stories 1-2 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Add User Story 6 → Test independently → Deploy/Demo
8. Add User Story 7 → Test independently → Deploy/Demo
9. Each story adds value without breaking previous stories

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

## Constitution Alignment

Each task should align with the End-to-End Todo Application Constitution principles:

- **Correctness First**: Ensure all business logic is deterministic and testable
- **Incremental Evolution**: Each phase builds cleanly on the previous one
- **Simplicity Before Optimization**: Start with minimal viable implementation
- **Clear Separation of Concerns**: Maintain distinct boundaries between layers
- **Observability and Debuggability**: Implement comprehensive monitoring
- **Security and Reliability by Default**: Build security into the system from the ground up
- **Infrastructure as Code Mindset**: Manage infrastructure through version-controlled code

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence