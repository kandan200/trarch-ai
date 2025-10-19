# routes/fhir_resources.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.fhir.fhir_resource import FhirResourceService
from schema.fhir.fhir_resource import FhirResourceCreate, FhirResourceRead
import uuid

router = APIRouter(prefix="/api", tags=["FHIR Resources"])

@router.post("/fhir-resource", response_model=FhirResourceRead)
async def create_fhir_resource(payload: FhirResourceCreate, db: AsyncSession = Depends(get_db)):
    service = FhirResourceService(db)
    return await service.create_fhir_resource(payload)

@router.get("/fhir-resource/{id}", response_model=FhirResourceRead)
async def get_fhir_resource(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = FhirResourceService(db)
    result = await service.get_by_id(id)
    if not result:
        raise HTTPException(status_code=404, detail="FHIR Resource not found")
    return result

@router.get("/fhir-resource", response_model=list[FhirResourceRead])
async def list_fhir_resources(db: AsyncSession = Depends(get_db)):
    service = FhirResourceService(db)
    return await service.get_by_id()

@router.delete("/fhir-resource/{id}")
async def delete_fhir_resource(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = FhirResourceService(db)
    return await service.delete_resource(id)