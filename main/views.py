# main/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import CalendarTask, Task, Event, Milestone, Reminder
from .forms import SignUpForm
from django.shortcuts import redirect
import calendar
import datetime
import json
from django.urls import reverse
from django.shortcuts import get_object_or_404, redirect
from .models import CalendarTask  # or CalendarTask if you renamed it
# -----------------------------
# Home
# -----------------------------
@login_required
def home_view(request):
    return render(request, "main/home.html")
# -----------------------------
# Signup
# -----------------------------
def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "main/signup.html", {"form": form})


# -----------------------------
# Custom Login
# -----------------------------
class CustomLoginView(LoginView):
    template_name = "main/login.html"

    def get_success_url(self):
        return redirect("home").url

def login_redirect(request):
    if request.user.is_authenticated:
        return redirect("home")
    return redirect("login")
# -----------------------------
# Tasks
# -----------------------------
@login_required
def tasks_view(request):
    if request.method == "POST":
        title = request.POST.get("task")
        if title:
            Task.objects.create(user=request.user, title=title)
        return redirect("tasks")

    all_tasks = Task.objects.filter(user=request.user)
    return render(request, "main/tasks.html", {"tasks": all_tasks})

@login_required
def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")  # get task title from form
        if title:
            Task.objects.create(title=title,user=request.user)
    return redirect("tasks")  # redirect back to tasks page
@login_required
def delete_task(request, pk):
    Task.objects.filter(id=pk, user=request.user).delete()
    return redirect('tasks')


@login_required
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return JsonResponse({"completed": task.completed})


# -----------------------------
# Calendar
# -----------------------------
@login_required



def calendar_view(request, year=None, month=None):
    today = datetime.date.today()
    if not year: year = today.year
    if not month: month = today.month

    cal = calendar.Calendar(firstweekday=6)
    month_days = cal.itermonthdates(year, month)

    if request.method == "POST":
        date = request.POST.get("date")
        task_title = request.POST.get("task")
        event_title = request.POST.get("event")
        milestone_title = request.POST.get("milestone")

        if task_title:
            CalendarTask.objects.create(user=request.user, title=task_title, due_date=date)
        if event_title:
            Event.objects.create(user=request.user, title=event_title, date=date)
        if milestone_title:
            Milestone.objects.create(user=request.user, title=milestone_title, date=date)

        return redirect(reverse("calendar_with_date", kwargs={"year": year, "month": month}))


    ctask = CalendarTask.objects.filter(user=request.user, due_date__year=year, due_date__month=month)
    events = Event.objects.filter(user=request.user, date__year=year, date__month=month)
    milestones = Milestone.objects.filter(user=request.user, date__year=year, date__month=month)

    return render(request, "main/calendar.html", {
        "month_days": month_days,
        "tasks": ctask,
        "events": events,
        "milestones": milestones,
        "year": year,
        "month": month,
        "month_name": calendar.month_name[month],
    })

@login_required


def delete_ctask(request, pk):
    task = get_object_or_404(CalendarTask, pk=pk)
    if task.user != request.user:
        return redirect('calendar')  # prevent deleting other users' tasks
    task.delete()
    return redirect('calendar')

@login_required
def delete_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    event.delete()
    return redirect(request.META.get('HTTP_REFERER', "calendar"))


@login_required
def delete_milestone(request, pk):
    milestone = get_object_or_404(Milestone, pk=pk)
    milestone.delete()
    return redirect(request.META.get('HTTP_REFERER', "calendar"))


@login_required
def toggle_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        event.completed = not event.completed
        event.save()
    return JsonResponse({"completed": event.completed})


# -----------------------------
# Reminders
# -----------------------------
@login_required
def reminders_view(request):
    if request.method == "POST":
        text = request.POST.get("reminder")
        time = request.POST.get("time")
        if text and time:
            Reminder.objects.create(user=request.user, text=text, time=time)
        return redirect("reminders")

    all_reminders = Reminder.objects.filter(user=request.user)
    return render(request, "main/reminders.html", {"reminders": all_reminders})


@login_required
def delete_reminder(request, reminder_id):
    Reminder.objects.filter(id=reminder_id, user=request.user).delete()
    return redirect("reminders")
