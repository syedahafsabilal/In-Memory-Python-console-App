# Data Model: Todo Console App

## Entity: Task
- **ID**: Integer, unique identifier, auto-incrementing from 1
- **Title**: String, required, non-empty validation
- **Description**: String, optional, can be empty
- **Completed**: Boolean, default false
- **CreatedAt**: DateTime, timestamp when task was created
- **UpdatedAt**: DateTime, timestamp when task was last modified

## Entity: TaskList
- **Tasks**: Collection of Task objects stored in memory
- **NextID**: Integer, tracks the next available ID for new tasks

## Validation Rules
- Task title must not be empty or whitespace-only
- Task ID must be unique within the TaskList
- Task ID must exist when performing update/delete operations

## State Transitions
- Task starts with Completed = false
- Task.Completed can transition from false to true (mark complete)
- Task.Completed can transition from true to false (mark incomplete)