from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID
from pydantic import BaseModel, Field

class IngestionOutpatientReportBase(BaseModel):
    encounter_id: Optional[UUID]
    patient_id: Optional[UUID]
    ingestion_document_id: Optional[UUID]
    chief_complaint: Optional[str]
    assessment: Optional[str]
    plan: Optional[str]
    follow_up: Optional[str]
    author_id: Optional[UUID]
    report_datetime: Optional[datetime]
    provenance: Optional[Dict[str, Any]]
    fhir_path: Optional[str] = "Composition"
    created_at: Optional[datetime]

class IngestionOutpatientReportCreate(IngestionOutpatientReportBase):
    created_at: datetime = Field(default_factory=datetime.utcnow)

class IngestionOutpatientReportRead(IngestionOutpatientReportBase):
    id: UUID
    model_config = {
        "from_attributes": True
    }