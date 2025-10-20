from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.ingestion.ingestion_document import IngestionDocumentService
from schema.ingestion.ingestion_document import IngestionDocumentCreate, IngestionDocumentRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/ingestion-document", response_model=IngestionDocumentRead)
async def create_ingestion_document(payload: IngestionDocumentCreate, db: AsyncSession = Depends(get_db)):
    service = IngestionDocumentService(db)
    return await service.create_ingestion_document(payload)

@router.get("/ingestion-document/{id}", response_model=IngestionDocumentRead)
async def get_ingestion_document(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionDocumentService(db)
    result = await service.get_document(id)
    if not result:
        raise HTTPException(status_code=404, detail="Ingestion document not found")
    return result

@router.get("/ingestion-document", response_model=list[IngestionDocumentRead])
async def list_ingestion_documents(db: AsyncSession = Depends(get_db)):
    service = IngestionDocumentService(db)
    return await service.list_documents()

@router.delete("/ingestion-document/{id}")
async def delete_ingestion_document(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = IngestionDocumentService(db)
    return await service.repo.delete(id)