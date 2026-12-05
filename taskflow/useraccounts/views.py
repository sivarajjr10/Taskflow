
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from .forms import RegisterForm
from tasks.models import Task
from subscriptions.models import Subscription


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {'form': form})


@login_required
def dashboard(request):
    subscription, created = Subscription.objects.get_or_create(user=request.user)
    task_count = Task.objects.filter(user=request.user).count()

    return render(request, 'dashboard.html', {
        'subscription': subscription,
        'task_count': task_count,
        'is_premium': subscription.is_premium_active(),
    })


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')

from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def admin_dashboard(request):
    total_users = User.objects.count()
    total_tasks = Task.objects.count()
    total_subscriptions = Subscription.objects.count()

    return render(request, 'admin_dashboard.html', {
        'total_users': total_users,
        'total_tasks': total_tasks,
        'total_subscriptions': total_subscriptions,
    })
