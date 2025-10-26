from sqlalchemy import (
    Column, Text, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base
from datetime import datetime


class ReportAttachment(Base):
    __tablename__ = "report_attachment"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    related_report_type = Column(Text)
    related_report_id = Column(Text)
    filename = Column(Text)
    s3_path = Column(Text)
    mime_type = Column(Text)
    fhir_path = Column(Text, default="Observation")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
