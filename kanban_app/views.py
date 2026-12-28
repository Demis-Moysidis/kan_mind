from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from rest_framework import generics, mixins, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Task, Board, Comment
from .serializers import TaskSerializer, TaskDetailSerializer, BoardSerializer, CommentSerializer, BoardDetailSerializer, BoardUpdateSerializer, EmailCheckSerializer, UserSerializer
from .permissions import IsBoardOwnerOrMember, CanCreateTaskInBoard, CanUpdateAndDeleteTaskInBoard, IsBoardMemberForComments, CanDeleteComment

User = get_user_model()

class BoardApiView(generics.ListCreateAPIView):
    serializer_class = BoardSerializer

    def get_queryset(self):
        user = self.request.user

        owned_boards = Board.objects.filter(owner=user)
        members_boards = Board.objects.filter(members=user)
        
        return (owned_boards | members_boards).distinct()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class BoardDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated, IsBoardOwnerOrMember]
    queryset = Board.objects.all()

    def get_serializer_class(self):
        if self.request.method in ['PATCH']:
            return BoardUpdateSerializer
        return BoardDetailSerializer

class TaskApiView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated, CanCreateTaskInBoard]
    # queryset = Task.objects.all()
    serializer_class = TaskSerializer


class TaskDetailView(generics.GenericAPIView,
                     mixins.UpdateModelMixin,
                     mixins.DestroyModelMixin):
    
    permission_classes = [IsAuthenticated, CanUpdateAndDeleteTaskInBoard]
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)


class CommentView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated, IsBoardMemberForComments]
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def perform_create(self, serializer):
        task = get_object_or_404(Task, pk=self.kwargs['id'])
        serializer.save(task=task, author=self.request.user)

    def get_queryset(self):
        return Comment.objects.filter(task_id=self.kwargs['id']).select_related(
            'author'
        )


class CommentDestroyView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated, CanDeleteComment]
    lookup_url_kwarg = 'comment_id'

    def get_queryset(self):
        return Comment.objects.filter(
            task_id=self.kwargs['id']
        )


class EmailCheckView(APIView):

    def get(self, request, *arg, **kwargs):

        serializer = EmailCheckSerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']

        user = User.objects.filter(email__iexact=email).first()

        if not user:
            return Response(
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            UserSerializer(user).data, 
            status=status.HTTP_200_OK
        )


class AssignedToMeView(generics.ListAPIView):

    serializer_class = TaskSerializer

    def get_queryset(self):
        return Task.objects.filter(assignee=self.request.user)


class ReviewingView(generics.ListAPIView):

    serializer_class = TaskSerializer

    def get_queryset(self):
        return Task.objects.filter(reviewer=self.request.user)