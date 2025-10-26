from sqlalchemy import (
    Column, String, DateTime, BigInteger, Text
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database import Base
from datetime import datetime

class IngestionAttachment(Base):
    __tablename__ = "ingestion_attachment"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    parent_resource = Column(String(64))
    parent_id = Column(UUID(as_uuid=True))
    file_name = Column(Text)
    storage_uri = Column(Text)
    mime_type = Column(String(64))
    size_bytes = Column(BigInteger)
    hash = Column(Text)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)