from django.contrib import admin

# Register your models here.
from .models import SavingsGoal

@admin.register(SavingsGoal)
class SavingsGoalAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'target_amount', 'current_amount', 'deadline')
    search_fields = ('title', 'category', 'user__username')