from sqlalchemy import Column, String, Boolean, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum
from app.db.base_class import Base

class UserRole(str, enum.Enum):
    """User roles for RBAC"""
    ADMIN = "admin"
    SALESPERSON = "salesperson"

class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(15))
    role = Column(SQLEnum(UserRole), nullable=False, default=UserRole.SALESPERSON)
    is_active = Column(Boolean, default=True)
    
    def __repr__(self):
        return f"<User {self.email}>"
