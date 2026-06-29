from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from django.contrib.auth.models import User

from apps.issues.models import Issue, Department, IssueHistory, Resolution
from apps.authority.services.dashboard_service import DashboardService
from apps.authority.services.assignment_service import AssignmentService
from apps.authority.services.resolution_service import ResolutionService
from apps.authority.services.analytics_service import AnalyticsService

def _verify_authority_role(user):
    """
    Helper to enforce authority permissions.
    """
    if not hasattr(user, 'profile') or user.profile.role not in ['Officer', 'Department Admin', 'Super Admin']:
        raise PermissionDenied("Only authorized officers and department admins can access this portal.")

@login_required
def authority_dashboard_view(request):
    """
    Renders authority central command dashboard.
    """
    _verify_authority_role(request.user)
    
    # Check department restrictions
    dept = request.user.profile.department
    
    # 1. Fetch aggregates
    stats = DashboardService.get_department_stats(dept)
    
    # 2. Fetch Priority Queue
    priority_queue = DashboardService.get_priority_queue(dept, limit=10)
    
    # 3. Fetch all active issues in department for list
    issues = Issue.objects.all().select_related('citizen', 'assigned_officer', 'department')
    if dept:
        issues = issues.filter(department=dept)
        
    context = {
        "stats": stats,
        "priority_queue": priority_queue,
        "issues": issues,
        "department": dept
    }
    return render(request, "authority/dashboard.html", context)

@login_required
def authority_issue_view(request, issue_id):
    """
    Detailed issue action screen for officer assignment and resolution updates.
    """
    _verify_authority_role(request.user)
    dept = request.user.profile.department
    
    issue = get_object_or_404(Issue.objects.select_related('citizen', 'assigned_officer', 'department'), id=issue_id)
    if dept and issue.department != dept:
        raise PermissionDenied("You are not authorized to view issues from other departments.")
        
    # Get available officers in the same department for assignment selection
    officers = User.objects.filter(profile__role='Officer').select_related('profile')
    if dept:
        officers = officers.filter(profile__department=dept)


    timeline = issue.history.all().order_by('created_at')
    try:
        resolution = issue.resolution
    except Resolution.DoesNotExist:
        resolution = None

    context = {
        "issue": issue,
        "officers": officers,
        "timeline": timeline,
        "resolution": resolution
    }
    return render(request, "authority/issue_details.html", context)

@login_required
def assign_officer_view(request, issue_id):
    """
    POST action to assign an officer to the issue.
    """
    _verify_authority_role(request.user)
    if request.method == "POST":
        officer_id = request.POST.get('officer_id')
        if not officer_id:
            messages.error(request, "Please select an officer to assign.")
            return redirect("authority:issue_details", issue_id=issue_id)

        try:
            AssignmentService.assign_officer(issue_id, officer_id, request.user)
            messages.success(request, "Officer successfully assigned to this ticket.")
        except Exception as e:
            messages.error(request, f"Assignment failed: {str(e)}")
            
    return redirect("authority:issue_details", issue_id=issue_id)

@login_required
def update_status_view(request, issue_id):
    """
    POST action to transition issue statuses with custom remarks.
    """
    _verify_authority_role(request.user)
    if request.method == "POST":
        status = request.POST.get('status')
        remarks = request.POST.get('remarks', '')

        if not status:
            messages.error(request, "Status value is required.")
            return redirect("authority:issue_details", issue_id=issue_id)

        issue = get_object_or_404(Issue, id=issue_id)
        issue.status = status
        issue.save()

        IssueHistory.objects.create(
            issue=issue,
            status=status,
            remarks=remarks,
            updated_by=request.user
        )

        from services.notification_service import NotificationService
        NotificationService.send_notification(
            user=issue.citizen,
            title=f"Issue Status Updated",
            message=f"Your ticket {issue.issue_number} has progressed to '{status}'. Remarks: {remarks}",
            notification_type="Status Update",
            issue=issue
        )


        messages.success(request, f"Status transitioned to '{status}' successfully.")
        
    return redirect("authority:issue_details", issue_id=issue_id)

@login_required
def resolve_issue_view(request, issue_id):
    """
    POST action to mark an issue resolved.
    """
    _verify_authority_role(request.user)
    if request.method == "POST":
        notes = request.POST.get('resolution_notes')
        if not notes:
            messages.error(request, "Resolution notes are required to resolve an issue.")
            return redirect("authority:issue_details", issue_id=issue_id)

        try:
            ResolutionService.resolve_issue(issue_id, notes, request.user)
            messages.success(request, "Ticket successfully marked as Resolved.")
        except Exception as e:
            messages.error(request, f"Resolution failed: {str(e)}")
            
    return redirect("authority:issue_details", issue_id=issue_id)

@login_required
def analytics_view(request):
    """
    Renders charts analytics screen.
    """
    _verify_authority_role(request.user)
    dept = request.user.profile.department
    
    import json
    analytics_data = AnalyticsService.get_analytics_payload(dept)
    
    context = {
        "analytics_json": json.dumps(analytics_data),
        "department": dept
    }
    return render(request, "authority/analytics.html", context)

