from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from django.contrib import messages

from apps.ai_core.models import AIProvider, AIRequestLog
from apps.ai_core.health import AIHealthMonitor
from apps.ai_core.router import AIRouter

@login_required
def ai_dashboard_view(request):
    """
    Renders the central AI Orchestration status dashboard.
    """
    # Initialize providers if not exists
    if not AIProvider.objects.exists():
        AIRouter.initialize_default_providers()

    providers = AIProvider.objects.all().order_by('priority', 'name')
    logs = AIRequestLog.objects.all().order_by('-timestamp')[:30]

    # Calculate overall success rates
    total_requests = AIRequestLog.objects.count()
    success_requests = AIRequestLog.objects.filter(status='Success').count()
    success_rate = (success_requests / total_requests * 100) if total_requests > 0 else 100.0

    context = {
        "providers": providers,
        "logs": logs,
        "total_requests": total_requests,
        "success_rate": round(success_rate, 1)
    }
    return render(request, "ai_core/dashboard.html", context)

@login_required
def trigger_health_checks_api(request):
    """
    Triggers health checks across all adapters and returns the report JSON.
    """
    report = AIHealthMonitor.check_providers_health()
    messages.success(request, f"Health check completed: {report}")
    return redirect("ai_core:dashboard")
