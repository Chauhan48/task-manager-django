from django.urls import path
from .views import getTasks

urlpatterns = [
    path('tasks/', getTasks)
]
