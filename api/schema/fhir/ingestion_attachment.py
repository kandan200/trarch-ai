from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field

class IngestionAttachmentBase(BaseModel):
    parent_resource: Optional[str]
    parent_id: Optional[UUID]
    file_name: Optional[str]
    storage_uri: Optional[str]
    mime_type: Optional[str]
    size_bytes: Optional[int]
    hash: Optional[str]
    created_at: Optional[datetime]

class IngestionAttachmentCreate(IngestionAttachmentBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class IngestionAttachmentRead(IngestionAttachmentBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }