from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_outpatient_report import IngestionOutpatientReportService
from schema.ingestion.ingestion_outpatient_report import IngestionOutpatientReportCreate, IngestionOutpatientReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-outpatient-report", response_model=IngestionOutpatientReportRead)
async def create_ingestion_outpatient_report(payload: IngestionOutpatientReportCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionOutpatientReportService(db)
    return await service.create_ingestion_outpatient_report(payload)

@router.get("/ingestion-outpatient-report/{id}", response_model=IngestionOutpatientReportRead)
async def get_ingestion_outpatient_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionOutpatientReportService(db)
    result = await service.get_outpatient_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion outpatient report not found")
    return result

@router.get("/ingestion-outpatient-report", response_model=list[IngestionOutpatientReportRead])
async def list_ingestion_outpatient_reports(db: AsyncSession = Depends(get_db)):
    service = IngestionOutpatientReportService(db)
    return await service.list_outpatient_reports()

@router.delete("/ingestion-outpatient-report/{id}")
async def delete_ingestion_outpatient_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionOutpatientReportService(db)
    return await service.repo.delete(id)