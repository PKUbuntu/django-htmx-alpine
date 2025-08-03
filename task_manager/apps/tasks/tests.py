"""
Tests for the tasks application.
"""

from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskModelTest(TestCase):
    """Test cases for the Task model."""
    
    def setUp(self):
        """Set up test data."""
        self.task = Task.objects.create(
            title="Test Task",
            description="This is a test task"
        )
    
    def test_task_creation(self):
        """Test that a task can be created."""
        self.assertEqual(self.task.title, "Test Task")
        self.assertEqual(self.task.description, "This is a test task")
        self.assertFalse(self.task.completed)
        self.assertIsNotNone(self.task.created_at)
    
    def test_task_str_representation(self):
        """Test the string representation of a task."""
        self.assertEqual(str(self.task), "Test Task")


class TaskViewTest(TestCase):
    """Test cases for the Task views."""
    
    def setUp(self):
        """Set up test data."""
        self.task = Task.objects.create(
            title="Test Task",
            description="This is a test task"
        )
    
    def test_task_list_view(self):
        """Test the task list view."""
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Task")
    
    def test_task_create_view_get(self):
        """Test the task create view GET request."""
        response = self.client.get(reverse('task_create'))
        self.assertEqual(response.status_code, 200)
    
    def test_task_create_view_post(self):
        """Test the task create view POST request."""
        response = self.client.post(reverse('task_create'), {
            'title': 'New Task',
            'description': 'This is a new task'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful creation
        self.assertEqual(Task.objects.count(), 2)
        self.assertEqual(Task.objects.last().title, 'New Task')
    
    def test_task_update_view_post(self):
        """Test the task update view POST request."""
        response = self.client.post(reverse('task_update', args=[self.task.id]), {
            'title': 'Updated Task',
            'description': 'This is an updated task'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful update
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, 'Updated Task')
    
    def test_task_delete_view(self):
        """Test the task delete view."""
        response = self.client.post(reverse('task_delete', args=[self.task.id]))
        self.assertEqual(response.status_code, 302)  # Redirect after successful deletion
        self.assertEqual(Task.objects.count(), 0)