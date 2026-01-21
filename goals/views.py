from django.shortcuts import render
from rest_framework.decorators import action
from rest_framework.response import Response
from datetime import date
from rest_framework.permissions import IsAuthenticated


# Create your views here.
from rest_framework import viewsets
from .models import SavingsGoal
from .serializers import SavingsGoalSerializer

class SavingsGoalViewSet(viewsets.ModelViewSet):
    queryset = SavingsGoal.objects.all()
    serializer_class = SavingsGoalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)
    
    @action(detail=True, methods=['get'])
    def progress(self, request, pk=None):
        goal = self.get_object()
        percent = goal.progress_percent()
        return Response({'progress': f'{percent:.2f}%'})
    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        goal = self.get_object()
        return Response({
            'title': goal.title,
            'target': goal.target_amount,
            'current': goal.current_amount,
            'progress': f"{goal.progress_percent():.2f}%",
            'deadline': goal.deadline,
             })
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        goals = self.get_queryset()
        data = []

        for goal in goals:
            status = "On Track"
            if goal.deadline < date.today() and goal.progress_percent() < 100:
                status = "Behind"

            data.append({
                'title': goal.title,
                'target': goal.target_amount,
                'current': goal.current_amount,
                'progress': f"{goal.progress_percent():.2f}%",
                'deadline': goal.deadline,
                'status': status,
            })

        return Response(data)
       
