"""
Auth Service
Handles login validation, user registration, and session management.
"""
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from apps.authentication.models import Profile

class AuthService:
    @staticmethod
    def register_user(first_name, last_name, email, password, role='Citizen'):
        """
        Creates a new Django User and automatically links a Profile.
        """
        if User.objects.filter(email=email).exists():
            raise ValidationError("An account with this email address already exists.")
            
        # Standard username can be the email itself in lower case
        username = email.lower()
        if User.objects.filter(username=username).exists():
            raise ValidationError("This username is already taken.")
            
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        
        # Profile is created automatically by Django Signals, let's update role
        profile = user.profile
        profile.role = role
        profile.save()
        
        return user

    @staticmethod
    def authenticate_user(request, email, password):
        """
        Authenticates a user based on email.
        """
        username = email.lower()
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if not user.is_active:
                raise ValidationError("Account is deactivated.")
            login(request, user)
            return user
        else:
            raise ValidationError("Invalid email or password.")

    @staticmethod
    def logout_user(request):
        """
        Logs out active user session.
        """
        logout(request)
