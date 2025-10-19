from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel


class IngestionProcessBase(BaseModel):
    ingestion_document_id: Optional[UUID]
    process_type: Optional[str]
    model_name: Optional[str]
    model_version: Optional[str]
    parameters: Optional[Dict[str, Any]]
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    status: Optional[str] = "completed"
    log: Optional[str]

class IngestionProcessCreate(IngestionProcessBase):
    pass

class IngestionProcessRead(IngestionProcessBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }