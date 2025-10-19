from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.fhir.provenance_event import ProvenanceEventService
from schema.fhir.provenance_event import ProvenanceEventCreate, ProvenanceEventRead
import uuid

router = APIRouter(prefix="/api", tags=["Ingestion"])

@router.post("/provenance-event", response_model=ProvenanceEventRead)
async def create_provenance_event(payload: ProvenanceEventCreate, db: AsyncSession = Depends(get_db)):
    service = ProvenanceEventService(db)
    return await service.create_provenance_event(payload)

@router.get("/provenance-event/{id}", response_model=ProvenanceEventRead)
async def get_provenance_event(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ProvenanceEventService(db)
    result = await service.get_event_by_id(id)
    if not result:
        raise HTTPException(status_code=404, detail="Provenance event not found")
    return result

@router.get("/provenance-event", response_model=list[ProvenanceEventRead])
async def list_provenance_events(db: AsyncSession = Depends(get_db)):
    service = ProvenanceEventService(db)
    return await service.list_all_events()

@router.delete("/provenance-event/{id}")
async def delete_provenance_event(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ProvenanceEventService(db)
    return await service.repo.delete(id)