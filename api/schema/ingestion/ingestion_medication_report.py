from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field


class IngestionMedicationReportBase(BaseModel):
    patient_id: Optional[UUID]
    encounter_id: Optional[UUID]
    ingestion_document_id: Optional[UUID]
    medication_name: Optional[str]
    dose: Optional[str]
    route: Optional[str]
    frequency: Optional[str]
    duration: Optional[str]
    prescribing_practitioner: Optional[UUID]
    report_text: Optional[str]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "MedicationStatement"
    created_at: Optional[datetime]

class IngestionMedicationReportCreate(IngestionMedicationReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class IngestionMedicationReportRead(IngestionMedicationReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }