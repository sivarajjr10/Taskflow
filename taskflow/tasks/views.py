
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Task
from .forms import TaskForm
from subscriptions.models import Subscription


@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks
    })


@login_required
def create_task(request):

    subscription, created = Subscription.objects.get_or_create(
        user=request.user
    )

    task_count = Task.objects.filter(user=request.user).count()

    if not subscription.is_premium_active() and task_count >= 5:
        messages.warning(
            request,
            'You have reached the Free Plan limit of 5 tasks.'
        )
        return redirect('subscription')

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            messages.success(request, 'Task saved successfully!')
            return redirect('task_list')

        else:
            print("FORM ERRORS:", form.errors)

    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'title': 'Create Task'
    })


@login_required
def edit_task(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'title': 'Edit Task'
    })


@login_required
def delete_task(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')

    return redirect('task_list')
