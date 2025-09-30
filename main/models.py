from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    title = models.CharField(max_length=255)
    due_date = models.DateField(null=True, blank=True)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Event(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    title = models.CharField(max_length=255)
    date = models.DateField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Milestone(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    title = models.CharField(max_length=255)
    date = models.DateField()

    def __str__(self):
        return self.title

class Reminder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    text = models.CharField(max_length=255)
    time = models.DateTimeField()

    def __str__(self):
        return self.text

from django.db import models
from django.contrib.auth.models import User

class CalendarTask(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)   # 👈 required
    title = models.CharField(max_length=255)
    due_date = models.DateField(null=True, blank=True)        # 👈 required

    def __str__(self):
        return self.title


