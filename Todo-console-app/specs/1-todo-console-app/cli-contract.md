# CLI Contract: Todo Console App

## Command Interface Specification

### Main Menu Options
1. **List tasks** - Display all tasks with ID, title, description, and status
2. **Add task** - Create a new task with title and optional description
3. **Update task** - Modify existing task by ID
4. **Delete task** - Remove task by ID
5. **Mark task complete** - Set task status to complete by ID
6. **Mark task incomplete** - Set task status to incomplete by ID
7. **Exit** - Quit the application

### Input/Output Specifications

#### Add Task Command
- **Input**: Title (required), Description (optional)
- **Output**: Success message with assigned task ID
- **Error Cases**: Empty title returns error message

#### List Tasks Command
- **Input**: None
- **Output**: All tasks formatted as "[status] ID: Title - Description"
- **Status Indicators**: [O] for pending, [X] for complete

#### Update Task Command
- **Input**: Task ID, new title (optional), new description (optional)
- **Output**: Success message confirming update
- **Error Cases**: Invalid ID returns "Task not found"

#### Delete Task Command
- **Input**: Task ID
- **Output**: Success message confirming deletion
- **Error Cases**: Invalid ID returns "Task not found"

#### Mark Task Command (Complete/Incomplete)
- **Input**: Task ID
- **Output**: Success message confirming status change
- **Error Cases**: Invalid ID returns "Task not found"

### Error Handling Contract
- Invalid numeric inputs return "Please enter a valid task ID (number)"
- Non-existent task IDs return "Task not found"
- Empty inputs where not allowed return appropriate validation messages
- All error messages are user-friendly and actionable

### State Management
- Tasks maintain unique sequential IDs
- Task completion status is preserved
- All data exists only in memory during runtime
- Application maintains continuous loop until user exits