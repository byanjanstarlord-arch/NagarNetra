from apps.issues.models import Department
from apps.admin_panel.models import AuditLog
from django.contrib.auth.models import User

class DepartmentService:
    @staticmethod
    def create_department(name: str, code: str, description: str, admin_user: User) -> Department:
        """
        Creates a new municipal department.
        """
        dept = Department.objects.create(
            name=name,
            code=code,
            description=description
        )

        AuditLog.objects.create(
            admin=admin_user,
            action=f"Created Department {dept.name} ({dept.code})",
            module="Department Management",
            target_id=str(dept.id)
        )
        return dept

    @staticmethod
    def edit_department(dept_id: str, name: str, code: str, description: str, admin_user: User) -> Department:
        """
        Modifies department details.
        """
        dept = Department.objects.get(id=dept_id)
        dept.name = name
        dept.code = code
        dept.description = description
        dept.save()

        AuditLog.objects.create(
            admin=admin_user,
            action=f"Edited Department {dept.name}",
            module="Department Management",
            target_id=str(dept.id)
        )
        return dept

    @staticmethod
    def delete_department(dept_id: str, admin_user: User) -> None:
        """
        Removes a department.
        """
        dept = Department.objects.get(id=dept_id)
        dept_name = dept.name
        dept.delete()

        AuditLog.objects.create(
            admin=admin_user,
            action=f"Deleted Department {dept_name}",
            module="Department Management",
            target_id=dept_id
        )
