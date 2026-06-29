from django.utils import timezone
from django.contrib.auth.models import User
from apps.issues.models import Issue, IssueHistory, Resolution
from services.notification_service import NotificationService

class ResolutionService:
    @staticmethod
    def resolve_issue(issue_id: str, notes: str, resolved_by: User) -> Issue:
        """
        Marks an issue as resolved, saves resolution notes and sends notifications.
        """
        issue = Issue.objects.get(id=issue_id)
        
        # 1. Update issue fields
        now = timezone.now()
        issue.status = 'Resolved'
        issue.resolved_at = now
        issue.save()

        # 2. Create resolution entry
        Resolution.objects.create(
            issue=issue,
            resolution_notes=notes,
            completion_time=now,
            resolved_by=resolved_by
        )

        # 3. Add to issue history logs
        IssueHistory.objects.create(
            issue=issue,
            status='Resolved',
            remarks=f"Issue resolved by officer. Resolution Notes: {notes}",
            updated_by=resolved_by
        )

        # 4. Notify citizen
        NotificationService.send_notification(
            user=issue.citizen,
            title="Civic Issue Resolved",
            message=f"Good news! Your ticket {issue.issue_number} has been resolved: '{notes}'.",
            notification_type="Resolution",
            issue=issue
        )


        return issue
