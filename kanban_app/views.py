from rest_framework.generics import ListAPIView

from .models import Task
from .serializer import TaskSerializer

class TaskListApiView(ListAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer