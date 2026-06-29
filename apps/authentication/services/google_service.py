"""
Google Service
Handles Google OAuth callback tokens and profile creations.
"""
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from apps.authentication.models import Profile

class GoogleService:
    @staticmethod
    def authenticate_or_create_google_user(request, email, first_name, last_name):
        """
        Checks if a user exists with the Google email, creates one if not, and logs them in.
        """
        username = email.lower()
        user = None
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                # Create a new Google User
                # Generate a random password since they authenticate via Google
                password = User.objects.make_random_password()
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name
                )
                
                # Signal automatically created profile, set role to Citizen
                profile = user.profile
                profile.role = 'Citizen'
                profile.save()
        
        # Log the user in
        login(request, user)
        return user
