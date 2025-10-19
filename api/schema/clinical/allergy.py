from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel

class AllergyBase(BaseModel):
    patient_id: Optional[str]
    substance: Optional[str]
    reaction: Optional[str]
    severity: Optional[str]
    status: Optional[str] = "active"
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "AllergyIntolerance"
    created_at: Optional[datetime]

class AllergyCreate(AllergyBase):
    pass

class AllergyRead(AllergyBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }