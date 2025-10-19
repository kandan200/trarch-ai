from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.admin.encounter import EncounterService
from schema.admin.encounter import EncounterCreate, EncounterRead
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/encounter", response_model=EncounterRead)
async def create_encounter(payload: EncounterCreate, db: AsyncSession = Depends(get_db)):
    service = EncounterService(db)
    return await service.create_encounter(payload)

@router.get("/encounter/{id}", response_model=EncounterRead)
async def get_encounter(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = EncounterService(db)
    result = await service.get_encounter(id)
    if not result:
        raise HTTPException(status_code=404, detail="Encounter not found")
    return result

@router.get("/encounter", response_model=list[EncounterRead])
async def list_encounters(db: AsyncSession = Depends(get_db), limit: int = 100):
    service = EncounterService(db)
    return await service.list_encounters()

@router.delete("/encounter/{id}")
async def delete_encounter(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = EncounterService(db)
    return await service.repo.delete(id)