from schema.ingestion.ingestion_medication_report import IngestionMedicationReportCreate
from models.ingestion.ingestion_medication_report import IngestionMedicationReport
from repository.base_repo import BaseRepository
class IngestionMedicationReportRepository(BaseRepository):
    model = IngestionMedicationReport

    async def create(self, data: IngestionMedicationReportCreate):
        report = IngestionMedicationReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report