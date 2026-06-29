from django.db.models import Count, Avg, F
from django.utils import timezone
from apps.issues.models import Issue, Department, Resolution
from datetime import timedelta

class DashboardService:
    @staticmethod
    def get_department_stats(department=None):
        """
        Calculates aggregates for authority dashboard statistics.
        """
        # Filter issues by department if authority is department-restricted
        issues_qs = Issue.objects.all()
        if department:
            issues_qs = issues_qs.filter(department=department)

        total_reports = issues_qs.count()
        open_issues = issues_qs.filter(status__in=['Submitted', 'Open', 'In Progress']).count()
        critical_issues = issues_qs.filter(priority='Critical').exclude(status__in=['Resolved', 'Closed', 'Rejected']).count()

        
        # Resolved today
        today_start = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
        resolved_today = Resolution.objects.filter(completion_time__gte=today_start)

        if department:
            resolved_today = resolved_today.filter(issue__department=department)
        resolved_today_count = resolved_today.count()

        # Average resolution time (in hours)
        resolved_issues = Resolution.objects.all()
        if department:
            resolved_issues = resolved_issues.filter(issue__department=department)
            
        avg_seconds = 0
        if resolved_issues.exists():
            diffs = [
                (res.resolved_at - res.issue.reported_at).total_seconds()
                for res in resolved_issues
            ]
            avg_seconds = sum(diffs) / len(diffs)
            
        avg_res_hours = round(avg_seconds / 3600, 1)

        # Department efficiency (completion rate)
        resolved_total = issues_qs.filter(status__in=['Resolved', 'Closed']).count()
        efficiency = (resolved_total / total_reports * 100) if total_reports > 0 else 100.0

        return {
            "total_reports": total_reports,
            "open_issues": open_issues,
            "critical_issues": critical_issues,
            "resolved_today": resolved_today_count,
            "avg_resolution_hours": avg_res_hours,
            "efficiency": round(efficiency, 1)
        }

    @staticmethod
    def get_priority_queue(department=None, limit=10):
        """
        Returns issues ordered by severity (highest first) and critical priority.
        """
        qs = Issue.objects.exclude(status__in=['Resolved', 'Closed', 'Rejected'])
        if department:
            qs = qs.filter(department=department)
            
        # Priority mapping sort: Critical, High, Medium, Low
        # We can sort primarily by severity (which is 0.0 - 10.0 float)
        return qs.order_by('-severity', '-reported_at')[:limit]
