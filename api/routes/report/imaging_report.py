from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.report.imaging_report import ImagingReportService
from schema.report.imaging_report import ImagingReportCreate, ImagingReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Reports"])

@router.post("/imaging-report", response_model=ImagingReportRead)
async def create_imaging_report(payload: ImagingReportCreate, db: AsyncSession = Depends(get_db)):
    service = ImagingReportService(db)
    return await service.create_imaging_report(payload)

@router.get("/imaging-report/{id}", response_model=ImagingReportRead)
async def get_imaging_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ImagingReportService(db)
    result = await service.get_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Imaging report not found")
    return result

@router.get("/imaging-report", response_model=list[ImagingReportRead])
async def list_imaging_reports(db: AsyncSession = Depends(get_db)):
    service = ImagingReportService(db)
    return await service.list_reports()

@router.delete("/imaging-report/{id}")
async def delete_imaging_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ImagingReportService(db)
    return await service.repo.delete(id)