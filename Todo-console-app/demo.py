"""
Simple test script to demonstrate the Todo Console Application functionality
"""

from src.cli import TodoCLI

def demo():
    """Demonstrate the functionality of the Todo Console Application"""
    print("=== Todo Console Application Demo ===\n")

    # Create a CLI instance
    cli = TodoCLI()

    # Add some tasks
    print("1. Adding tasks:")
    task1 = cli.add_task("Complete project", "Finish the todo console app project")
    print(f"   Added: {task1}")

    task2 = cli.add_task("Write tests", "Create unit tests for all functionality")
    print(f"   Added: {task2}")

    task3 = cli.add_task("Document code", "Write documentation for the project")
    print(f"   Added: {task3}")

    print()

    # List tasks
    print("2. Listing all tasks:")
    tasks = cli.list_tasks()
    for task in tasks:
        status = "[Complete]" if task.completed else "[Pending]"
        print(f"   {status} [{task.id}] {task.title}")
    print()

    # Update a task
    print("3. Updating a task:")
    updated_task = cli.update_task(2, title="Write comprehensive tests", description="Create unit and integration tests")
    print(f"   Updated task 2: {updated_task.title}")
    print()

    # Mark a task as complete
    print("4. Marking a task as complete:")
    completed_task = cli.mark_task_complete(1)
    print(f"   Marked task 1 as complete: [{completed_task.id}] {completed_task.title}")
    print()

    # List tasks again to see changes
    print("5. Listing all tasks after updates:")
    tasks = cli.list_tasks()
    for task in tasks:
        status = "[Complete]" if task.completed else "[Pending]"
        print(f"   {status} [{task.id}] {task.title}")
    print()

    # Delete a task
    print("6. Deleting a task:")
    cli.delete_task(3)
    print("   Deleted task 3")
    print()

    # Final list
    print("7. Final list of tasks:")
    tasks = cli.list_tasks()
    if not tasks:
        print("   No tasks remaining")
    else:
        for task in tasks:
            status = "[Complete]" if task.completed else "[Pending]"
            print(f"   {status} [{task.id}] {task.title}")

    print("\n=== Demo completed ===")

if __name__ == "__main__":
    demo()  