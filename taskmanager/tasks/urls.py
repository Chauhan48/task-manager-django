from django.urls import path
from .views import getTasks, createTask, taskDetails, register_user

urlpatterns = [
    path('register/', register_user),
    path('tasks/', getTasks),
    path('tasks/create/', createTask),
    path('tasks/<int:id>/', taskDetails),
]
