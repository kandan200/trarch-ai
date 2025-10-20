from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_medication_report import IngestionMedicationReportService
from schema.ingestion.ingestion_medication_report import IngestionMedicationReportCreate, IngestionMedicationReportRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-medication-report", response_model=IngestionMedicationReportRead)
async def create_ingestion_medication_report(payload: IngestionMedicationReportCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionMedicationReportService(db)
    return await service.create_ingestion_medication_report(payload)

@router.get("/ingestion-medication-report/{id}", response_model=IngestionMedicationReportRead)
async def get_ingestion_medication_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionMedicationReportService(db)
    result = await service.get_medication_report(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion medication report not found")
    return result

@router.get("/ingestion-medication-report", response_model=list[IngestionMedicationReportRead])
async def list_ingestion_medication_reports(db: AsyncSession = Depends(get_db)):
    service = IngestionMedicationReportService(db)
    return await service.list_medication_reports()

@router.delete("/ingestion-medication-report/{id}")
async def delete_ingestion_medication_report(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionMedicationReportService(db)
    return await service.repo.delete(id)