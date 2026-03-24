"""
Views for the todos app.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.utils import timezone
from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """
    Form for creating and updating Task instances.
    """
    class Meta:
        """
        Meta configuration for TaskForm.
        """
        model = Task
        fields = ['title', 'description', 'due_date', 'completed']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }


def register(request):
    """
    Handle user registration.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def task_list(request):
    """
    Display a list of tasks belonging to the current user.
    """
    tasks = Task.objects.filter(user=request.user).order_by('due_date')
    today = timezone.now().date()

    filter_type = request.GET.get('filter')
    if filter_type == 'today':
        tasks = tasks.filter(due_date=today)
        filter_text = "Tasks Due Today"
    else:
        filter_text = "All Tasks"

    return render(request, 'todos/task_list.html', {
        'tasks': tasks,
        'today': today,
        'filter_text': filter_text
    })


@login_required
def task_create(request):
    """
    Create a new task for the current user.
    """
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'todos/task_form.html', {'form': form, 'title': 'Add Task'})


@login_required
def task_update(request, pk):
    """
    Update an existing task.
    """
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todos/task_form.html', {'form': form, 'title': 'Edit Task'})

@login_required
def task_delete(request, pk):
    """
    Delete a specific task.
    """
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'todos/task_confirm_delete.html', {'task': task})

@login_required
def task_toggle_complete(request, pk):
    """
    Toggle the completion status of a task.
    """
    if request.method == 'POST':
        task = get_object_or_404(Task, pk=pk, user=request.user)
        task.completed = not task.completed
        task.save()
    return redirect('task_list')
