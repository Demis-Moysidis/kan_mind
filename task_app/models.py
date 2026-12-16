from django.db import models

class Task(models.Model):
    
    class Status(models.TextChoices):
        OPEN = 'open'
        IN_PROGRESS = 'in_progress'
        DONE = 'done'

    title = models.CharField(max_length=200)
    description = models.TextField(max_length=20, blank=True)
    status = models.CharField(choices=Status.choices, default=Status.OPEN)