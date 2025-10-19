from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.clinical.practitioner import PractitionerService
from schema.clinical.practitioner import PractitionerCreate, PractitionerRead
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/practitioner", response_model=PractitionerRead)
async def create_practitioner(payload: PractitionerCreate, db: AsyncSession = Depends(get_db)):
    service = PractitionerService(db)
    return await service.create_practitioner(payload)

@router.get("/practitioner/{id}", response_model=PractitionerRead)
async def get_practitioner(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = PractitionerService(db)
    result = await service.get_practitioner(id)
    if not result:
        raise HTTPException(status_code=404, detail="Practitioner not found")
    return result

@router.get("/practitioner", response_model=list[PractitionerRead])
async def list_practitioners(db: AsyncSession = Depends(get_db)):
    service = PractitionerService(db)
    return await service.list_practitioners()

@router.delete("/practitioner/{id}")
async def delete_practitioner(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = PractitionerService(db)
    return await service.repo.delete(id)