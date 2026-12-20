from django.shortcuts import get_object_or_404
from rest_framework import generics, mixins

from .models import Task, Board, Comment
from .serializers import TaskSerializer, TaskDetailSerializer, BoardSerializer, CommentSerializer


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

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)


class CommentView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def perform_create(self, serializer):
        task = get_object_or_404(Task, pk=self.kwargs['id'])
        serializer.save(task=task)

    def get_queryset(self):
        return Comment.objects.filter(task_id=self.kwargs['id']).select_related(
            'author'
        )


class CommentDestroyView(generics.DestroyAPIView):
    lookup_url_kwarg = 'comment_id'

    def get_queryset(self):
        return Comment.objects.filter(
            task_id=self.kwargs['id']
        )