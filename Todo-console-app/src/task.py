"""
Task model for the Todo Console Application
"""

from datetime import datetime
from typing import Optional


class Task:
    """
    Represents a single task in the todo application
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new task

        Args:
            id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Optional description of the task
            completed (bool): Whether the task is completed or not
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def mark_complete(self):
        """Mark the task as complete"""
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self):
        """Mark the task as incomplete"""
        self.completed = False
        self.updated_at = datetime.now()

    def update(self, title: Optional[str] = None, description: Optional[str] = None):
        """
        Update task details

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        self.updated_at = datetime.now()

    def __str__(self) -> str:
        """
        String representation of the task
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title}"

    def detailed_str(self) -> str:
        """
        Detailed string representation of the task
        """
        status = "Completed" if self.completed else "Pending"
        return f"ID: {self.id}\nTitle: {self.title}\nDescription: {self.description}\nStatus: {status}\nCreated: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}\nUpdated: {self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"