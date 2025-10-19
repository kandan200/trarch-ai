# routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.clinical.observation import ObservationService
from schema.clinical.observation import ObservationCreate, ObservationOut
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/observation", response_model=ObservationOut)
async def create_observation(payload: ObservationCreate, db: AsyncSession = Depends(get_db)):
    service = ObservationService(db)
    obs = await service.create_observation(payload)
    return obs

@router.get("/observation/{id}", response_model=ObservationOut)
async def get_observation(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ObservationService(db)
    result = await service.get_observation(id)
    if not result:
        raise HTTPException(status_code=404, detail="Observation not found")
    return result

@router.get("/observation", response_model=list[ObservationOut])
async def list_observations(db: AsyncSession = Depends(get_db)):
    service = ObservationService(db)
    return await service.list_observation()

@router.delete("/observation/{id}")
async def delete_observation(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ObservationService(db)
    return await service.repo.delete(id)