from schema.fhir.provenance_event import ProvenanceEventCreate
from models.fhir.provenance_event import ProvenanceEvent
from repository.base_repo import BaseRepository
from sqlalchemy.future import select
class ProvenanceEventRepository(BaseRepository):
    model = ProvenanceEvent

    async def create(self, data: ProvenanceEventCreate):
        provenance_event = ProvenanceEvent(**data.dict())
        self.db.add(provenance_event)
        await self.db.commit()
        await self.db.refresh(provenance_event)
        return provenance_event
    
    async def list_events_by_target(self, target_resource: str | None = None):
        result = await self.db.execute(select(self.model).where(self.model.target_resource == target_resource))
        return result.scalars().all()