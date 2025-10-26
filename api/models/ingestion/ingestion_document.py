from sqlalchemy import (
    Column, String, Text, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base


class IngestionDocument(Base):
    __tablename__ = "ingestion_document"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_path = Column(Text)
    file_name = Column(Text)
    mime_type = Column(String(64))
    ingest_method = Column(String(64))
    uploader_id = Column(String(128))
    document_category = Column(String(64))
    received_at = Column(DateTime(timezone=True))
    status = Column(String(32), default='pending')
    notes = Column(Text)