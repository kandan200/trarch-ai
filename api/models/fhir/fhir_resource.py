from sqlalchemy import (
    Column, String, DateTime, JSON
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime


class FHIRResource(Base):
    __tablename__ = "fhir_resource"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    resource_type = Column(String(64), nullable=False)
    resource_id = Column(String(128))
    source_table = Column(String(128))
    source_record_id = Column(UUID(as_uuid=True))
    fhir_json = Column(JSON)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    last_updated_at = Column(DateTime(timezone=True), default=datetime.utcnow)