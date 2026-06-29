from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.urls import reverse
from apps.authentication.models import Profile
from apps.authentication.services.auth_service import AuthService
from apps.authentication.forms import RegistrationForm

class AuthenticationTestCase(TestCase):
    def setUp(self):
        # Create standard test citizen user
        self.user = User.objects.create_user(
            username="citizen.test@nagarnetra.gov",
            email="citizen.test@nagarnetra.gov",
            password="Password123!",
            first_name="Ramesh",
            last_name="Kumar"
        )
        self.profile = self.user.profile
        self.profile.role = "Citizen"
        self.profile.save()

    def test_profile_auto_creation_signal(self):
        """
        Tests that user creation automatically triggers Profile instance generation.
        """
        new_user = User.objects.create_user(
            username="new.user@test.com",
            email="new.user@test.com",
            password="Password123!"
        )
        self.assertTrue(Profile.objects.filter(user=new_user).exists())
        self.assertEqual(new_user.profile.role, "Citizen")

    def test_auth_service_registration(self):
        """
        Tests AuthService user registration layer.
        """
        user = AuthService.register_user(
            first_name="Alok",
            last_name="Patnaik",
            email="alok.test@nagarnetra.gov",
            password="StrongPassword99!",
            role="Authority"
        )
        self.assertEqual(user.first_name, "Alok")
        self.assertEqual(user.profile.role, "Authority")

    def test_auth_service_conflict_email(self):
        """
        Tests registration email conflicts validation.
        """
        with self.assertRaises(ValidationError):
            AuthService.register_user(
                first_name="Duplicate",
                last_name="User",
                email="citizen.test@nagarnetra.gov",
                password="StrongPassword99!"
            )

    def test_password_complexity_validation(self):
        """
        Tests password strength form rules.
        """
        # Weak password (no upper case)
        form_data = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'valid@gmail.com',
            'password': 'password123!',
            'confirm_password': 'password123!',
            'accept_terms': True
        }
        form = RegistrationForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('password', form.errors)
        
        # Weak password (under 8 chars)
        form_data['password'] = 'Pw1!'
        form_data['confirm_password'] = 'Pw1!'
        form = RegistrationForm(data=form_data)
        self.assertFalse(form.is_valid())

        # Strong valid password
        form_data['password'] = 'StrongP@ss123'
        form_data['confirm_password'] = 'StrongP@ss123'
        form = RegistrationForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_login_view_loads(self):
        """
        Verify login view route renders login templates.
        """
        url = reverse("authentication:login")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "authentication/login.html")

    def test_register_view_loads(self):
        """
        Verify register view route renders register templates.
        """
        url = reverse("authentication:register")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "authentication/register.html")
