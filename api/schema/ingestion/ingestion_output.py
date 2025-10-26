from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field


class IngestionOutputBase(BaseModel):
    ingestion_process_id: Optional[UUID]
    raw_text: Optional[str]
    structured_json: Optional[Dict[str, Any]]
    confidence_score: Optional[float]
    validated: Optional[bool] = False
    created_at: Optional[datetime]

class IngestionOutputCreate(IngestionOutputBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class IngestionOutputRead(IngestionOutputBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }