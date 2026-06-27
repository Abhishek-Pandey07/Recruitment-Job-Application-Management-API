from rest_framework.permissions import BasePermission

class IsRecruiter(BasePermission):
    def has_permissions(self, request, view):
        return (
            request.user.is_authenticated
            and
            request.user.role=='recruiter'
            )
