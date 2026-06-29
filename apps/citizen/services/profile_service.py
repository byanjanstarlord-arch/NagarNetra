"""
Profile Service
Citizen profile preferences dashboard loader.
"""
from apps.authentication.models import Profile

class ProfileService:
    @staticmethod
    def get_profile_data(user):
        if hasattr(user, 'profile'):
            return user.profile
        return None
