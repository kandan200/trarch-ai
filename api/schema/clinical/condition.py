from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID

class ConditionBase(BaseModel):
    patient_id: UUID
    encounter_id: Optional[UUID]
    clinical_status: Optional[str]
    verification_status: Optional[str]
    category: Optional[str]
    code: str
    display: Optional[str]
    onset_date: Optional[datetime]
    abatement_date: Optional[datetime]
    severity: Optional[str]
    recorded_by: Optional[str]
    note: Optional[str]

class ConditionCreate(ConditionBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ConditionOut(ConditionBase):
    id: UUID
    created_at: datetime

    model_config = {
        "from_attributes": True
    }