from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_imaging_report import IngestionImagingReportService
from schema.ingestion.ingestion_imaging_report import IngestionImagingReportCreate, IngestionImagingReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-imaging-report", response_model=IngestionImagingReportRead)
async def create_ingestion_imaging_report(payload: IngestionImagingReportCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionImagingReportService(db)
    return await service.create_ingestion_imaging_report(payload)

@router.get("/ingestion-imaging-report/{id}", response_model=IngestionImagingReportRead)
async def get_ingestion_imaging_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionImagingReportService(db)
    result = await service.get_imaging_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion imaging report not found")
    return result

@router.get("/ingestion-imaging-report", response_model=list[IngestionImagingReportRead])
async def list_ingestion_imaging_reports(db: AsyncSession = Depends(get_db)):
    service = IngestionImagingReportService(db)
    return await service.list_imaging_reports()

@router.delete("/ingestion-imaging-report/{id}")
async def delete_ingestion_imaging_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionImagingReportService(db)
    return await service.repo.delete(id)