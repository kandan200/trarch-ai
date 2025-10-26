from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class IngestionLaboratoryReportBase(BaseModel):
    patient_id: Optional[UUID]
    encounter_id: Optional[UUID]
    ingestion_document_id: Optional[UUID]
    source_lab: Optional[str]
    accession_number: Optional[str]
    report_date: Optional[datetime]
    report_text: Optional[str]
    report_json: Optional[Dict[str, Any]]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "DiagnosticReport"
    created_at: Optional[datetime]

class IngestionLaboratoryReportCreate(IngestionLaboratoryReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class IngestionLaboratoryReportRead(IngestionLaboratoryReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }