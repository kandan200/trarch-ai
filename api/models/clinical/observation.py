from sqlalchemy import Column, String, Text, Float, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from database import Base
from datetime import datetime


class Observation(Base):
    __tablename__ = "observation"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patient.id", ondelete="CASCADE"), nullable=False)
    encounter_id = Column(UUID(as_uuid=True), ForeignKey("encounter.id", ondelete="SET NULL"))
    status = Column(String(32), nullable=False)
    category = Column(String(64))
    code = Column(Text, nullable=False)
    display = Column(Text)
    effective_datetime = Column(DateTime(timezone=True), default=datetime.utcnow)
    value_quantity = Column(Float)
    value_unit = Column(String(32))
    interpretation = Column(String(64))
    note = Column(Text)
    performer = Column(String(128))
    fhir_path = Column(Text, default="Observation")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)