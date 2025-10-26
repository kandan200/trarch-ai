from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class AllergyBase(BaseModel):
    patient_id: Optional[str]
    substance: Optional[str]
    reaction: Optional[str]
    severity: Optional[str]
    status: Optional[str] = "active"
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "AllergyIntolerance"

class AllergyCreate(AllergyBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AllergyRead(AllergyBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }