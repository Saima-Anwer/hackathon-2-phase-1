# In-Memory Python Console Todo App

A simple, lightweight todo application that runs in the console with in-memory storage.

## Architecture

- **Entry point**: `main.py` (CLI loop and command routing)
- **Source structure**: `src/` directory with subdirectories:
  - **Models**: `src/models/` - Contains data models like `todo.py`
  - **Services**: `src/services/` - Contains business logic like `service.py`
  - **CLI**: `src/cli/` - Contains command-line interface like `main.py`
  - **Lib**: `src/lib/` - Contains utilities and repositories like `repository.py` and `utils.py`
- **Domain model**: `Todo` (id, title, completed)
- **In-memory store**: List-based repository
- **Services**: `TodoService` (business logic)
- **CLI layer**: Input parsing and output rendering
- **Utils**: Validation and error handling

## Features

- Add new todos
- List all todos
- Mark todos as completed/uncompleted
- Delete specific todos
- Clear completed todos
- Input validation and error handling

## Commands

- `add <title>` - Add a new todo
- `list` - List all todos
- `complete <id>` - Mark a todo as completed
- `uncomplete <id>` - Mark a todo as not completed
- `delete <id>` - Delete a todo
- `clear` - Clear completed todos
- `help` - Show help message
- `quit/exit/q` - Exit the application

## Constraints

- No persistence or external dependencies
- Pure Python 3.13+
- Single-user, deterministic flow
- In-memory storage only

## Running the Application

```bash
python main.py
```

## Running Tests

```bash
python test_app.py
```