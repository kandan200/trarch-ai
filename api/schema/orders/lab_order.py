from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel

class LabOrderBase(BaseModel):
    order_id: Optional[str]
    patient_id: Optional[str]
    encounter_id: Optional[str]
    requester_id: Optional[str]
    order_datetime: Optional[datetime]
    priority: Optional[str]
    status: Optional[str] = "active"
    order_payload: Optional[Dict[str, Any]]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "ServiceRequest"
    created_at: Optional[datetime]

class LabOrderCreate(LabOrderBase):
    pass

class LabOrderRead(LabOrderBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }