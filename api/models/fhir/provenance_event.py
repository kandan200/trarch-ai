from sqlalchemy import (
    Column, String, JSON, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database import Base
from datetime import datetime

class ProvenanceEvent(Base):
    __tablename__ = "provenance_event"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    target_resource = Column(String(64))
    target_id = Column(UUID(as_uuid=True))
    activity = Column(String(128))
    agent = Column(JSON)
    recorded = Column(DateTime(timezone=True), default=datetime.utcnow)
    details = Column(JSON)