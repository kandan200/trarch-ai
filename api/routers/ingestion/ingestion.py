# api/routers/ingest.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, models
from ..schemas.ingestion import StructuredNoteIngestion
import uuid

router = APIRouter(prefix="/ingest", tags=["Ingestion"])

@router.post("/structured-note")
def ingest_structured_note(payload: StructuredNoteIngestion, db: Session = Depends(database.get_db)):
    # 1. Create Document record
    document = models.Document(
        id=uuid.uuid4(),
        patient_id=payload.patient_id,
        encounter_id=payload.encounter_id,
        doc_type=payload.doc_type,
        source_path=payload.source_path,
        ocr_text=payload.ocr_text,
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    # 2. Create Extracted Note record
    extracted_note = crud.create_extracted_note(
        db=db,
        document_id=document.id,
        patient_id=payload.patient_id,
        encounter_id=payload.encounter_id,
        section_json=payload.extracted_sections,
        model_version=payload.model_version,
    )

    # 3. Create Lab Results, Medications, Allergies if present
    lab_results = []
    if payload.labs:
        lab_results = crud.create_lab_results(db, payload.labs, payload.patient_id, payload.encounter_id, extracted_note.id)

    medications = []
    if payload.medications:
        medications = crud.create_medications(db, payload.medications, payload.patient_id, payload.encounter_id, extracted_note.id)

    allergies = []
    if payload.allergies:
        allergies = crud.create_allergies(db, payload.allergies, payload.patient_id, extracted_note.id)

    return {
        "document_id": str(document.id),
        "extracted_note_id": str(extracted_note.id),
        "labs_inserted": len(lab_results),
        "medications_inserted": len(medications),
        "allergies_inserted": len(allergies),
    }