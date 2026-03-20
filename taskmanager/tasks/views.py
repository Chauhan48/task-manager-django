from django.shortcuts import render
from django.http import JsonResponse
from .models import Task

def getTasks(request):
    tasks = Task.objects.all()

    data = []
    for task in tasks:
        data.append({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        })

    return JsonResponse(data, safe=False)