from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_output import IngestionOutputService
from schema.ingestion.ingestion_output import IngestionOutputCreate, IngestionOutputRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-output", response_model=IngestionOutputRead)
async def create_ingestion_output(payload: IngestionOutputCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionOutputService(db)
    return await service.create_ingestion_output(payload)

@router.get("/ingestion-output/{id}", response_model=IngestionOutputRead)
async def get_ingestion_output(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionOutputService(db)
    result = await service.get_ingestion_output(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion output not found")
    return result

@router.get("/ingestion-output", response_model=list[IngestionOutputRead])
async def list_ingestion_outputs(db: AsyncSession = Depends(get_db)):
    service = IngestionOutputService(db)
    return await service.list_ingestion_outputs()

@router.delete("/ingestion-output/{id}")
async def delete_ingestion_output(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionOutputService(db)
    return await service.repo.delete(id)