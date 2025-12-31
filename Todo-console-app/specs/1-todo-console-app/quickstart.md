# Quickstart Guide: Todo Console App

## Prerequisites
- Python 3.8 or higher
- No external dependencies required (using standard library only)

## Running the Application
1. Navigate to the project directory: `cd Todo-console-app`
2. Run the application: `python -m src`
3. The menu-driven interface will appear with options for all task operations

## Basic Usage
- **Add Task**: Select option 1, enter title and description
- **List Tasks**: Select option 2, view all tasks with status indicators
- **Update Task**: Select option 3, enter task ID and new details
- **Delete Task**: Select option 4, enter task ID to remove
- **Mark Complete**: Select option 5, enter task ID to mark as complete
- **Mark Incomplete**: Select option 6, enter task ID to mark as incomplete
- **Exit**: Select option 7 to quit the application

## Error Handling
- Invalid task IDs will show "Task not found" message
- Invalid numeric inputs will show appropriate error messages
- Empty titles will be rejected when adding tasks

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
└── README.md
```