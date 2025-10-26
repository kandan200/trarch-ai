from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class ImagingReportBase(BaseModel):
    patient_id: Optional[str]
    encounter_id: Optional[str]
    modality: Optional[str]
    study_datetime: Optional[datetime]
    finding_text: Optional[str]
    impression_text: Optional[str]
    dcm_reference: Optional[str]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "Observation"
    created_at: Optional[datetime]

class ImagingReportCreate(ImagingReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ImagingReportRead(ImagingReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }