"""
Profile Service
Handles updating profile details, themes, cities, and languages.
"""
from apps.authentication.models import Profile

class ProfileService:
    @staticmethod
    def update_theme(user, theme_name):
        """
        Updates the theme preference for user profile.
        """
        if hasattr(user, 'profile'):
            profile = user.profile
            profile.theme = theme_name
            profile.save()
            return True
        return False

    @staticmethod
    def update_profile_details(user, phone_number=None, city=None, state=None, country=None, language=None):
        """
        Updates profile details.
        """
        if hasattr(user, 'profile'):
            profile = user.profile
            if phone_number is not None: profile.phone_number = phone_number
            if city is not None: profile.city = city
            if state is not None: profile.state = state
            if country is not None: profile.country = country
            if language is not None: profile.language = language
            profile.save()
            return profile
        return None
