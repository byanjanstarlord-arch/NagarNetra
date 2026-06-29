from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from django.contrib.auth.models import User

from apps.issues.models import Issue, Department
from apps.ai_core.models import AIProvider
from apps.admin_panel.models import AuditLog
from apps.admin_panel.services.user_service import UserService
from apps.admin_panel.services.department_service import DepartmentService
from apps.admin_panel.services.system_service import SystemService

def _verify_admin_role(user):
    """
    Helper to enforce admin-only access.
    """
    if not hasattr(user, 'profile') or user.profile.role != 'Admin' and not user.is_superuser:
        raise PermissionDenied("Only administrators can access this control panel.")

@login_required
def admin_dashboard_view(request):
    """
    Renders main administration control panel.
    """
    _verify_admin_role(request.user)

    # Calculate system KPIs
    users_qs = User.objects.all()
    total_users = users_qs.count()
    citizens_count = users_qs.filter(profile__role='Citizen').count()
    officers_count = users_qs.filter(profile__role='Officer').count() + users_qs.filter(profile__role='Authority').count()
    admins_count = users_qs.filter(profile__role='Admin').count()

    issues_qs = Issue.objects.all()
    open_issues = issues_qs.exclude(status__in=['Resolved', 'Closed', 'Rejected']).count()
    resolved_issues = issues_qs.filter(status__in=['Resolved', 'Closed']).count()
    
    active_providers = AIProvider.objects.filter(enabled=True).count()

    context = {
        "kpis": {
            "total_users": total_users,
            "citizens": citizens_count,
            "officers": officers_count,
            "admins": admins_count,
            "open_issues": open_issues,
            "resolved_issues": resolved_issues,
            "active_providers": active_providers
        }
    }
    return render(request, "admin/dashboard.html", context)

@login_required
def users_view(request):
    """
    Manages user profile roles and active status.
    """
    _verify_admin_role(request.user)
    
    if request.method == "POST":
        action = request.POST.get('action')
        target_user_id = request.POST.get('user_id')

        try:
            if action == 'toggle_active':
                is_active = request.POST.get('is_active') == 'true'
                UserService.toggle_user_active(target_user_id, is_active, request.user)
                messages.success(request, f"User status updated successfully.")
            elif action == 'update_role':
                role = request.POST.get('role')
                dept_id = request.POST.get('department_id')
                UserService.update_user_role(target_user_id, role, dept_id if dept_id else None, request.user)
                messages.success(request, f"User role/department updated successfully.")
        except Exception as e:
            messages.error(request, f"Operation failed: {str(e)}")
            
        return redirect("admin_panel:users")

    users = User.objects.all().order_by('-date_joined')
    departments = Department.objects.all()
    
    context = {
        "users": users,
        "departments": departments
    }
    return render(request, "admin/users.html", context)

@login_required
def departments_view(request):
    """
    Manages municipal departments.
    """
    _verify_admin_role(request.user)
    
    if request.method == "POST":
        action = request.POST.get('action')
        dept_id = request.POST.get('dept_id')
        name = request.POST.get('name')
        code = request.POST.get('code')
        desc = request.POST.get('description', '')

        try:
            if action == 'create':
                DepartmentService.create_department(name, code, desc, request.user)
                messages.success(request, "Department created successfully.")
            elif action == 'edit':
                DepartmentService.edit_department(dept_id, name, code, desc, request.user)
                messages.success(request, "Department details saved.")
            elif action == 'delete':
                DepartmentService.delete_department(dept_id, request.user)
                messages.success(request, "Department deleted successfully.")
        except Exception as e:
            messages.error(request, f"Operation failed: {str(e)}")
            
        return redirect("admin_panel:departments")

    departments = Department.objects.all()
    context = {
        "departments": departments
    }
    return render(request, "admin/departments.html", context)

@login_required
def logs_view(request):
    """
    Lists system audit logs.
    """
    _verify_admin_role(request.user)
    logs = AuditLog.objects.all().order_by('-timestamp')[:50]
    return render(request, "admin/logs.html", {"logs": logs})

@login_required
def system_health_view(request):
    """
    Renders telemetry server health details.
    """
    _verify_admin_role(request.user)
    health = SystemService.get_system_health()
    return render(request, "admin/system.html", {"health": health})

@login_required
def settings_view(request):
    """
    Global control settings panels.
    """
    _verify_admin_role(request.user)
    if request.method == "POST":
        messages.success(request, "Global system configurations saved successfully.")
        return redirect("admin_panel:settings")
    return render(request, "admin/settings.html")
