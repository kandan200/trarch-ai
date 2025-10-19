from schema.ingestion.ingestion_output import IngestionOutputCreate
from models.ingestion.ingestion_output import IngestionOutput
from repository.base_repo import BaseRepository
class IngestionOutputRepository(BaseRepository):
    model = IngestionOutput

    async def create(self, data: IngestionOutputCreate):
        output = IngestionOutput(**data.dict())
        self.db.add(output)
        await self.db.commit()
        await self.db.refresh(output)
        return output