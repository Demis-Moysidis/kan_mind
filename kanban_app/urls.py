from django.urls import path
from .views import TaskApiView, BoardApiView, TaskDetailView, CommentView


urlpatterns = [
    path('tasks/', TaskApiView.as_view()),
    path('tasks/<int:pk>', TaskDetailView.as_view()),
    
    path('boards/', BoardApiView.as_view()),

    path('tasks/<int:id>/comments/', CommentView.as_view())
]