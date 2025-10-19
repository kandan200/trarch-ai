# services/fhir_resource_service.py
from repository.fhir.fhir_resource import FHIRResourceRepository
from schema.fhir.fhir_resource import FHIRResourceCreate
from sqlalchemy.ext.asyncio import AsyncSession


class FHIRResourceService:
    def __init__(self, db: AsyncSession):
        self.repo = FHIRResourceRepository(db)
        self.db = db

    async def create_fhir_resource(self, data: FHIRResourceCreate):
        """Create a FHIR resource record (usually called internally by save_fhir_copy)."""
        return await self.repo.create(data)

    async def get_by_id(self, resource_id: str):
        """Fetch a FHIR resource by ID."""
        return await self.repo.get(resource_id)

    async def delete_resource(self, resource_id: str):
        """Delete a FHIR resource by ID."""
        return await self.repo.delete(resource_id)