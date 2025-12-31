# Todo Console Application

A simple, in-memory todo application with a command-line interface written in Python.

## Features

- Add new tasks with titles and optional descriptions
- List all tasks with their status (complete/incomplete)
- Update task details by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- Menu-driven command-line interface
- Proper error handling with user-friendly messages

## Requirements

- Python 3.8 or higher
- No external dependencies (uses only standard library)

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application using Python:

```bash
python -m src
```

## Usage

The application provides a menu-driven interface with the following options:

1. List tasks - Display all tasks with their status
2. Add task - Create a new task with title and description
3. Update task - Modify an existing task by ID
4. Delete task - Remove a task by ID
5. Mark task complete - Mark a task as completed by ID
6. Mark task incomplete - Mark a completed task as pending by ID
7. Exit - Quit the application

## Project Structure

```
todo-app/
├── src/
│   ├── __main__.py          # Entry point for the application
│   ├── task.py             # Task model definition
│   └── cli.py              # Command-line interface logic
├── tests/
│   ├── test_task.py        # Unit tests for Task model
│   ├── test_cli.py         # Unit tests for CLI functionality
│   └── test_integration.py # Integration tests
├── specs_history/          # Versioned specifications
├── .specify/               # Spec-Kit Plus configuration
└── README.md
```

## Development

To run the tests:

```bash
python -m unittest discover tests/
```

## Error Handling

The application handles various error conditions gracefully:

- Invalid task IDs return "Task not found" message
- Invalid commands return helpful usage information
- Invalid numeric inputs return appropriate error messages

## Architecture

- **Task Model**: Represents a single task with ID, title, description, and completion status
- **CLI Interface**: Handles user input, commands, and output formatting
- **In-Memory Storage**: Tasks are stored in memory during application runtime