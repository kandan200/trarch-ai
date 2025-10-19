from sqlalchemy import (
    Column, String, Text, TIMESTAMP, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base

class Encounter(Base):
    __tablename__ = "encounter"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    fhir_id = Column(String(128), unique=True)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    practitioner_id = Column(UUID(as_uuid=True), ForeignKey("practitioner.id"))
    encounter_datetime = Column(TIMESTAMP)
    encounter_type = Column(String(64))
    reason = Column(Text)
    status = Column(String(32), default="finished")
    created_at = Column(TIMESTAMP)