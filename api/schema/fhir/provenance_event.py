from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel,Field

class ProvenanceEventBase(BaseModel):
    target_resource: Optional[str]
    target_id: Optional[UUID]
    activity: Optional[str]
    agent: Optional[Dict[str, Any]]
    recorded: Optional[datetime]
    details: Optional[Dict[str, Any]]

class ProvenanceEventCreate(ProvenanceEventBase):
    pass
    # recorded: datetime = Field(default_factory=datetime.utcnow)

class ProvenanceEventRead(ProvenanceEventBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }