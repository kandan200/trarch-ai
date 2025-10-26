# services/provenance_event_service.py
from repository.fhir.provenance_event import ProvenanceEventRepository
from schema.fhir.provenance_event import ProvenanceEventCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime


class ProvenanceEventService:
    def __init__(self, db: AsyncSession):
        self.repo = ProvenanceEventRepository(db)
        self.db = db

    async def create_provenance_event(self, data: ProvenanceEventCreate):
        event = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Provenance",
            "id": str(event.id),
            "recorded": str(event.recorded),
            "activity": {"text": event.target_resource + " " + event.activity},
            "agent": [{"who": {"display": event.agent}}],
            "entity": [
                {
                    "role": "source",
                    "what": {"reference": f"{event.target_resource}/{event.target_id}"},
                }
            ],
        }
        await save_fhir_copy(self.db, "Provenance", str(event.id), "provenance_event", event.id, fhir_json, datetime.utcnow)
        return event

    async def get_event_by_id(self, event_id: str):
        return await self.repo.get(event_id)

    async def list_all_events(self):
        return await self.repo.get_all()
    
    async def list_events_by_target_resource(self, source_type: str | None = None):
        return await self.repo.list_events_by_target(source_type)