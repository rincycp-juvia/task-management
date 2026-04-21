from django.shortcuts import render
from rest_framework.viewsets import ViewSet
from task.models import Task
from task.serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.

class TaskViewset(ViewSet):

    queryset = Task.objects.all()
    serializers_classes = TaskSerializer
    permission_classes = [IsAuthenticated]