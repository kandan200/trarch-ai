from schema.ingestion.ingestion_outpatient_report import IngestionOutpatientReportCreate
from models.ingestion.ingestion_outpatient_report import IngestionOutpatientReport
from repository.base_repo import BaseRepository
class IngestionOutpatientReportRepository(BaseRepository):
    model = IngestionOutpatientReport

    async def create(self, data: IngestionOutpatientReportCreate):
        report = IngestionOutpatientReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report