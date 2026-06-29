import uuid
from django.db import models
from django.contrib.auth.models import User
from apps.issues.models import Issue

class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('Status Update', 'Status Update'),
        ('Assignment', 'Assignment'),
        ('Resolution', 'Resolution'),
        ('System', 'System'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=150)
    message = models.TextField()
    notification_type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES, default='System')
    is_read = models.BooleanField(default=False)
    issue = models.ForeignKey(Issue, on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notification'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.title} ({'Read' if self.is_read else 'Unread'})"
