from django.test import TestCase
from django.contrib.auth.models import User
from .models import Task
from django.utils import timezone
import datetime

class TaskModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.task = Task.objects.create(
            user=self.user,
            title='Test Task',
            due_date=timezone.now().date()
        )

    def test_task_creation(self):
        self.assertEqual(self.task.title, 'Test Task')
        self.assertEqual(self.task.user.username, 'testuser')
        self.assertFalse(self.task.completed)

    def test_due_date(self):
        today = timezone.now().date()
        self.assertEqual(self.task.due_date, today)

class TaskViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.login(username='testuser', password='password')

    def test_task_list_view(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "All Tasks")

    def test_create_task(self):
        response = self.client.post('/create/', {
            'title': 'New Task',
            'due_date': '2023-12-31'
        })
        self.assertEqual(response.status_code, 302) # Redirects after success
        self.assertEqual(Task.objects.count(), 1)
