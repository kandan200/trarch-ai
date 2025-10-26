from datetime import date, datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class PatientBase(BaseModel):
    fhir_id: Optional[str]
    identifier: Optional[str]
    name: Optional[str]
    gender: Optional[str]
    birth_date: Optional[date]
    address: Optional[Dict[str, Any]]
    telecom: Optional[Dict[str, Any]]
    created_at: Optional[datetime]

class PatientCreate(PatientBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class PatientRead(PatientBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }