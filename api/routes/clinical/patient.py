from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.clinical.patient import PatientService
from schema.clinical.patient import PatientCreate, PatientRead
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/patient", response_model=PatientRead)
async def create_patient(payload: PatientCreate, db: AsyncSession = Depends(get_db)):
    service = PatientService(db)
    return await service.create_patient(payload)

@router.get("/patient/{id}", response_model=PatientRead)
async def get_patient(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = PatientService(db)
    result = await service.repo.get(id)
    if not result:
        raise HTTPException(status_code=404, detail="Patient not found")
    return result

@router.get("/patient", response_model=list[PatientRead])
async def list_patients(db: AsyncSession = Depends(get_db), limit: int = 100):
    service = PatientService(db)
    return await service.repo.get_all(limit)

@router.delete("/patient/{id}")
async def delete_patient(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = PatientService(db)
    return await service.repo.delete(id)