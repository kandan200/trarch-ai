from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.report.diagnostic_report import DiagnosticReportService
from schema.report.diagnostic_report import DiagnosticReportCreate, DiagnosticReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Reports"])

@router.post("/diagnostic-report", response_model=DiagnosticReportRead)
async def create_diagnostic_report(payload: DiagnosticReportCreate, db: AsyncSession = Depends(get_db)):
    service = DiagnosticReportService(db)
    return await service.create_diagnostic_report(payload)

@router.get("/diagnostic-report/{id}", response_model=DiagnosticReportRead)
async def get_diagnostic_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = DiagnosticReportService(db)
    result = await service.get_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Diagnostic report not found")
    return result

@router.get("/diagnostic-report", response_model=list[DiagnosticReportRead])
async def list_diagnostic_reports(db: AsyncSession = Depends(get_db)):
    service = DiagnosticReportService(db)
    return await service.list_reports()

@router.delete("/diagnostic-report/{id}")
async def delete_diagnostic_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = DiagnosticReportService(db)
    return await service.repo.delete(id)