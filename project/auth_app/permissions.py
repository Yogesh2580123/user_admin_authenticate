from rest_framework import permissions

class IsAdminOrCreate(permissions.BasePermission):
    def has_permission(self, request, view):
        # GET, HEAD, OPTIONS sabko allow karo
        if request.method in permissions.SAFE_METHODS:
            return True
        # POST sirf authenticated users kar sakte hain
        if request.method == "POST":
            return request.user.is_authenticated
        # PUT, PATCH, DELETE sirf ADMIN kar sakta hai
        return request.user.is_authenticated and request.user.role == "ADMIN"

    def has_object_permission(self, request, view, obj):
        # Safe methods sab dekh sakte hain
        if request.method in permissions.SAFE_METHODS:
            return True
        # ADMIN sab par action le sakta hai
        if request.user.role == "ADMIN":
            return True
        # Normal user sirf apne hi record par action le sakta hai
        return obj.user == request.user
