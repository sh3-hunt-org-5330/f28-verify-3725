def require_admin(user):
    if user.role != "admin":
        raise PermissionError("admin only")
