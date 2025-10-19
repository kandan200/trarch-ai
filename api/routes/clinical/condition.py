# routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.clinical.condition import ConditionService
from schema.clinical.condition import ConditionCreate, ConditionOut
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/condition", response_model=ConditionOut)
async def create_condition(payload: ConditionCreate, db: AsyncSession = Depends(get_db)):
    service = ConditionService(db)
    cond = await service.create_condition(payload)
    return cond

@router.get("/condition/{id}", response_model=ConditionOut)
async def get_condition(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ConditionService(db)
    result = await service.repo.get(id)
    if not result:
        raise HTTPException(status_code=404, detail="Condition not found")
    return result

@router.get("/condition", response_model=list[ConditionOut])
async def list_conditions(db: AsyncSession = Depends(get_db), limit: int = 100):
    service = ConditionService(db)
    return await service.repo.get_all(limit)

@router.delete("/condition/{id}")
async def delete_condition(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ConditionService(db)
    return await service.repo.delete(id)
