"""
Command-line interface for the Todo Console Application
"""

from typing import List
try:
    from .task import Task
except ImportError:
    from task import Task


class TodoCLI:
    """
    Command-line interface for the Todo application
    """

    def __init__(self):
        """Initialize the CLI with an empty task list"""
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the list

        Args:
            title (str): Title of the task
            description (str): Optional description of the task

        Returns:
            Task: The newly created task
        """
        task = Task(id=self.next_id, title=title, description=description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks

        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by its ID

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            ValueError: If no task with the given ID exists
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task not found")

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Update a task's details

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            Task: The updated task

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.update(title=title, description=description)
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it didn't exist
        """
        task = self.get_task_by_id(task_id)
        self.tasks.remove(task)
        return True

    def mark_task_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete

        Args:
            task_id (int): ID of the task to mark complete

        Returns:
            Task: The updated task

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.mark_complete()
        return task

    def mark_task_incomplete(self, task_id: int) -> Task:
        """
        Mark a task as incomplete

        Args:
            task_id (int): ID of the task to mark incomplete

        Returns:
            Task: The updated task

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.mark_incomplete()
        return task

    def display_menu(self):
        """Display the main menu options"""
        print("\n=== Todo Console App ===")
        print("1. List tasks")
        print("2. Add task")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task complete")
        print("6. Mark task incomplete")
        print("7. Exit")
        print("========================")

    def run(self):
        """Run the main application loop"""
        print("Welcome to the Todo Console Application!")

        while True:
            self.display_menu()
            try:
                choice = input("Enter your choice (1-7): ").strip()

                if choice == '1':
                    self.handle_list_tasks()
                elif choice == '2':
                    self.handle_add_task()
                elif choice == '3':
                    self.handle_update_task()
                elif choice == '4':
                    self.handle_delete_task()
                elif choice == '5':
                    self.handle_mark_complete()
                elif choice == '6':
                    self.handle_mark_incomplete()
                elif choice == '7':
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1 and 7.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"An error occurred: {e}")

    def handle_list_tasks(self):
        """Handle the list tasks command"""
        tasks = self.list_tasks()
        if not tasks:
            print("\nNo tasks found.")
        else:
            print("\nYour tasks:")
            for task in tasks:
                status = "X" if task.completed else "O"
                print(f"[{status}] [{task.id}] {task.title}")

    def handle_add_task(self):
        """Handle the add task command"""
        title = input("Enter task title: ").strip()
        if not title:
            print("Task title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()
        task = self.add_task(title, description)
        print(f"Task added successfully with ID {task.id}")

    def handle_update_task(self):
        """Handle the update task command"""
        try:
            task_id = int(input("Enter task ID to update: "))
            try:
                task = self.get_task_by_id(task_id)

                new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
                new_desc = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

                # Use None if user didn't provide new value to keep current
                updated_title = new_title if new_title else None
                updated_desc = new_desc if new_desc else None

                # If user just pressed enter, we still want to keep the current value
                if new_title == "":
                    updated_title = None
                if new_desc == "":
                    updated_desc = None

                self.update_task(task_id, title=updated_title, description=updated_desc)
                print(f"Task {task_id} updated successfully")
            except ValueError:
                print("Task not found")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Please enter a valid task ID (number).")
            else:
                print(f"Error: {e}")

    def handle_delete_task(self):
        """Handle the delete task command"""
        try:
            task_id = int(input("Enter task ID to delete: "))
            try:
                self.delete_task(task_id)
                print(f"Task {task_id} deleted successfully")
            except ValueError:
                print("Task not found")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Please enter a valid task ID (number).")
            else:
                print(f"Error: {e}")

    def handle_mark_complete(self):
        """Handle the mark task complete command"""
        try:
            task_id = int(input("Enter task ID to mark complete: "))
            try:
                self.mark_task_complete(task_id)
                print(f"Task {task_id} marked as complete")
            except ValueError:
                print("Task not found")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Please enter a valid task ID (number).")
            else:
                print(f"Error: {e}")

    def handle_mark_incomplete(self):
        """Handle the mark task incomplete command"""
        try:
            task_id = int(input("Enter task ID to mark incomplete: "))
            try:
                self.mark_task_incomplete(task_id)
                print(f"Task {task_id} marked as incomplete")
            except ValueError:
                print("Task not found")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Please enter a valid task ID (number).")
            else:
                print(f"Error: {e}")