from rest_framework import permissions
from .models import User

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == User.Role.ADMIN
    
    
class ISDriver(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == User.Role.DRIVER
    
class IsShipmentOwnerOrAdmin(permissions.BasePermission):
    def has_permission(self, request, view, obj):
        if request.user.role == User.Role.ADMIN:
            return True
        return obj.customer == request.user or obj.driver == request.user
    
    def has_permission(self, request, views):
        return request.user and request.user.is_authenticated 
    
    def has_object_permission(self, request, view, obj):
        if request.user.role == User.Role.ADMIN:
            return True
        return super().has_object_permission(request, view, obj)