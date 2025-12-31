"""
Unit tests for the CLI interface
"""
import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.cli import TodoCLI
from src.task import Task


class TestTodoCLI(unittest.TestCase):
    """
    Test cases for the TodoCLI class
    """

    def setUp(self):
        """Set up test cases"""
        self.cli = TodoCLI()

    def test_initial_state(self):
        """Test initial state of CLI"""
        self.assertEqual(len(self.cli.tasks), 0)
        self.assertEqual(self.cli.next_id, 1)

    def test_add_task(self):
        """Test adding a task"""
        task = self.cli.add_task("Test Task", "A test task")

        self.assertEqual(len(self.cli.tasks), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "A test task")
        self.assertFalse(task.completed)

        # Check that next_id is incremented
        self.assertEqual(self.cli.next_id, 2)

    def test_list_tasks(self):
        """Test listing tasks"""
        # Add some tasks
        task1 = self.cli.add_task("Task 1", "First task")
        task2 = self.cli.add_task("Task 2", "Second task")

        tasks = self.cli.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0], task1)
        self.assertEqual(tasks[1], task2)

    def test_get_task_by_id(self):
        """Test getting a task by ID"""
        task = self.cli.add_task("Test Task", "A test task")

        found_task = self.cli.get_task_by_id(1)
        self.assertEqual(found_task, task)
        self.assertEqual(found_task.id, 1)

    def test_get_task_by_id_not_found(self):
        """Test getting a task that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.cli.get_task_by_id(999)
        self.assertEqual(str(context.exception), "Task not found")

    def test_update_task(self):
        """Test updating a task"""
        task = self.cli.add_task("Old Title", "Old Description")

        updated_task = self.cli.update_task(1, title="New Title", description="New Description")

        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")

    def test_update_task_partial(self):
        """Test partially updating a task"""
        task = self.cli.add_task("Old Title", "Old Description")

        # Update only title
        updated_task = self.cli.update_task(1, title="New Title")
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "Old Description")  # Should remain unchanged

        # Update only description
        updated_task = self.cli.update_task(1, description="New Description")
        self.assertEqual(updated_task.description, "New Description")
        self.assertEqual(updated_task.title, "New Title")  # Should remain unchanged

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.cli.update_task(999, title="New Title")
        self.assertEqual(str(context.exception), "Task not found")

    def test_delete_task(self):
        """Test deleting a task"""
        task = self.cli.add_task("Test Task", "A test task")
        self.assertEqual(len(self.cli.tasks), 1)

        result = self.cli.delete_task(1)
        self.assertTrue(result)
        self.assertEqual(len(self.cli.tasks), 0)

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.cli.delete_task(999)
        self.assertEqual(str(context.exception), "Task not found")

    def test_mark_task_complete(self):
        """Test marking a task as complete"""
        task = self.cli.add_task("Test Task", "A test task")
        self.assertFalse(task.completed)

        completed_task = self.cli.mark_task_complete(1)
        self.assertTrue(completed_task.completed)

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete"""
        task = self.cli.add_task("Test Task", "A test task")
        task.mark_complete()  # First mark as complete
        self.assertTrue(task.completed)

        incomplete_task = self.cli.mark_task_incomplete(1)
        self.assertFalse(incomplete_task.completed)

    def test_mark_task_complete_not_found(self):
        """Test marking a task complete that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.cli.mark_task_complete(999)
        self.assertEqual(str(context.exception), "Task not found")

    def test_mark_task_incomplete_not_found(self):
        """Test marking a task incomplete that doesn't exist"""
        with self.assertRaises(ValueError) as context:
            self.cli.mark_task_incomplete(999)
        self.assertEqual(str(context.exception), "Task not found")


if __name__ == '__main__':
    unittest.main()