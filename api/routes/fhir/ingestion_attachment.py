from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.fhir.ingestion_attachment import IngestionAttachmentService
from schema.fhir.ingestion_attachment import IngestionAttachmentCreate, IngestionAttachmentRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-attachment", response_model=IngestionAttachmentRead)
async def create_ingestion_attachment(payload: IngestionAttachmentCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionAttachmentService(db)
    return await service.create_ingestion_attachment(payload)

@router.get("/ingestion-attachment/{id}", response_model=IngestionAttachmentRead)
async def get_ingestion_attachment(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionAttachmentService(db)
    result = await service.get_attachment(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion attachment not found")
    return result

@router.get("/ingestion-attachment", response_model=list[IngestionAttachmentRead])
async def list_ingestion_attachments(db: AsyncSession = Depends(get_db)):
    service = IngestionAttachmentService(db)
    return await service.list_attachments()

@router.delete("/ingestion-attachment/{id}")
async def delete_ingestion_attachment(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionAttachmentService(db)
    return await service.repo.delete(id)