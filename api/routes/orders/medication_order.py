from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.orders.medication_order import MedicationOrderService
from schema.orders.medication_order import MedicationOrderCreate, MedicationOrderRead
import uuid

router = APIRouter(prefix="/api", tags=["Orders"])

@router.post("/medication-order", response_model=MedicationOrderRead)
async def create_medication_order(payload: MedicationOrderCreate, db: AsyncSession = Depends(get_db)):
    service = MedicationOrderService(db)
    return await service.create_medication_order(payload)

@router.get("/medication-order/{id}", response_model=MedicationOrderRead)
async def get_medication_order(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = MedicationOrderService(db)
    result = await service.get_order(id)
    if not result:
        raise HTTPException(status_code=404, detail="Medication order not found")
    return result

@router.get("/medication-order", response_model=list[MedicationOrderRead])
async def list_medication_orders(db: AsyncSession = Depends(get_db)):
    service = MedicationOrderService(db)
    return await service.list_orders()

@router.delete("/medication-order/{id}")
async def delete_medication_order(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = MedicationOrderService(db)
    return await service.repo.delete(id)