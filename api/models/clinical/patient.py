from sqlalchemy import (
    Column, String, Text, Date, JSON, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime


class Patient(Base):
    __tablename__ = "patient"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    fhir_id = Column(String(128), unique=True)
    identifier = Column(Text)
    name = Column(Text)
    gender = Column(String(16))
    birth_date = Column(Date)
    address = Column(JSON)
    telecom = Column(JSON)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
