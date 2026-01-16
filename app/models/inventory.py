from sqlalchemy import Column, DateTime, ForeignKey, Numeric, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from app.db.base_class import Base

class Inventory(Base):
    __tablename__ = "inventory"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    store_id = Column(UUID(as_uuid=True), ForeignKey('stores.id', ondelete='CASCADE'), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey('products.id', ondelete='CASCADE'), nullable=False)
    total_weight_kg = Column(Numeric(10, 2), default=0)
    total_boxes = Column(Integer, default=0)
    total_pieces = Column(Integer, default=0)
    last_updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_updated_by = Column(UUID(as_uuid=True), ForeignKey('users.id'))
    
    # Relationships
    store = relationship("Store", backref="inventory_items")
    product = relationship("Product", backref="inventory_records")
    updated_by_user = relationship("User")
    
    def __repr__(self):
        return f"<Inventory store={self.store_id} product={self.product_id} kg={self.total_weight_kg}>"
