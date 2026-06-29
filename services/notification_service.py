"""
Global Notification Service
Handles database notifications creation, toast message triggers, real-time alert updates.
"""
from apps.notifications.models import Notification

class NotificationService:
    @staticmethod
    def send_notification(user, title, message, notification_type="System", issue=None):
        """
        Dispatches system event notifications.
        """
        notification = Notification.objects.create(
            user=user,
            title=title,
            message=message,
            notification_type=notification_type,
            issue=issue
        )
        return {"success": True, "id": notification.id}
