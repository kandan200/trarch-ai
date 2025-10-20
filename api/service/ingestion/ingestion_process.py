# services/ingestion_process_service.py
from repository.ingestion.ingestion_process import IngestionProcessRepository
from schema.ingestion.ingestion_process import IngestionProcessCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy


class IngestionProcessService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionProcessRepository(db)
        self.db = db

    async def create_ingestion_process(self, data: IngestionProcessCreate):
        process = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Task",
            "id": str(process.id),
            "status": process.status,
            "intent": "order",
            "description": process.description,
            "for": {"reference": f"Patient/{process.patient_id}"},
            "authoredOn": str(process.created_at)
        }
        await save_fhir_copy(self.db, "Task", str(process.id), "ingestion_process", process.id, fhir_json)
        return process
    
    async def list_ingestion_processes(self):
        return await self.repo.get_all()

    async def get_ingestion_process(self, process_id):
        return await self.repo.get(process_id)