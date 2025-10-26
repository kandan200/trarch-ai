from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class FHIRResourceBase(BaseModel):
    resource_type: Optional[str]
    resource_id: Optional[str]
    source_table: Optional[str]
    source_record_id: Optional[UUID]
    fhir_json: Optional[Dict[str, Any]]
    created_at: Optional[datetime]

class FHIRResourceCreate(FHIRResourceBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class FHIRResourceRead(FHIRResourceBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }