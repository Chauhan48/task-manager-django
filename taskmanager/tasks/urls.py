from django.urls import path
from .views import getTasks, createTask

urlpatterns = [
    path('tasks/', getTasks),
    path('tasks/create/', createTask)
]
