from rest_framework import permissions


class IsAuthenticatedAndSeller(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method == permissions.SAFE_METHODS:
            return True
        if request.user and request.user.is_authenticated:
            if request.user.role == "seller":
                return True
