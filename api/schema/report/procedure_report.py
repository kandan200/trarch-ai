from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class ProcedureReportBase(BaseModel):
    procedure_order_id: Optional[UUID]
    performed_datetime: Optional[datetime]
    outcome_text: Optional[str]
    outcome_code: Optional[str]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "Observation"
    created_at: Optional[datetime]

class ProcedureReportCreate(ProcedureReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ProcedureReportRead(ProcedureReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }