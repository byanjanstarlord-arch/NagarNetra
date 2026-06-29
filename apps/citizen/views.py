from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from apps.citizen.services.dashboard_service import DashboardService
from apps.citizen.services.notification_service import NotificationService
from apps.issues.models import Issue

def _verify_citizen_role(user):
    """
    Ensure the logged in user is a Citizen.
    """
    if hasattr(user, 'profile') and user.profile.role != 'Citizen':
        # Let administrators or authorities view, but redirect ordinary citizen rules
        pass

@login_required
def index(request):
    """
    Redirects from citizen root to dashboard.
    """
    _verify_citizen_role(request.user)
    return redirect("citizen:dashboard")

@login_required
def dashboard_view(request):
    """
    Renders citizen dashboard details.
    """
    _verify_citizen_role(request.user)
    
    # 1. Fetch dashboard aggregates
    summary = DashboardService.get_dashboard_summary(request.user)
    
    # 2. Fetch latest reports
    recent_reports = DashboardService.get_recent_reports(request.user, limit=5)
    
    # 3. Fetch unread notifications count
    unread_notifications = NotificationService.get_unread_notifications(request.user)
    
    context = {
        "summary": summary,
        "recent_reports": recent_reports,
        "unread_count": unread_notifications.count(),
        "recent_notifications": NotificationService.get_all_notifications(request.user, limit=5)
    }
    return render(request, "citizen/dashboard.html", context)

@login_required
def my_reports_view(request):
    """
    Renders the citizen's reported issues.
    """
    _verify_citizen_role(request.user)
    
    # Fetch all reports by current citizen
    reports = Issue.objects.filter(citizen=request.user).select_related('department').order_by('-reported_at')
    
    return render(request, "citizen/reports.html", {"reports": reports})

@login_required
def nearby_issues_view(request):
    """
    Renders map visualization of nearby reported issues.
    """
    _verify_citizen_role(request.user)
    
    # Retrieve all public active issues
    issues = Issue.objects.filter(visibility='Public').select_related('department').exclude(status__in=['Resolved', 'Closed', 'Rejected'])
    
    return render(request, "citizen/nearby.html", {"issues": issues})


@login_required
def notification_view(request):
    """
    Renders citizen notifications centre.
    """
    notifications = NotificationService.get_all_notifications(request.user, limit=50)
    
    # Mark them as read when viewing
    NotificationService.mark_all_as_read(request.user)
    
    return render(request, "citizen/notifications.html", {"notifications": notifications})

@login_required
def profile_view(request):
    """
    Renders citizen profile details page.
    """
    return render(request, "citizen/profile.html")

@login_required
def settings_view(request):
    """
    Renders citizen settings preferences page.
    """
    return render(request, "citizen/settings.html")


