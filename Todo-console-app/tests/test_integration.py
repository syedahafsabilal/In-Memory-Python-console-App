"""
Integration tests for the Todo Console Application
"""
import unittest
from src.cli import TodoCLI


class TestIntegration(unittest.TestCase):
    """
    Integration tests for the Todo application
    """

    def setUp(self):
        """Set up test cases"""
        self.cli = TodoCLI()

    def test_full_workflow(self):
        """Test a full workflow of adding, listing, updating, and deleting tasks"""
        # Add tasks
        task1 = self.cli.add_task("Task 1", "First task")
        task2 = self.cli.add_task("Task 2", "Second task")

        # Verify tasks were added
        tasks = self.cli.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

        # Update a task
        updated_task = self.cli.update_task(1, title="Updated Task 1", description="Updated description")
        self.assertEqual(updated_task.title, "Updated Task 1")
        self.assertEqual(updated_task.description, "Updated description")

        # Mark a task as complete
        completed_task = self.cli.mark_task_complete(2)
        self.assertTrue(completed_task.completed)

        # Delete a task
        result = self.cli.delete_task(1)
        self.assertTrue(result)

        # Verify only one task remains
        tasks = self.cli.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 2)

    def test_error_handling_workflow(self):
        """Test error handling in the workflow"""
        # Try to get a non-existent task
        with self.assertRaises(ValueError) as context:
            self.cli.get_task_by_id(999)
        self.assertEqual(str(context.exception), "Task not found")

        # Try to update a non-existent task
        with self.assertRaises(ValueError) as context:
            self.cli.update_task(999, title="New Title")
        self.assertEqual(str(context.exception), "Task not found")

        # Try to delete a non-existent task
        with self.assertRaises(ValueError) as context:
            self.cli.delete_task(999)
        self.assertEqual(str(context.exception), "Task not found")

        # Try to mark a non-existent task as complete
        with self.assertRaises(ValueError) as context:
            self.cli.mark_task_complete(999)
        self.assertEqual(str(context.exception), "Task not found")


if __name__ == '__main__':
    unittest.main()