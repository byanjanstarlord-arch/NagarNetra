from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from django.core.exceptions import PermissionDenied

from apps.issues.models import Issue, Location, Department, Resolution
from apps.authority.services.dashboard_service import DashboardService
from apps.authority.services.assignment_service import AssignmentService
from apps.authority.services.resolution_service import ResolutionService

class AuthorityTestCase(TestCase):
    def setUp(self):
        # 1. Create a department
        self.dept = Department.objects.create(
            name="Public Works Dept (PWD)",
            code="PWD"
        )
        self.other_dept = Department.objects.create(
            name="Sanitation",
            code="SAN"
        )

        # 2. Create Officer user
        self.officer_user = User.objects.create_user(
            username="officer.test@nagarnetra.gov",
            email="officer.test@nagarnetra.gov",
            password="Password123!",
            first_name="Alok",
            last_name="Mishra"
        )
        self.officer_profile = self.officer_user.profile
        self.officer_profile.role = "Officer"
        self.officer_profile.department = self.dept
        self.officer_profile.save()

        # 3. Create citizen user
        self.citizen_user = User.objects.create_user(
            username="citizen.test@gmail.com",
            email="citizen.test@gmail.com",
            password="Password123!",
            first_name="Ramesh",
            last_name="Kumar"
        )
        self.citizen_profile = self.citizen_user.profile
        self.citizen_profile.role = "Citizen"
        self.citizen_profile.save()

        # 4. Create location
        self.loc = Location.objects.create(
            latitude=20.2961,
            longitude=85.8245,
            formatted_address="Saheed Nagar, Bhubaneswar"
        )

        # 5. Create PWD Issue
        self.issue = Issue.objects.create(
            citizen=self.citizen_user,
            location=self.loc,
            department=self.dept,
            title="Large pothole near circle",
            description="Hazardous hole",
            category="Road Damage",
            status="Submitted",
            severity=7.5
        )

    def test_citizen_access_denied_to_dashboard(self):
        """
        Verify standard citizen accounts get PermissionDenied when hitting authority portal.
        """
        self.client.force_login(self.citizen_user)
        url = reverse("authority:dashboard")
        response = self.client.get(url)
        # Should raise permission error (usually redirects to login or returns 403 in test client depending on settings)
        self.assertEqual(response.status_code, 403)

    def test_officer_dashboard_loads(self):
        """
        Verify department officer can load their dashboard index.
        """
        self.client.force_login(self.officer_user)
        url = reverse("authority:dashboard")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "authority/dashboard.html")

    def test_officer_cannot_view_unauthorized_department(self):
        """
        Verify officer is blocked from viewing another department's ticket.
        """
        # Change officer department to SAN
        self.officer_profile.department = self.other_dept
        self.officer_profile.save()

        self.client.force_login(self.officer_user)
        url = reverse("authority:issue_details", kwargs={"issue_id": self.issue.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

    def test_assign_officer_operation(self):
        """
        Verify AssignmentService sets officer, transitions status, and adds logs.
        """
        # Perform assignment
        AssignmentService.assign_officer(
            issue_id=self.issue.id,
            officer_id=self.officer_user.id,
            assigned_by=self.officer_user
        )
        
        updated_issue = Issue.objects.get(id=self.issue.id)
        self.assertEqual(updated_issue.assigned_officer, self.officer_user)
        self.assertEqual(updated_issue.status, 'Assigned')
        self.assertTrue(updated_issue.history.filter(status='Assigned').exists())


    def test_resolve_issue_operation(self):
        """
        Verify ResolutionService records notes, completion times, and updates status.
        """
        ResolutionService.resolve_issue(
            issue_id=self.issue.id,
            notes="Pothole filled with dry asphalt mixture.",
            resolved_by=self.officer_user
        )

        updated_issue = Issue.objects.get(id=self.issue.id)
        self.assertEqual(updated_issue.status, 'Resolved')
        self.assertIsNotNone(updated_issue.resolved_at)
        self.assertTrue(Resolution.objects.filter(issue=updated_issue).exists())
        self.assertEqual(updated_issue.resolution.resolution_notes, "Pothole filled with dry asphalt mixture.")
