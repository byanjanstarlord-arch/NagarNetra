"""
Global Issue Service Delegator
"""
from apps.issues.services.issue_service import IssueService as AppIssueService
from apps.issues.services.issue_details_service import IssueDetailsService

class IssueService:
    @staticmethod
    def create_issue(user, data, images=None):
        return AppIssueService.create_issue_record(user, data, images)

    @staticmethod
    def get_issue_details(user, issue_id):
        return IssueDetailsService.get_issue_for_user(user, issue_id)
