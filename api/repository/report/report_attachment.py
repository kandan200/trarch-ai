from schema.report.report_attachment import ReportAttachmentCreate
from models.report.report_attachment import ReportAttachment
from repository.base_repo import BaseRepository
class ReportAttachmentRepository(BaseRepository):
    model = ReportAttachment

    async def create(self, data: ReportAttachmentCreate):
        report = ReportAttachment(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report