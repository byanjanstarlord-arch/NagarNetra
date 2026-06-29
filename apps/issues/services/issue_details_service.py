"""
Issue Details Service
Retrieves issues, validating ownership for citizen role access safety.
"""
from django.core.exceptions import PermissionDenied
from apps.issues.models import Issue

class IssueDetailsService:
    @staticmethod
    def get_issue_for_user(user, issue_id):
        """
        Loads issue details.
        If citizen role, verifies that they own the issue.
        """
        try:
            issue = Issue.objects.get(id=issue_id)
        except (Issue.DoesNotExist, ValueError):
            return None
            
        # Validate role permissions
        if hasattr(user, 'profile'):
            role = user.profile.role
            if role == 'Citizen' and issue.citizen != user:
                raise PermissionDenied("You do not have permission to view this report.")
        return issue
