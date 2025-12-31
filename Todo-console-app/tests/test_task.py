"""
Unit tests for the Task model
"""
import unittest
from datetime import datetime
from src.task import Task


class TestTask(unittest.TestCase):
    """
    Test cases for the Task model
    """

    def setUp(self):
        """Set up test cases"""
        self.task = Task(id=1, title="Test Task", description="A test task", completed=False)

    def test_task_initialization(self):
        """Test that a task is initialized correctly"""
        self.assertEqual(self.task.id, 1)
        self.assertEqual(self.task.title, "Test Task")
        self.assertEqual(self.task.description, "A test task")
        self.assertFalse(self.task.completed)
        self.assertIsInstance(self.task.created_at, datetime)
        self.assertIsInstance(self.task.updated_at, datetime)

    def test_mark_complete(self):
        """Test marking a task as complete"""
        self.task.mark_complete()
        self.assertTrue(self.task.completed)

    def test_mark_incomplete(self):
        """Test marking a completed task as incomplete"""
        self.task.mark_complete()  # First mark as complete
        self.task.mark_incomplete()  # Then mark as incomplete
        self.assertFalse(self.task.completed)

    def test_update_task(self):
        """Test updating task details"""
        new_title = "Updated Task"
        new_description = "Updated description"
        self.task.update(title=new_title, description=new_description)

        self.assertEqual(self.task.title, new_title)
        self.assertEqual(self.task.description, new_description)

    def test_update_task_partial(self):
        """Test updating only title or description"""
        # Update only title
        self.task.update(title="New Title")
        self.assertEqual(self.task.title, "New Title")
        self.assertEqual(self.task.description, "A test task")  # Should remain unchanged

        # Update only description
        self.task.update(description="New Description")
        self.assertEqual(self.task.description, "New Description")
        self.assertEqual(self.task.title, "New Title")  # Should remain unchanged

    def test_str_representation(self):
        """Test string representation of task"""
        # Test incomplete task
        task_str = str(self.task)
        self.assertEqual(task_str, "[O] 1: Test Task")

        # Test completed task
        self.task.mark_complete()
        task_str = str(self.task)
        self.assertEqual(task_str, "[X] 1: Test Task")

    def test_detailed_str_representation(self):
        """Test detailed string representation of task"""
        detailed_str = self.task.detailed_str()
        self.assertIn("ID: 1", detailed_str)
        self.assertIn("Title: Test Task", detailed_str)
        self.assertIn("Description: A test task", detailed_str)
        self.assertIn("Status: Pending", detailed_str)

        # Mark complete and check status
        self.task.mark_complete()
        detailed_str = self.task.detailed_str()
        self.assertIn("Status: Completed", detailed_str)


if __name__ == '__main__':
    unittest.main()