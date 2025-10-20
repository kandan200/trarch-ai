from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.clinical.allergy import AllergyService
from schema.clinical.allergy import AllergyCreate, AllergyRead
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/allergy", response_model=AllergyRead)
async def create_allergy(payload: AllergyCreate, db: AsyncSession = Depends(get_db)):
    service = AllergyService(db)
    return await service.create_allergy(payload)

@router.get("/allergy/{id}", response_model=AllergyRead)
async def get_allergy(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = AllergyService(db)
    result = await service.get_allergy(id)
    if not result:
        raise HTTPException(status_code=404, detail="Allergy not found")
    return result

@router.get("/allergy", response_model=list[AllergyRead])
async def list_allergies(db: AsyncSession = Depends(get_db), limit: int = 100):
    service = AllergyService(db)
    return await service.list_allergies()

@router.delete("/allergy/{id}")
async def delete_allergy(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = AllergyService(db)
    return await service.repo.delete(id)