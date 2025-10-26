from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class LabResultBase(BaseModel):
    diagnostic_report_id: Optional[UUID]
    patient_id: Optional[str]
    encounter_id: Optional[str]
    test_name: Optional[str]
    loinc_code: Optional[str]
    result_value: Optional[float]
    result_text: Optional[str]
    unit: Optional[str]
    reference_range: Optional[str]
    abnormal_flag: Optional[str]
    specimen_datetime: Optional[datetime]
    result_status: Optional[str] = "final"
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "Observation"
    created_at: Optional[datetime]

class LabResultCreate(LabResultBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class LabResultRead(LabResultBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }