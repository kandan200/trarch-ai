from schema.fhir.ingestion_attachment import IngestionAttachmentCreate
from models.fhir.ingestion_attachment import IngestionAttachment
from repository.base_repo import BaseRepository
class IngestionAttachmentRepository(BaseRepository):
    model = IngestionAttachment

    async def create(self, data: IngestionAttachmentCreate):
        ingestion_attachment = IngestionAttachment(**data.dict())
        self.db.add(ingestion_attachment)
        await self.db.commit()
        await self.db.refresh(ingestion_attachment)
        return ingestion_attachment