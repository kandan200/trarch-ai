from sqlalchemy import (
    Column, String, Text, JSON, DateTime, ForeignKey,
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base


class IngestionProcess(Base):
    __tablename__ = "ingestion_process"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ingestion_document_id = Column(UUID(as_uuid=True), ForeignKey("ingestion_document.id"))
    process_type = Column(String(64))
    model_name = Column(Text)
    model_version = Column(Text)
    parameters = Column(JSON)
    started_at = Column(DateTime(timezone=True))
    completed_at = Column(DateTime(timezone=True))
    status = Column(String(32), default='completed')
    log = Column(Text)


