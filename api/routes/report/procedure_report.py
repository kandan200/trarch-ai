from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.report.procedure_report import ProcedureReportService
from schema.report.procedure_report import ProcedureReportCreate, ProcedureReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Reports"])

@router.post("/procedure-report", response_model=ProcedureReportRead)
async def create_procedure_report(payload: ProcedureReportCreate, db: AsyncSession = Depends(get_db)):
    service = ProcedureReportService(db)
    return await service.create_procedure_report(payload)

@router.get("/procedure-report/{id}", response_model=ProcedureReportRead)
async def get_procedure_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ProcedureReportService(db)
    result = await service.get_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Procedure report not found")
    return result

@router.get("/procedure-report", response_model=list[ProcedureReportRead])
async def list_procedure_reports(db: AsyncSession = Depends(get_db)):
    service = ProcedureReportService(db)
    return await service.list_reports()

@router.delete("/procedure-report/{id}")
async def delete_procedure_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ProcedureReportService(db)
    return await service.repo.delete(id)