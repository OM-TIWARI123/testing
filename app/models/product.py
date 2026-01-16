from sqlalchemy import Column, String, Boolean, DateTime, Integer, Numeric
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime
from app.db.base_class import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_name = Column(String(255), nullable=False)
    description = Column(String)
    unit_type = Column(String(50), nullable=False)  # 'kg', 'box', 'piece'
    box_weight_kg = Column(Numeric(10, 2), nullable=True)  # weight per box if applicable
    min_stock_threshold = Column(Integer, default=0)  # for low stock alerts
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Product {self.product_name}>"
