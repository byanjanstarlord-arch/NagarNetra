from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from apps.issues.models import Issue, Location

class CitizenTestCase(TestCase):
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
        self.client.force_login(self.user)

    def test_dashboard_view_loads(self):
        """
        Verify dashboard views loads successfully.
        """
        url = reverse("citizen:dashboard")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "citizen/dashboard.html")

    def test_reports_view_loads(self):
        """
        Verify reports view loads.
        """
        url = reverse("citizen:reports")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "citizen/reports.html")

    def test_nearby_view_loads(self):
        """
        Verify nearby map view loads.
        """
        url = reverse("citizen:nearby")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "citizen/nearby.html")

    def test_notifications_view_loads(self):
        """
        Verify notifications feed loads.
        """
        url = reverse("citizen:notifications")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "citizen/notifications.html")
