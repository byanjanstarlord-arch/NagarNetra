"""
Timeline Service
Fetches audit logs history for the issue detail tracking page.
"""
from apps.issues.models import IssueHistory

class TimelineService:
    @staticmethod
    def get_issue_timeline(issue):
        return IssueHistory.objects.filter(issue=issue).order_by('created_at')
