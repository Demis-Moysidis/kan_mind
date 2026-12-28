from django.shortcuts import get_object_or_404
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Board, Task


class IsBoardOwnerOrMember(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.method == 'DELETE':
            return obj.owner == request.user
        
        return obj.owner == request.user or obj.members.filter(id=request.user.id).exists()


class CanCreateTaskInBoard(BasePermission):

    def has_permission(self, request, view):

        board_id = request.data.get('board')

        return Board.objects.filter(id=board_id, members=request.user).exists()


class CanUpdateAndDeleteTaskInBoard(BasePermission):

    def has_object_permission(self, request, view, obj):

        board_id = obj.board.id

        if request.method == 'DELETE':
            return obj.assignee == request.user or Board.objects.filter(id=board_id, owner=request.user).exists()

        return Board.objects.filter(id=board_id, members=request.user).exists()


class IsBoardMemberForComments(BasePermission):

    def has_permission(self, request, view):

        task_id = view.kwargs.get('id')
        task = get_object_or_404(Task, id=task_id)

        board_id = task.board.id

        return Board.objects.filter(id=board_id, members=request.user).exists()


class CanDeleteComment(BasePermission):
    
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
