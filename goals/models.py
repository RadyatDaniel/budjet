from django.db import models

# Create your models here.
from django.conf import settings



class SavingsGoal(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    current_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deadline = models.DateField()
    category = models.CharField(max_length=50, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def progress_percent(self):
        return (self.current_amount / self.target_amount) * 100 if self.target_amount else 0
    def update_progress(self):
        total = self.transaction_set.aggregate(models.Sum('amount'))['amount__sum'] or 0
        self.current_amount = total
        self.save()


    def __str__(self):
        return f"{self.title} ({self.progress_percent():.1f}%)"
