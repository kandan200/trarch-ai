from schema.fhir.fhir_resource import FHIRResourceCreate
from models.fhir.fhir_resource import FHIRResource
from repository.base_repo import BaseRepository
class FHIRResourceRepository(BaseRepository):
    model = FHIRResource

    async def create(self, data: FHIRResourceCreate):
        resource = FHIRResource(**data.dict())
        self.db.add(resource)
        await self.db.commit()
        await self.db.refresh(resource)
        return resource