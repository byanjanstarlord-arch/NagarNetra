from django.contrib.auth.models import User
from apps.admin_panel.models import AuditLog

class UserService:
    @staticmethod
    def toggle_user_active(user_id: str, active: bool, admin_user: User) -> User:
        """
        Suspends or activates a user.
        """
        user = User.objects.get(id=user_id)
        user.is_active = active
        user.save()

        action = "Activated User" if active else "Suspended User"
        AuditLog.objects.create(
            admin=admin_user,
            action=f"{action} {user.username}",
            module="User Management",
            target_id=str(user.id)
        )
        return user

    @staticmethod
    def update_user_role(user_id: str, role: str, department_id: str = None, admin_user: User = None) -> User:
        """
        Updates the profile role and department.
        """
        user = User.objects.get(id=user_id)
        profile = user.profile
        profile.role = role
        
        if department_id:
            from apps.issues.models import Department
            profile.department = Department.objects.get(id=department_id)
        else:
            profile.department = None
            
        profile.save()

        AuditLog.objects.create(
            admin=admin_user,
            action=f"Updated role of {user.username} to {role}",
            module="User Management",
            target_id=str(user.id)
        )
        return user
