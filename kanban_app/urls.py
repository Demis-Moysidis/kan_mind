from django.urls import path
from .views import TaskApiView, BoardApiView, TaskDetailView, CommentView, CommentDestroyView, BoardDetailView, EmailCheckView, AssignedToMeView, ReviewingView


urlpatterns = [
    path('tasks/', TaskApiView.as_view()),
    path('tasks/<int:pk>/', TaskDetailView.as_view()),
    
    path('boards/', BoardApiView.as_view()),
    path('boards/<int:pk>/', BoardDetailView.as_view()),

    path('tasks/<int:id>/comments/', CommentView.as_view()),
    path('tasks/<int:id>/comments/<int:comment_id>/', CommentDestroyView.as_view()),

    path('email-check/', EmailCheckView.as_view()),

    path('tasks/assigned-to-me/', AssignedToMeView.as_view()),
    path('tasks/reviewing/', ReviewingView.as_view())
]