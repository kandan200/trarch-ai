from schema.ingestion.ingestion_document import IngestionDocumentCreate
from models.ingestion.ingestion_document import IngestionDocument
from repository.base_repo import BaseRepository
class IngestionDocumentRepository(BaseRepository):
    model = IngestionDocument

    async def create(self, data: IngestionDocumentCreate):
        document = IngestionDocument(**data.dict())
        self.db.add(document)
        await self.db.commit()
        await self.db.refresh(document)
        return document