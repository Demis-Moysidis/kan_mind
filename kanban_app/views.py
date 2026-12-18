from rest_framework import generics, mixins

from .models import Task, Board
from .serializer import TaskSerializer, TaskDetailSerializer, BoardSerializer


class BoardApiView(generics.ListCreateAPIView):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer


class TaskApiView(generics.CreateAPIView):
    # queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskDetailView(generics.GenericAPIView,
                     mixins.UpdateModelMixin,
                     mixins.DestroyModelMixin):
    
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, ** kwargs):
        return self.destroy(request, *args, **kwargs)