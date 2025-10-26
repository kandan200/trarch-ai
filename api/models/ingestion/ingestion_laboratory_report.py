from sqlalchemy import (
    Column, String, Text, DateTime, JSON, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class IngestionLaboratoryReport(Base):
    __tablename__ = "ingestion_laboratory_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id"))
    ingestion_document_id = Column(UUID(as_uuid=True), ForeignKey("ingestion_document.id"))
    source_lab = Column(Text)
    accession_number = Column(String(128))
    report_date = Column(DateTime(timezone=True))
    report_text = Column(Text)
    report_json = Column(JSON)
    provenance = Column(JSON)
    fhir_path = Column(Text, default='DiagnosticReport')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)