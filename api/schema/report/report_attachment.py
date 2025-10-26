# schemas/report_attachment.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID

class ReportAttachmentBase(BaseModel):
    related_report_type: Optional[str] = None
    related_report_id: Optional[str] = None
    filename: Optional[str] = None
    s3_path: Optional[str] = None
    mime_type: Optional[str] = None
    fhir_path: Optional[str] = "Observation"

class ReportAttachmentCreate(ReportAttachmentBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ReportAttachmentRead(ReportAttachmentBase):
    id: UUID
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True  # replaces `orm_mode` in Pydantic v2