from sqlalchemy import (
    Column, String, Text, JSON, DateTime, Date
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class MedicationOrder(Base):
    __tablename__ = "medication_order"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(String(128))
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    medication_name = Column(Text)
    dose = Column(Text)
    route = Column(Text)
    frequency = Column(Text)
    start_date = Column(Date)
    end_date = Column(Date)
    status = Column(String(32), default="active")
    ndc_code = Column(String(32))
    provenance = Column(JSON)
    fhir_path = Column(Text, default="MedicationRequest")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)