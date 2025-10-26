from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class PractitionerBase(BaseModel):
    fhir_id: Optional[str]
    name: Optional[str]
    role: Optional[str]
    identifier: Optional[str]
    telecom: Optional[Dict[str, Any]]
    created_at: Optional[datetime]

class PractitionerCreate(PractitionerBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class PractitionerRead(PractitionerBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }