from schema.ingestion.ingestion_laboratory_report import IngestionLaboratoryReportCreate
from models.ingestion.ingestion_laboratory_report import IngestionLaboratoryReport
from repository.base_repo import BaseRepository
class IngestionLaboratoryReportRepository(BaseRepository):
    model = IngestionLaboratoryReport

    async def create(self, data: IngestionLaboratoryReportCreate):
        report = IngestionLaboratoryReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report