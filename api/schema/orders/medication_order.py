from datetime import date, datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel

class MedicationOrderBase(BaseModel):
    order_id: Optional[str]
    patient_id: Optional[str]
    encounter_id: Optional[str]
    medication_name: Optional[str]
    dose: Optional[str]
    route: Optional[str]
    frequency: Optional[str]
    start_date: Optional[date]
    end_date: Optional[date]
    status: Optional[str] = "active"
    ndc_code: Optional[str]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "MedicationRequest"
    created_at: Optional[datetime]

class MedicationOrderCreate(MedicationOrderBase):
    pass

class MedicationOrderRead(MedicationOrderBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }