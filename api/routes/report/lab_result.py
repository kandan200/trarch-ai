from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.report.lab_result import LabResultService
from schema.report.lab_result import LabResultCreate, LabResultRead
import uuid

router = APIRouter(prefix="/api", tags=["Results", "Reports"])

@router.post("/lab-result", response_model=LabResultRead)
async def create_lab_result(payload: LabResultCreate, db: AsyncSession = Depends(get_db)):
    service = LabResultService(db)
    return await service.create_lab_result(payload)

@router.get("/lab-result/{id}", response_model=LabResultRead)
async def get_lab_result(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = LabResultService(db)
    result = await service.get_lab_result(id)
    if not result:
        raise HTTPException(status_code=404, detail="Lab result not found")
    return result

@router.get("/lab-result", response_model=list[LabResultRead])
async def list_lab_results(db: AsyncSession = Depends(get_db)):
    service = LabResultService(db)
    return await service.list_lab_results()

@router.delete("/lab-result/{id}")
async def delete_lab_result(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = LabResultService(db)
    return await service.repo.delete(id)