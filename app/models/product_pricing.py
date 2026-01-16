from sqlalchemy import Column, DateTime, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from app.db.base_class import Base

class ProductPricing(Base):
    __tablename__ = "product_pricing"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey('products.id', ondelete='CASCADE'), nullable=False)
    min_price_per_kg = Column(Numeric(10, 2), nullable=False)
    max_price_per_kg = Column(Numeric(10, 2), nullable=False)
    effective_from = Column(DateTime, default=datetime.utcnow)
    effective_to = Column(DateTime, nullable=True)  # NULL means currently active
    created_by = Column(UUID(as_uuid=True), ForeignKey('users.id'))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    product = relationship("Product", backref="pricing_history")
    creator = relationship("User")
    
    def __repr__(self):
        return f"<ProductPricing product={self.product_id} range={self.min_price_per_kg}-{self.max_price_per_kg}>"
