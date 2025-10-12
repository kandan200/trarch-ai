from sqlalchemy import Column, String, Date, Text, JSON, TIMESTAMP, ForeignKey, Float
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base

class Patient(Base):
    __tablename__ = "patient"
    id = Column(String(128), primary_key=True)
    name = Column(Text)
    dob = Column(Date)
    gender = Column(String(16))

class Encounter(Base):
    __tablename__ = "encounter"
    id = Column(String(128), primary_key=True)
    patient_id = Column(String(128), ForeignKey("patient.id"))
    encounter_date = Column(TIMESTAMP)
    encounter_type = Column(String(64))
    reason = Column(Text)

class Document(Base):
    __tablename__ = "document"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(String(128), ForeignKey("patient.id"))
    encounter_id = Column(String(128), ForeignKey("encounter.id"))
    doc_type = Column(String(64))
    source_path = Column(Text)
    ocr_text = Column(Text)

class LabResult(Base):
    __tablename__ = "lab_result"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    test_name = Column(Text)
    loinc_code = Column(String(32))
    result_value = Column(Float)
    result_text = Column(Text)
    unit = Column(String(64))
    reference_range = Column(Text)
    abnormal_flag = Column(String(16))