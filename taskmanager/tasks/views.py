from django.shortcuts import render
from rest_framework.response import Response
from .models import Task
from django.views.decorators.csrf import csrf_exempt
import json
from .serializers import TaskSerializer
from rest_framework.decorators import api_view

@api_view(['GET'])
def getTasks(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@csrf_exempt
def createTask(request):
    serializer = TaskSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)