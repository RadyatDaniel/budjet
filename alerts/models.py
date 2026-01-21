from django.db import models

# Create your models here.pip install django-filter

from goals.models import SavingsGoal

class GoalAlert(models.Model):
    goal = models.ForeignKey(SavingsGoal, on_delete=models.CASCADE)
    threshold_percent = models.FloatField()
    message = models.CharField(max_length=200)
    triggered = models.BooleanField(default=False)
