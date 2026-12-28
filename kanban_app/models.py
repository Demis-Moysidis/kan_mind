from django.db import models
from django.conf import settings

class Board(models.Model):
    title = models.CharField(max_length=200)
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='boards',
        blank=True
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_boards'
    )

    def __str__(self):
        return self.title


class Task(models.Model):
    
    class Status(models.TextChoices):
        TO_DO = 'to-do'
        IN_PROGRESS = 'in_progress'
        REVIEW = 'review'
        DONE = 'done'

    class Priority(models.TextChoices):
        LOW = 'low'
        MEDIUM = 'medium'
        HIGH = 'high'

    board = models.ForeignKey(
        Board,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    title = models.CharField(max_length=120)
    description = models.TextField(max_length=2000, blank=True)
    status = models.CharField(choices=Status.choices, max_length=20)
    priority = models.CharField(choices=Priority.choices, max_length=20)
    assignee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assignee_tasks',
        null=True
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='reviewer_tasks',
        null=True)
    due_date = models.DateField()


class Comment(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name='task_comments'
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='author_comments'
    )
    content = models.CharField(max_length=2000)