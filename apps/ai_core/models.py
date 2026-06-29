import uuid
from django.db import models
from django.contrib.auth.models import User
from apps.issues.models import Issue

class AIProvider(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50, unique=True) # e.g. Gemini, OpenRouter, Groq
    enabled = models.BooleanField(default=True)
    priority = models.IntegerField(default=1)
    health_status = models.CharField(max_length=20, default='Healthy') # Healthy, Degraded, Down
    model_name = models.CharField(max_length=100) # e.g. gemini-2.5-flash, mixtral-8x7b
    daily_usage_count = models.IntegerField(default=0)
    daily_failure_count = models.IntegerField(default=0)
    average_latency = models.DecimalField(max_digits=6, decimal_places=3, default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ai_provider'
        ordering = ['priority', 'name']

    def __str__(self):
        return f"{self.name} - {self.model_name} (Priority {self.priority})"

class AIRequestLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.CharField(max_length=50, null=True, blank=True)
    model_name = models.CharField(max_length=100, null=True, blank=True)
    task_type = models.CharField(max_length=100) # Issue Analysis, Duplicate Detection, Chat
    latency = models.DecimalField(max_digits=6, decimal_places=3, default=0.0) # in seconds
    status = models.CharField(max_length=20) # Success, Failure
    error_message = models.TextField(blank=True, null=True)
    retry_count = models.IntegerField(default=0)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    issue = models.ForeignKey(Issue, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        db_table = 'ai_request_log'
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.task_type} via {self.provider} - {self.status} ({self.timestamp})"
