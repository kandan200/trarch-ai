# api/schemas/ingestion.py

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class LabResultItem(BaseModel):
    test_name: str
    result_value: Optional[float] = None
    result_text: Optional[str] = None
    unit: Optional[str] = None
    reference_range: Optional[str] = None
    abnormal_flag: Optional[str] = None
    specimen_datetime: Optional[datetime] = None
    loinc_code: Optional[str] = None

class MedicationItem(BaseModel):
    medication_name: str
    dose: Optional[str]
    route: Optional[str]
    frequency: Optional[str]
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    status: Optional[str] = "active"

class AllergyItem(BaseModel):
    substance: str
    reaction: Optional[str]
    severity: Optional[str]
    status: Optional[str] = "active"

class StructuredNoteIngestion(BaseModel):
    patient_id: str
    encounter_id: Optional[str]
    doc_type: str
    source_path: Optional[str]
    ocr_text: Optional[str]
    extracted_sections: Dict[str, Any]  # Raw JSON from the model
    labs: Optional[List[LabResultItem]] = []
    medications: Optional[List[MedicationItem]] = []
    allergies: Optional[List[AllergyItem]] = []
    model_version: Optional[str] = Field(default="v1")