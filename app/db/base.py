# Import Base from base_class
from app.db.base_class import Base

# Import all models here for Alembic
from app.models.user import User  # noqa

# This makes Base available when you import from app.db.base
__all__ = ["Base"]
