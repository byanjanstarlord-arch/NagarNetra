from django.contrib.auth.models import User
from apps.issues.models import Issue, IssueHistory
from services.notification_service import NotificationService

class AssignmentService:
    @staticmethod
    def assign_officer(issue_id: str, officer_id: str, assigned_by: User) -> Issue:
        """
        Assigns an officer user to the issue and creates history logs.
        """
        issue = Issue.objects.get(id=issue_id)
        officer = User.objects.get(id=officer_id)

        # 1. Update assignment fields
        issue.assigned_officer = officer
        issue.status = 'Assigned'
        issue.save()

        # 2. Add history record
        IssueHistory.objects.create(
            issue=issue,
            status='Assigned',
            remarks=f"Issue assigned to officer {officer.first_name} {officer.last_name}.",
            updated_by=assigned_by
        )

        # 3. Create notifications
        # Alert the citizen
        NotificationService.send_notification(
            user=issue.citizen,
            title="Officer Assigned to Case",
            message=f"Officer {officer.first_name} {officer.last_name} has been assigned to investigate your ticket {issue.issue_number}.",
            notification_type="Assignment",
            issue=issue
        )

        # Alert the assigned officer
        NotificationService.send_notification(
            user=officer,
            title="New Case Assigned",
            message=f"You have been assigned to resolve ticket {issue.issue_number}: {issue.title}.",
            notification_type="Assignment",
            issue=issue
        )


        return issue
