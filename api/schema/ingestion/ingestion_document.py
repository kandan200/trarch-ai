from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel

class IngestionDocumentBase(BaseModel):
    source_path: Optional[str]
    file_name: Optional[str]
    mime_type: Optional[str]
    ingest_method: Optional[str]
    uploader_id: Optional[str]
    document_category: Optional[str]
    received_at: Optional[datetime]
    status: Optional[str] = "pending"
    notes: Optional[str]

class IngestionDocumentCreate(IngestionDocumentBase):
    pass

class IngestionDocumentRead(IngestionDocumentBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }