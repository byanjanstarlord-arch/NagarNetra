"""
Notification Service
Handles citizen notification streams.
"""
from apps.notifications.models import Notification

class NotificationService:
    @staticmethod
    def get_unread_notifications(user):
        return Notification.objects.filter(user=user, is_read=False)

    @staticmethod
    def get_all_notifications(user, limit=20):
        return Notification.objects.filter(user=user).order_by('-created_at')[:limit]

    @staticmethod
    def mark_all_as_read(user):
        Notification.objects.filter(user=user, is_read=False).update(is_read=True)
        return True
