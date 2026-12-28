from django.shortcuts import get_object_or_404
from rest_framework import generics, mixins
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Task, Board, Comment
from .serializers import TaskSerializer, TaskDetailSerializer, BoardSerializer, CommentSerializer, BoardDetailSerializer, BoardUpdateSerializer


class BoardApiView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BoardSerializer

    def get_queryset(self):
        user = self.request.user

        owned_boards = Board.objects.filter(owner=user)
        members_boards = Board.objects.filter(members=user)
        
        return (owned_boards | members_boards).distinct()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class BoardDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Board.objects.all()

    def get_serializer_class(self):
        if self.request.method in ['PATCH']:
            return BoardUpdateSerializer
        return BoardDetailSerializer

class TaskApiView(generics.CreateAPIView):
    # permission_classes = [IsAuthenticated]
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