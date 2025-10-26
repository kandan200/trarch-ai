from sqlalchemy import (
    Column, Text, JSON, DateTime, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class IngestionOutpatientReport(Base):
    __tablename__ = "ingestion_outpatient_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id"))
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id"))
    ingestion_document_id = Column(UUID(as_uuid=True), ForeignKey("ingestion_document.id"))
    chief_complaint = Column(Text)
    assessment = Column(Text)
    plan = Column(Text)
    follow_up = Column(Text)
    author_id = Column(UUID(as_uuid=True), ForeignKey("practitioner.id"))
    report_datetime = Column(DateTime(timezone=True))
    provenance = Column(JSON)
    fhir_path = Column(Text, default='Composition')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
