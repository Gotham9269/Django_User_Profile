from rest_framework.permissions import BasePermission

class IsManager(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'manager'
class IsTrainee(BasePermission):    
    def has_permission(self, request, view):
        return request.user.role == 'trainee'
class IsTA(BasePermission):    
    def has_permission(self, request, view):
        return request.user.role == 'ta'
