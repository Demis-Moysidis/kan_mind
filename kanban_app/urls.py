from django.urls import path
from .views import TaskListApiView

urlpatterns = [
    path('tasks/', TaskListApiView.as_view())
]