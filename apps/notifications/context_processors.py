from apps.notifications.models import Notification

def notification_context(request):
    """
    Injects unread notification counts and latest notifications to all templates.
    """
    if request.user.is_authenticated:
        unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
        latest_notifications = Notification.objects.filter(user=request.user).order_by('-created_at')[:5]
        return {
            'unread_notifications_count': unread_count,
            'navbar_notifications': latest_notifications
        }
    return {
        'unread_notifications_count': 0,
        'navbar_notifications': []
    }
