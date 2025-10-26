# services/ingestion_document_service.py
from repository.ingestion.ingestion_document import IngestionDocumentRepository
from schema.ingestion.ingestion_document import IngestionDocumentCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime


class IngestionDocumentService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionDocumentRepository(db)
        self.db = db

    async def create_ingestion_document(self, data: IngestionDocumentCreate):
        doc = await self.repo.create(data)
        fhir_json = {
            "resourceType": "DocumentReference",
            "id": str(doc.id),
            "status": doc.status,
            "type": {"text": doc.document_category},
            # "subject": {"reference": f"Patient/{doc.patient_id}"},
            "content": [{"attachment": {"url": doc.source_path, "title": doc.file_name}}],
        }
        await save_fhir_copy(self.db, "DocumentReference", str(doc.id), "ingestion_document", doc.id, fhir_json, datetime.utcnow)
        return doc
    
    async def list_documents(self):
        return await self.repo.get_all()

    async def get_document(self, document_id):
        return await self.repo.get(document_id)