from sqlalchemy import (
    Column, String, Text, JSON, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class ImagingReport(Base):
    __tablename__ = "imaging_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    modality = Column(String(32))
    study_datetime = Column(DateTime(timezone=True))
    finding_text = Column(Text)
    impression_text = Column(Text)
    dcm_reference = Column(Text)
    provenance = Column(JSON)
    fhir_path = Column(Text, default="Observation")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
