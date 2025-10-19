from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class ObservationBase(BaseModel):
    patient_id: UUID
    encounter_id: Optional[UUID]
    status: str
    category: Optional[str]
    code: str
    display: Optional[str]
    effective_datetime: Optional[datetime]
    value_quantity: Optional[float]
    value_unit: Optional[str]
    interpretation: Optional[str]
    note: Optional[str]
    performer: Optional[str]

class ObservationCreate(ObservationBase):
    pass

class ObservationOut(ObservationBase):
    id: UUID
    created_at: datetime

    model_config = {
        "from_attributes": True
    }