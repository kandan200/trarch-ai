from sqlalchemy import (
    Column, Text, DateTime, JSON, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime


class IngestionMedicationReport(Base):
    __tablename__ = "ingestion_medication_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id"))
    ingestion_document_id = Column(UUID(as_uuid=True), ForeignKey("ingestion_document.id"))
    medication_name = Column(Text)
    dose = Column(Text)
    route = Column(Text)
    frequency = Column(Text)
    duration = Column(Text)
    prescribing_practitioner = Column(UUID(as_uuid=True), ForeignKey("practitioner.id"))
    report_text = Column(Text)
    provenance = Column(JSON)
    fhir_path = Column(Text, default='MedicationStatement')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
