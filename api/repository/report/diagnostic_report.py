from schema.report.diagnostic_report import DiagnosticReportCreate
from models.report.diagnostic_report import DiagnosticReport
from repository.base_repo import BaseRepository
class DiagnosticReportRepository(BaseRepository):
    model = DiagnosticReport

    async def create(self, data: DiagnosticReportCreate):
        report = DiagnosticReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report