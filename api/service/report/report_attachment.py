# services/report_attachment_service.py
from repository.report.report_attachment import ReportAttachmentRepository
from schema.report.report_attachment import ReportAttachmentCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class ReportAttachmentService:
    def __init__(self, db: AsyncSession):
        self.repo = ReportAttachmentRepository(db)
        self.db = db

    async def create_report_attachment(self, data: ReportAttachmentCreate):
        attachment = await self.repo.create(data)
        fhir_json = {
            "resourceType": "DocumentReference",
            "id": str(attachment.id),
            "type": {"text": attachment.related_report_type},
            "content": [{
                "attachment": {
                    "contentType": attachment.mime_type,
                    "url": attachment.s3_path,
                    "title": attachment.filename
                }
            }],
            # "context": {"related": [{"reference": f"{attachment.fhir_path}/{attachment.related_report_id}"}]}
        }
        await save_fhir_copy(self.db, "DocumentReference", str(attachment.id), "report_attachment", attachment.id, fhir_json, datetime.utcnow)
        return attachment
    
    async def list_attachments(self):
        return await self.repo.get_all()

    async def get_attachment(self, attachment_id):
        return await self.repo.get(attachment_id)