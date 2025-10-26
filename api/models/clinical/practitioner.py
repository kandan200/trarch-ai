from sqlalchemy import (
    Column, String, Text, JSON, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class Practitioner(Base):
    __tablename__ = "practitioner"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    fhir_id = Column(String(128), unique=True)
    name = Column(Text)
    role = Column(Text)
    identifier = Column(Text)
    telecom = Column(JSON)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)