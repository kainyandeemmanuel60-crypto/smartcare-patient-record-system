
class AuthService:
    """Controls access permissions for SmartCare user roles."""

    ROLE_PERMISSIONS = {
        "Admin": {
            "view_patients",
            "register_patients",
            "view_medical_records",
            "manage_medical_records",
            "view_appointments",
            "manage_appointments",
            "view_staff",
            "manage_staff",
            "view_reports",
            "manage_users"
        },

        "Doctor": {
            "view_patients",
            "view_medical_records",
            "manage_medical_records",
            "view_appointments",
            "manage_appointments",
            "view_reports"
        },

        "Nurse": {
            "view_patients",
            "view_medical_records",
            "view_appointments"
        },

        "Receptionist": {
            "view_patients",
            "register_patients",
            "view_appointments",
            "manage_appointments"
        }
    }

    def get_permissions(self, user):
        """Return permissions belonging to the signed-in user."""

        if not user:
            return set()

        role = user.get("role", "")

        return self.ROLE_PERMISSIONS.get(role, set()).copy()

    def has_permission(self, user, permission):
        """Check whether a user has a particular permission."""

        permissions = self.get_permissions(user)

        return permission in permissions

    def require_permission(self, user, permission):
        """Reject an operation when permission is missing."""

        if not self.has_permission(user, permission):
            raise PermissionError(
                "Access denied. You do not have permission "
                "to perform this operation."
            )

        return True

    def get_role_permissions(self, role):
        """Return permissions assigned to a particular role."""

        return self.ROLE_PERMISSIONS.get(role, set()).copy()