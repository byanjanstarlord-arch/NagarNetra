"""
Report Service
Delegates issue reports registration for citizens.
"""
from apps.issues.services.issue_service import IssueService

class ReportService:
    @staticmethod
    def file_report(user, data, images=None):
        return IssueService.create_issue_record(user, data, images)
