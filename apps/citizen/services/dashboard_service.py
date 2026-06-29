"""
Dashboard Service
Handles fetching dashboard aggregates for citizen panels.
"""
from apps.issues.models import Issue
from apps.notifications.models import Notification

class DashboardService:
    @staticmethod
    def get_dashboard_summary(user):
        """
        Retrieves citizen stats and activity summary.
        """
        total = Issue.objects.filter(citizen=user).count()
        open_count = Issue.objects.filter(citizen=user, status__in=['Submitted', 'AI Analysed', 'Assigned', 'In Progress']).count()
        resolved = Issue.objects.filter(citizen=user, status='Resolved').count()
        
        # Calculate impact score: resolved reports * 10 + total * 2
        impact_score = (resolved * 10) + (total * 2)
        
        return {
            "total_reports": total,
            "open_reports": open_count,
            "resolved_reports": resolved,
            "community_impact_score": impact_score
        }

    @staticmethod
    def get_recent_reports(user, limit=5):
        """
        Returns recent reports filed by the citizen.
        """
        return Issue.objects.filter(citizen=user).order_by('-reported_at')[:limit]
