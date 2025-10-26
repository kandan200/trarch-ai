from sqlalchemy import (
    Column, String, Text, JSON, DateTime, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database import Base
from datetime import datetime
class LabOrder(Base):
    __tablename__ = "lab_order"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(String(128), nullable=False)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id"))
    requester_id = Column(UUID(as_uuid=True), ForeignKey("practitioner.id"))
    order_datetime = Column(DateTime(timezone=True))
    priority = Column(String(32))
    status = Column(String(32), default='active')
    order_payload = Column(JSON)
    provenance = Column(JSON)
    fhir_path = Column(Text, default='ServiceRequest')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)