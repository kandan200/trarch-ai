from sqlalchemy import (
    Column, String, Text, JSON, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database import Base
from datetime import datetime

class DiagnosticReport(Base):
    __tablename__ = "diagnostic_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    report_id = Column(String(128), unique=True, nullable=False)
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    source_lab = Column(String(256))
    accession_number = Column(String(128))
    report_date = Column(DateTime(timezone=True))
    report_text = Column(Text)
    report_json = Column(JSON)
    document_id = Column(UUID(as_uuid=True))
    provenance = Column(JSON)
    fhir_path = Column(Text, default='DiagnosticReport')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
