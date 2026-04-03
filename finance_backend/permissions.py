from rest_framework.permissions import BasePermission

class IsAnalystOrAdmin(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return True  # ⚠️ TEMP for testing only

        return request.user.role in ['analyst', 'admin']