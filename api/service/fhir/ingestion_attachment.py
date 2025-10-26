# services/ingestion_attachment_service.py
from repository.fhir.ingestion_attachment import IngestionAttachmentRepository
from schema.fhir.ingestion_attachment import IngestionAttachmentCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime


class IngestionAttachmentService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionAttachmentRepository(db)
        self.db = db

    async def create_ingestion_attachment(self, data: IngestionAttachmentCreate):
        attachment = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Media",
            "id": str(attachment.id),
            "status": "completed",
            "type": {"text": attachment.parent_resource},
            "content": {
                "contentType": attachment.mime_type,
                "url": attachment.storage_uri,
                "title": attachment.file_name,
            },
            "subject": {"reference": f"Patient/{attachment.patient_id}"} if getattr(attachment, "patient_id", None) else None,
        }
        await save_fhir_copy(self.db, "Media", str(attachment.id), "ingestion_attachment", attachment.id, fhir_json, datetime.utcnow)
        return attachment
    
    async def list_attachments(self):
        return await self.repo.get_all()

    async def get_attachment(self, practitioner_id):
        return await self.repo.get(practitioner_id)