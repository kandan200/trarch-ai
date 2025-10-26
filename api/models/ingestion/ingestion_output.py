from sqlalchemy import (
    Column, Text, JSON, DateTime, ForeignKey, Boolean, Numeric
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime

class IngestionOutput(Base):
    __tablename__ = "ingestion_output"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ingestion_process_id = Column(UUID(as_uuid=True), ForeignKey("ingestion_process.id"))
    raw_text = Column(Text)
    structured_json = Column(JSON)
    confidence_score = Column(Numeric(5, 2))
    validated = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
