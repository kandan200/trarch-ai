from schema.ingestion.ingestion_imaging_report import IngestionImagingReportCreate
from models.ingestion.ingestion_imaging_report import IngestionImagingReport
from repository.base_repo import BaseRepository
class IngestionImagingReportRepository(BaseRepository):
    model = IngestionImagingReport

    async def create(self, data: IngestionImagingReportCreate):
        report = IngestionImagingReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report