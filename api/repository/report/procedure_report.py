from schema.report.procedure_report import ProcedureReportCreate
from models.report.procedure_report import ProcedureReport
from repository.base_repo import BaseRepository
class ProcedureReportRepository(BaseRepository):
    model = ProcedureReport

    async def create(self, data: ProcedureReportCreate):
        report = ProcedureReport(**data.dict())
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)
        return report