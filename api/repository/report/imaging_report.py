from schema.report.imaging_report import ImagingReportCreate
from models.report.imaging_report import ImagingReport
from repository.base_repo import BaseRepository
class ImagingReportRepository(BaseRepository):
    model = ImagingReport

    async def create(self, data: ImagingReportCreate):
        report = ImagingReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report