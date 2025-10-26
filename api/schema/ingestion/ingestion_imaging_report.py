from datetime import date, datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class IngestionImagingReportBase(BaseModel):
    patient_id: Optional[UUID]
    encounter_id: Optional[UUID]
    ingestion_document_id: Optional[UUID]
    modality: Optional[str]
    study_datetime: Optional[datetime]
    finding_text: Optional[str]
    impression_text: Optional[str]
    dcm_reference: Optional[str]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "DiagnosticReport"
    created_at: Optional[datetime]

class IngestionImagingReportCreate(IngestionImagingReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class IngestionImagingReportRead(IngestionImagingReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }