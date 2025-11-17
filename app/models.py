from django.db import models

class StatusChoice(models.TextChoices):
    NEW = 'new','New'
    IN_PROGRESS = 'in_progress','In_Progress'
    FINISHED = 'finished','Finished'

class Todo(models.Model):
    title = models.CharField(max_length=150)
    decs = models.TextField()
    status = models.CharField(max_length=50,choices=StatusChoice.choices, default=StatusChoice.NEW)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
