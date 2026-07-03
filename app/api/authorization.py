import logging
from typing import List
from fastapi import HTTPException, status, Depends
from app.api.dependencies import get_current_user
from app.schemas.response import UserSchema

logger = logging.getLogger(__name__)

class RoleChecker:
    """Enforces role-based permissions at the FastAPI router dependency layer."""
    def __init__(self, allowed_roles: List[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: UserSchema = Depends(get_current_user)) -> UserSchema:
        if user.role not in self.allowed_roles:
            logger.warning(
                f"Unauthorized action attempted by user {user.id} "
                f"with role: {user.role}. Required roles: {self.allowed_roles}"
            )
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to execute this operation."
            )
        return user

# Convenience instantiations
require_admin = RoleChecker(["admin"])
require_standard_user = RoleChecker(["admin", "user"])
