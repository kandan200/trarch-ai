from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_process import IngestionProcessService
from schema.ingestion.ingestion_process import IngestionProcessCreate, IngestionProcessRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-process", response_model=IngestionProcessRead)
async def create_ingestion_process(payload: IngestionProcessCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionProcessService(db)
    return await service.create_ingestion_process(payload)

@router.get("/ingestion-process/{id}", response_model=IngestionProcessRead)
async def get_ingestion_process(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionProcessService(db)
    result = await service.get_ingestion_process(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion process not found")
    return result

@router.get("/ingestion-process", response_model=list[IngestionProcessRead])
async def list_ingestion_processes(db: AsyncSession = Depends(get_db)):
    service = IngestionProcessService(db)
    return await service.list_ingestion_processes()

@router.delete("/ingestion-process/{id}")
async def delete_ingestion_process(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionProcessService(db)
    return await service.repo.delete(id)