from sqlalchemy import Column, String, Text, Float, TIMESTAMP, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from database import Base

class Condition(Base):
    __tablename__ = "condition"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id", ondelete="CASCADE"), nullable=False)
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id", ondelete="SET NULL"))
    clinical_status = Column(String(32))
    verification_status = Column(String(32))
    category = Column(String(64))
    code = Column(Text, nullable=False)
    display = Column(Text)
    onset_date = Column(TIMESTAMP)
    abatement_date = Column(TIMESTAMP)
    severity = Column(String(32))
    recorded_by = Column(String(128))
    note = Column(Text)
    fhir_path = Column(Text, default="Condition")
    created_at = Column(TIMESTAMP, server_default=func.now())