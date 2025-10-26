from sqlalchemy import (
    Column, String, Text, JSON, DateTime, Numeric, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class LabResult(Base):
    __tablename__ = "lab_result"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    diagnostic_report_id = Column(UUID(as_uuid=True), ForeignKey('diagnostic_report.id'))
    # extracted_note_id = Column(UUID(as_uuid=True))
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    test_name = Column(Text)
    loinc_code = Column(String(32))
    result_value = Column(Numeric)
    result_text = Column(Text)
    unit = Column(String(64))
    reference_range = Column(Text)
    abnormal_flag = Column(String(16))
    specimen_datetime = Column(DateTime(timezone=True))
    result_status = Column(String(32), default='final')
    provenance = Column(JSON)
    fhir_path = Column(Text, default='Observation')
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
