from sqlalchemy import (
    Column, String, Text, DateTime, JSON, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class IngestionImagingReport(Base):
    __tablename__ = "ingestion_imaging_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id"))
    ingestion_document_id = Column(UUID(as_uuid=True), ForeignKey("ingestion_document.id"))
    modality = Column(String(32))
    study_datetime = Column(DateTime(timezone=True))
    finding_text = Column(Text)
    impression_text = Column(Text)
    dcm_reference = Column(Text)
    provenance = Column(JSON)
    fhir_path = Column(Text, default='DiagnosticReport')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)