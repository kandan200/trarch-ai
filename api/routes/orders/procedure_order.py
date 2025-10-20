from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.orders.procedure_order import ProcedureOrderService
from schema.orders.procedure_order import ProcedureOrderCreate, ProcedureOrderRead
import uuid

router = APIRouter(prefix="/api", tags=["Orders"])

@router.post("/procedure-order", response_model=ProcedureOrderRead)
async def create_procedure_order(payload: ProcedureOrderCreate, db: AsyncSession = Depends(get_db)):
    service = ProcedureOrderService(db)
    return await service.create_procedure_order(payload)

@router.get("/procedure-order/{id}", response_model=ProcedureOrderRead)
async def get_procedure_order(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ProcedureOrderService(db)
    result = await service.get_order(id)
    if not result:
        raise HTTPException(status_code=404, detail="Procedure order not found")
    return result

@router.get("/procedure-order", response_model=list[ProcedureOrderRead])
async def list_procedure_orders(db: AsyncSession = Depends(get_db)):
    service = ProcedureOrderService(db)
    return await service.list_orders()

@router.delete("/procedure-order/{id}")
async def delete_procedure_order(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ProcedureOrderService(db)
    return await service.repo.delete(id)