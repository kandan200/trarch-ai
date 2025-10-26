from sqlalchemy import (
    Column, String, Text, JSON, DateTime, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class ProcedureOrder(Base):
    __tablename__ = "procedure_order"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(String(128))
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id"))
    procedure_code = Column(String(64))
    procedure_text = Column(Text)
    requested_datetime = Column(DateTime(timezone=True), default=datetime.utcnow)
    status = Column(String(32), default="requested")
    provenance = Column(JSON)
    fhir_path = Column(Text, default="ServiceRequest")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)