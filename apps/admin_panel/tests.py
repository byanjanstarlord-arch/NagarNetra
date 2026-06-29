from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from apps.issues.models import Department
from apps.admin_panel.models import AuditLog
from apps.admin_panel.services.user_service import UserService
from apps.admin_panel.services.department_service import DepartmentService
from apps.admin_panel.services.system_service import SystemService

class AdminPanelTestCase(TestCase):
    def setUp(self):
        # 1. Create Admin user
        self.admin_user = User.objects.create_user(
            username="admin.test@nagarnetra.gov",
            email="admin.test@nagarnetra.gov",
            password="Password123!",
            first_name="Admin",
            last_name="One"
        )
        self.admin_profile = self.admin_user.profile
        self.admin_profile.role = "Admin"
        self.admin_profile.save()

        # 2. Create Citizen user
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

    def test_citizen_access_denied_to_admin(self):
        """
        Verify citizens are blocked from loading admin panel.
        """
        self.client.force_login(self.citizen_user)
        url = reverse("admin_panel:dashboard")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

    def test_admin_dashboard_loads(self):
        """
        Verify admin can load dashboard index.
        """
        self.client.force_login(self.admin_user)
        url = reverse("admin_panel:dashboard")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "admin/dashboard.html")

    def test_toggle_user_active_service(self):
        """
        Verify UserService suspends user and writes to audit logs.
        """
        UserService.toggle_user_active(
            user_id=self.citizen_user.id,
            active=False,
            admin_user=self.admin_user
        )

        updated_user = User.objects.get(id=self.citizen_user.id)
        self.assertFalse(updated_user.is_active)
        self.assertTrue(AuditLog.objects.filter(action__contains="Suspended User").exists())

    def test_department_management_service(self):
        """
        Verify DepartmentService creates, edits and deletes records with audit logging.
        """
        # Create
        dept = DepartmentService.create_department(
            name="Electricity Department",
            code="ELEC",
            description="Power maintenance",
            admin_user=self.admin_user
        )
        self.assertEqual(Department.objects.count(), 1)
        self.assertTrue(AuditLog.objects.filter(action__contains="Created Department").exists())

        # Edit
        DepartmentService.edit_department(
            dept_id=dept.id,
            name="Electricity & Power Dept",
            code="ELEC",
            description="Power grid",
            admin_user=self.admin_user
        )
        updated_dept = Department.objects.get(id=dept.id)
        self.assertEqual(updated_dept.name, "Electricity & Power Dept")

        # Delete
        DepartmentService.delete_department(dept.id, self.admin_user)
        self.assertEqual(Department.objects.count(), 0)
        self.assertTrue(AuditLog.objects.filter(action__contains="Deleted Department").exists())

    def test_system_service_telemetry(self):
        """
        Verify SystemService provides healthy parameters mapping.
        """
        health = SystemService.get_system_health()
        self.assertEqual(health["db_status"], "Healthy")
        self.assertTrue(len(health["python_version"]) > 0)

