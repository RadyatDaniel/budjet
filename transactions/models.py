from django.db import models
from goals.models import SavingsGoal

# Create your models here.
from django.conf import settings



class Transaction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    timestamp = models.DateTimeField()
    source = models.CharField(max_length=50)  # e.g., 'Bank API', 'SMS', 'Manual'
    description = models.TextField(blank=True)
    goal = models.ForeignKey(SavingsGoal, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.amount} ({self.category})"

    