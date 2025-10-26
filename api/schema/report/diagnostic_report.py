from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class DiagnosticReportBase(BaseModel):
    report_id: Optional[str]
    patient_id: Optional[str]
    encounter_id: Optional[str]
    source_lab: Optional[str]
    accession_number: Optional[str]
    report_date: Optional[datetime]
    report_text: Optional[str]
    report_json: Optional[Dict[str, Any]]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "DiagnosticReport"
    created_at: Optional[datetime]

class DiagnosticReportCreate(DiagnosticReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class DiagnosticReportRead(DiagnosticReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }