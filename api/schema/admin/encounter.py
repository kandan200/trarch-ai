from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel

class EncounterBase(BaseModel):
    fhir_id: Optional[str]
    patient_id: Optional[UUID]
    practitioner_id: Optional[UUID]
    encounter_datetime: Optional[datetime]
    encounter_type: Optional[str]
    reason: Optional[str]
    status: Optional[str] = "finished"
    created_at: Optional[datetime]

class EncounterCreate(EncounterBase):
    pass

class EncounterRead(EncounterBase):
    id: UUID
    
    model_config = {
        "from_attributes": True
    }