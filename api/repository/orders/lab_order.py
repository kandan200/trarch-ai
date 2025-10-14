from sqlalchemy import (
    Column, String, Text, JSON, TIMESTAMP
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database import Base

class LabOrder(Base):
    __tablename__ = "lab_order"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(String(128), unique=True, nullable=False)
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    requester_id = Column(String(128))
    order_datetime = Column(TIMESTAMP)
    priority = Column(String(32))
    status = Column(String(32), default='active')
    order_payload = Column(JSON)
    provenance = Column(JSON)
    fhir_path = Column(Text, default='ServiceRequest')
    created_at = Column(TIMESTAMP)