from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    STATUS_CHOICES = [
        ('waiting', 'Очікування'),
        ('in_progress', 'В процесі'),
        ('completed', 'Завершено'),
    ]
    PRIORITY_CHOICES = [
        ('low', 'Низький пріоритет'),
        ('medium', 'Середній пріоритет'),
        ('high', 'Високий пріоритет'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='waiting')
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES, default='low')
    deadline = models.DateField(null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    file = models.FileField(upload_to='task_files/', null=True, blank=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    file = models.FileField(upload_to='comment_files/', null=True, blank=True)

    def __str__(self):
        return f"Comment by {self.author} on {self.task}"