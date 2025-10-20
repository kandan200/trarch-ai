from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.orders.lab_order import LabOrderService
from schema.orders.lab_order import LabOrderCreate, LabOrderRead
import uuid

router = APIRouter(prefix="/api", tags=["Orders"])

@router.post("/lab-order", response_model=LabOrderRead)
async def create_lab_order(payload: LabOrderCreate, db: AsyncSession = Depends(get_db)):
    service = LabOrderService(db)
    return await service.create_lab_order(payload)

@router.get("/lab-order/{id}", response_model=LabOrderRead)
async def get_lab_order(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = LabOrderService(db)
    result = await service.get_order(id)
    if not result:
        raise HTTPException(status_code=404, detail="Lab order not found")
    return result

@router.get("/lab-order", response_model=list[LabOrderRead])
async def list_lab_orders(db: AsyncSession = Depends(get_db)):
    service = LabOrderService(db)
    return await service.list_orders()

@router.delete("/lab-order/{id}")
async def delete_lab_order(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = LabOrderService(db)
    return await service.repo.delete(id)