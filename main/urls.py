# main/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Redirect root to login or home
    path("", views.login_redirect, name="login_redirect"),

    # Home page (after login)
    path("home/", views.home_view, name="home"),

    # Tasks
    path("tasks/", views.tasks_view, name="tasks"),
    path("tasks/add/", views.add_task, name="add_task"),
    path("tasks/delete/<int:pk>/", views.delete_task, name="delete_task"),
    path("tasks/toggle/<int:pk>/", views.toggle_task, name="toggle_task"),

    # Calendar
    path("calendar/", views.calendar_view, name="calendar"),
    path("calendar/<int:year>/<int:month>/", views.calendar_view, name="calendar_with_date"),
    path('calendar/delete-task/<int:pk>/', views.delete_ctask, name='delete_ctask'),

    path("calendar/delete-event/<int:pk>/", views.delete_event, name="delete_event"),
    path("calendar/delete-milestone/<int:pk>/", views.delete_milestone, name="delete_milestone"),
    path("calendar/toggle-event/<int:pk>/", views.toggle_event, name="toggle_event"),

    # Reminders
    path("reminders/", views.reminders_view, name="reminders"),
    path("reminders/delete/<int:pk>/", views.delete_reminder, name="delete_reminder"),

    # Authentication
    path("login/", auth_views.LoginView.as_view(template_name="main/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
    path("signup/", views.signup_view, name="signup"),
]
