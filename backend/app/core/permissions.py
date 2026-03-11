from enum import Enum
from functools import wraps
from typing import Callable

from fastapi import HTTPException, status


class Role(str, Enum):
    SUPER_ADMIN = "super_admin"
    DIRECTOR = "director"
    MANAGER = "manager"
    FINANCE = "finance"


ROLE_PERMISSIONS: dict[Role, list[str] | list] = {
    Role.SUPER_ADMIN: ["*"],
    Role.DIRECTOR: [
        "dashboard:read", "capacity:read", "capacity:write",
        "forecast:read", "forecast:run", "scenarios:read", "scenarios:create",
        "costs:read", "costs:approve", "alerts:read", "alerts:manage",
        "reports:read", "reports:create", "users:read", "settings:read",
        "settings:write", "integrations:read", "ai:read",
    ],
    Role.MANAGER: [
        "dashboard:read", "capacity:read", "capacity:write",
        "forecast:read", "forecast:run", "scenarios:read", "scenarios:create",
        "alerts:read", "reports:read", "reports:create", "ai:read",
    ],
    Role.FINANCE: [
        "dashboard:read", "capacity:read",
        "costs:read", "costs:approve",
        "reports:read", "reports:create", "ai:read",
    ],
}


def has_permission(role: str, permission: str) -> bool:
    try:
        user_role = Role(role)
    except ValueError:
        return False

    permissions = ROLE_PERMISSIONS.get(user_role, [])
    if "*" in permissions:
        return True
    return permission in permissions


def require_permission(permission: str) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, current_user=None, **kwargs):
            if current_user is None:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
            if not has_permission(current_user.role, permission):
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permissions")
            return await func(*args, current_user=current_user, **kwargs)
        return wrapper
    return decorator
