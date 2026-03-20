from django.shortcuts import render
from django.http import JsonResponse
from .models import Task
from django.views.decorators.csrf import csrf_exempt
import json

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

@csrf_exempt
def createTask(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        task = Task.objects.create(
            title=data.get('title'),
            description=data.get('description'),
            completed=data.get('completed', False)
        )

        return JsonResponse({"message": "Task created successfully"})
    
    return JsonResponse({"error": "Invalid request"}, status=400)