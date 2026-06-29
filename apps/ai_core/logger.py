from django.contrib.auth.models import User
from apps.issues.models import Issue
from apps.ai_core.models import AIRequestLog, AIProvider
from typing import Optional

class AILogger:
    @staticmethod
    def log_request(
        task_type: str,
        provider_name: Optional[str],
        model_name: Optional[str],
        latency: float,
        status: str,
        error_message: Optional[str] = None,
        retry_count: int = 0,
        user: Optional[User] = None,
        issue: Optional[Issue] = None
    ) -> AIRequestLog:
        """
        Creates an entry in the AIRequestLog table.
        """
        log = AIRequestLog.objects.create(
            provider=provider_name,
            model_name=model_name,
            task_type=task_type,
            latency=latency,
            status=status,
            error_message=error_message,
            retry_count=retry_count,
            user=user,
            issue=issue
        )

        # Update metrics on the provider record if successful
        if provider_name and status == "Success":
            try:
                prov = AIProvider.objects.get(name=provider_name)
                prov.daily_usage_count += 1
                prov.save()
            except AIProvider.DoesNotExist:
                pass

        return log
