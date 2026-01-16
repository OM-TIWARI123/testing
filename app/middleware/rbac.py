from fastapi import HTTPException, status
from typing import List
from app.models.user import UserRole

class RoleChecker:
    """Dependency to check if user has required role"""
    
    def __init__(self, allowed_roles: List[UserRole]):
        self.allowed_roles = allowed_roles
    
    def __call__(self, user: dict):
        """Check if user role is in allowed roles"""
        user_role = user.get("role")
        
        if user_role not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required roles: {[role.value for role in self.allowed_roles]}"
            )
        
        return user

# Pre-defined role checkers
require_admin = RoleChecker([UserRole.ADMIN])
require_salesperson = RoleChecker([UserRole.SALESPERSON, UserRole.ADMIN])
