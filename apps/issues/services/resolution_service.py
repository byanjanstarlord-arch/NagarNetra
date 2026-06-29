"""
Resolution Service
Fetches resolution updates or saves user feedback score ratings.
"""
from apps.issues.models import Resolution

class ResolutionService:
    @staticmethod
    def get_resolution_record(issue):
        try:
            return Resolution.objects.get(issue=issue)
        except Resolution.DoesNotExist:
            return None
