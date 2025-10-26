# services/ingestion_output_service.py
from repository.ingestion.ingestion_output import IngestionOutputRepository
from schema.ingestion.ingestion_output import IngestionOutputCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class IngestionOutputService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionOutputRepository(db)
        self.db = db

    async def create_ingestion_output(self, data: IngestionOutputCreate):
        output = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Bundle",
            "id": str(output.id),
            "type": "collection",
            "timestamp": str(output.created_at),
            "entry": {"resource": output.structured_json},
        }
        await save_fhir_copy(self.db, "Bundle", str(output.id), "ingestion_output", output.id, fhir_json, datetime.utcnow)
        return output
    
    async def list_ingestion_outputs(self):
        return await self.repo.get_all()

    async def get_ingestion_output(self, output_id):
        return await self.repo.get(output_id)