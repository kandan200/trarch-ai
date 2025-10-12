from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud

router = APIRouter(prefix="/patients", tags=["Patients"])

@router.post("/")
def create_patient(patient: dict, db: Session = Depends(get_db)):
    return crud.create_patient(db, patient)

@router.get("/{patient_id}")
def get_patient(patient_id: str, db: Session = Depends(get_db)):
    return crud.get_patient(db, patient_id)