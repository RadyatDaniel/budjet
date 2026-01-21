# transactions/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Transaction
from goals.models import SavingsGoal

@receiver(post_save, sender=Transaction)
def update_goal_progress(sender, instance, **kwargs):
    if instance.goal:
        instance.goal.update_progress()
