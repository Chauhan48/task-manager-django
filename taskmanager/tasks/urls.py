from django.urls import path
from .views import getTasks, createTask, taskDetails

urlpatterns = [
    path('tasks/', getTasks),
    path('tasks/create/', createTask),
    path('tasks/<int:id>/', taskDetails),
]
