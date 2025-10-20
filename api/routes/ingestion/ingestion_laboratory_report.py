from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_laboratory_report import IngestionLaboratoryReportService
from schema.ingestion.ingestion_laboratory_report import IngestionLaboratoryReportCreate, IngestionLaboratoryReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-laboratory-report", response_model=IngestionLaboratoryReportRead)
async def create_ingestion_laboratory_report(payload: IngestionLaboratoryReportCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionLaboratoryReportService(db)
    return await service.create_ingestion_laboratory_report(payload)

@router.get("/ingestion-laboratory-report/{id}", response_model=IngestionLaboratoryReportRead)
async def get_ingestion_laboratory_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionLaboratoryReportService(db)
    result = await service.get_laboratory_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion laboratory report not found")
    return result

@router.get("/ingestion-laboratory-report", response_model=list[IngestionLaboratoryReportRead])
async def list_ingestion_laboratory_reports(db: AsyncSession = Depends(get_db)):
    service = IngestionLaboratoryReportService(db)
    return await service.list_laboratory_reports()

@router.delete("/ingestion-laboratory-report/{id}")
async def delete_ingestion_laboratory_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionLaboratoryReportService(db)
    return await service.repo.delete(id)