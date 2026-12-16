from django.db import models

class Task(models.Model):
    
    class Status(models.TextChoices):
        TO_DO = 'to-do'
        IN_PROGRESS = 'in_progress'
        REVIEW = 'review'
        DONE = 'done'

    title = models.CharField(max_length=200)
    description = models.TextField(max_length=20, blank=True)
    status = models.CharField(choices=Status.choices)