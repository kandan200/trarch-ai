from schema.ingestion.ingestion_process import IngestionProcessCreate
from models.ingestion.ingestion_process import IngestionProcess
from repository.base_repo import BaseRepository
class IngestionProcessRepository(BaseRepository):
    model = IngestionProcess

    async def create(self, data: IngestionProcessCreate):
        process = IngestionProcess(**data.dict())
        self.db.add(process)
        await self.db.commit()
        await self.db.refresh(process)
        return process