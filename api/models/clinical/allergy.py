from sqlalchemy import (
    Column, String, Text, JSON, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime


class Allergy(Base):
    __tablename__ = "allergy"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(String(128))
    substance = Column(Text)
    reaction = Column(Text)
    severity = Column(String(32))
    status = Column(String(32), default="active")
    provenance = Column(JSON)
    fhir_path = Column(Text, default="AllergyIntolerance")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)