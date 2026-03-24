"""
Management command to send task reminders.
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from todos.models import Task

class Command(BaseCommand):
    """
    Sends morning reminders for tasks due today to stdout.
    """
    help = 'Sends morning reminders for tasks due today'

    def handle(self, *args, **options):
        today = timezone.now().date()
        tasks = Task.objects.filter(due_date=today, completed=False)

        if not tasks:
            self.stdout.write(self.style.SUCCESS("No tasks due today."))
            return

        self.stdout.write(self.style.SUCCESS(f"Found {tasks.count()} tasks due today:"))

        # Group by user to simulate sending individual emails
        user_tasks = {}
        for task in tasks:
            if task.user not in user_tasks:
                user_tasks[task.user] = []
            user_tasks[task.user].append(task)

        for user, usertasks in user_tasks.items():
            self.stdout.write(self.style.WARNING(f"\n--- Reminder for {user.username} ---"))
            for task in usertasks:
                self.stdout.write(f"- [ ] {task.title}")
            self.stdout.write("--------------------------------")
