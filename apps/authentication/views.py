from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from apps.authentication.forms import LoginForm, RegistrationForm, ForgotPasswordForm, ResetPasswordForm
from apps.authentication.services.auth_service import AuthService
from apps.authentication.services.google_service import GoogleService
from apps.authentication.services.profile_service import ProfileService

def login_view(request):
    """
    Renders login view or processes user authentication request.
    """
    if request.user.is_authenticated:
        return _redirect_based_on_role(request.user)

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                user = AuthService.authenticate_user(request, email, password)
                messages.success(request, f"Welcome back, {user.first_name}!")
                
                # Check remember me
                if not form.cleaned_data.get('remember_me'):
                    request.session.set_expiry(0) # expires on browser close
                
                return _redirect_based_on_role(user)
            except Exception as e:
                messages.error(request, str(e))
    else:
        form = LoginForm()

    return render(request, "authentication/login.html", {"form": form})


def register_view(request):
    """
    Renders registration view or processes new citizen signup.
    """
    if request.user.is_authenticated:
        return _redirect_based_on_role(request.user)

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                user = AuthService.register_user(first_name, last_name, email, password, role='Citizen')
                messages.success(request, "Account created successfully! You can now log in.")
                return redirect("authentication:login")
            except Exception as e:
                messages.error(request, str(e))
    else:
        form = RegistrationForm()

    return render(request, "authentication/register.html", {"form": form})


def logout_view(request):
    """
    Logs out active user session and redirects to login screen.
    """
    AuthService.logout_user(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("authentication:login")


def forgot_password_view(request):
    """
    Simulated forgot password page.
    """
    if request.method == "POST":
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            messages.success(
                request, 
                f"[SIMULATION] A password reset link has been dispatched to {email}. "
                "Check the terminal logs or proceed using reset endpoint."
            )
            print(f"--- [PASSWORD RESET MOCK] Reset request for email: {email} ---")
            print(f"Token Link: http://127.0.0.1:8000/auth/reset-password/?email={email}")
            print("-----------------------------------------------------------------")
            return render(request, "authentication/forgot_password.html", {
                "form": form, 
                "success": True,
                "reset_link": f"/auth/reset-password/?email={email}"
            })
    else:
        form = ForgotPasswordForm()
    
    return render(request, "authentication/forgot_password.html", {"form": form})


def reset_password_view(request):
    """
    Simulated reset password page.
    """
    email = request.GET.get('email', '')
    if request.method == "POST":
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            password = form.cleaned_data['password']
            # Find user and reset
            from django.contrib.auth.models import User
            try:
                user = User.objects.get(email=email)
                user.set_password(password)
                user.save()
                messages.success(request, "Password has been reset successfully! Please login with your new credentials.")
                return redirect("authentication:login")
            except User.DoesNotExist:
                messages.error(request, "Invalid or expired token link.")
    else:
        form = ResetPasswordForm()
        
    return render(request, "authentication/reset_password.html", {"form": form, "email": email})


def google_login_view(request):
    """
    Redirects user to Google OAuth simulation selector in development mode.
    """
    return render(request, "authentication/google_mock.html")


def google_callback_view(request):
    """
    Callback that processes simulated Google sign-in.
    """
    role = request.GET.get('role', 'Citizen')
    email = request.GET.get('email', '')
    first_name = request.GET.get('first_name', 'Google')
    last_name = request.GET.get('last_name', 'User')

    if not email:
        messages.error(request, "OAuth callback failed. Email address was not provided.")
        return redirect("authentication:login")
    
    try:
        user = GoogleService.authenticate_or_create_google_user(request, email, first_name, last_name)
        
        # Enforce selected role on profile
        profile = user.profile
        profile.role = role
        profile.save()
        
        messages.success(request, f"Google login successful! Welcome as {role}.")
        return _redirect_based_on_role(user)
    except Exception as e:
        messages.error(request, f"Google auth error: {str(e)}")
        return redirect("authentication:login")


@csrf_exempt
@login_required
def update_theme_api(request):
    """
    API endpoint to update user profile theme preference.
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            theme_name = data.get('theme', 'light')
            if theme_name in ['light', 'dark']:
                ProfileService.update_theme(request.user, theme_name)
                return JsonResponse({"success": True, "theme": theme_name})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=400)
    return JsonResponse({"success": False, "error": "Invalid request method"}, status=405)


def _redirect_based_on_role(user):
    """
    Utility method that redirects user based on profile role.
    """
    if hasattr(user, 'profile'):
        role = user.profile.role
        if role == 'Admin':
            return redirect("admin_panel:dashboard_index")
        elif role == 'Authority':
            return redirect("authority:dashboard_index")
    return redirect("citizen:index")

