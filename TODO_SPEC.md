# Todo App Specification

## Project: Phase I In-Memory Python Console Todo App

### Overview
A simple, lightweight todo application that runs in the console with in-memory storage, designed to manage tasks efficiently without persistence.

### Architecture Plan

#### Components:
- **Entry point**: main.py (CLI loop and command routing)
- **Domain model**: Todo (id, title, completed)
- **In-memory store**: List-based repository
- **Services**: TodoService (business logic)
- **CLI layer**: Input parsing and output rendering
- **Utils**: Validation and error handling

### Implementation Requirements

#### 1. Define Todo data model
- Fields: id (int), title (str), completed (bool), created_at (datetime)
- Include string representation with status indicator

#### 2. Implement in-memory repository
- Store todos in a list
- Support add, get all, get by ID, update, delete operations
- Auto-increment ID assignment

#### 3. Implement core operations
- Add: Create new todo with title
- View: List all todos
- Update: Modify todo title
- Delete: Remove todo by ID
- Complete: Mark todo as completed
- Uncomplete: Mark todo as not completed
- Clear completed: Remove all completed todos

#### 4. Build CLI command loop
- Support continuous command input
- Command routing for all operations
- Graceful exit handling

#### 5. Add input validation and user feedback
- Validate todo titles (non-empty, length limits)
- Validate numeric IDs
- Provide clear error messages
- Sanitize user input

#### 6. Final manual test via console
- Test all functionality manually
- Verify proper error handling

### Constraints
- No persistence or external dependencies
- Pure Python 3.13+, managed with UV
- Single-user, deterministic flow
- T for LHC, Civil, Sessions (as mentioned in original spec)
- No external dependencies

### Commands Specification
- `add <title>` - Add a new todo
- `list` - List all todos
- `complete <id>` - Mark a todo as completed
- `uncomplete <id>` - Mark a todo as not completed
- `delete <id>` - Delete a todo
- `clear` - Clear completed todos
- `help` - Show help message
- `quit/exit/q` - Exit the application

### Technical Details
- Uses dataclasses for Todo model
- In-memory storage with Python lists
- Modular architecture with separate files for each component
- Proper error handling throughout
- Input sanitization and validation