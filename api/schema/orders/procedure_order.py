from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel

class ProcedureOrderBase(BaseModel):
    order_id: Optional[str]
    patient_id: Optional[str]
    encounter_id: Optional[str]
    procedure_code: Optional[str]
    procedure_text: Optional[str]
    requested_datetime: Optional[datetime]
    status: Optional[str] = "requested"
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "ServiceRequest"
    created_at: Optional[datetime]

class ProcedureOrderCreate(ProcedureOrderBase):
    pass

class ProcedureOrderRead(ProcedureOrderBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }