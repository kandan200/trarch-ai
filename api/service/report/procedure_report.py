# services/procedure_report_service.py
from repository.report.procedure_report import ProcedureReportRepository
from schema.report.procedure_report import ProcedureReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime
class ProcedureReportService:
    def __init__(self, db: AsyncSession):
        self.repo = ProcedureReportRepository(db)
        self.db = db

    async def create_procedure_report(self, data: ProcedureReportCreate):
        report = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Procedure",
            "id": str(report.id),
            # "status": report.status,
            # "code": {"text": report.procedure_name},
            # "subject": {"reference": f"Patient/{report.patient_id}"},
            "performedDateTime": str(report.performed_datetime)
        }
        await save_fhir_copy(self.db, "Procedure", str(report.id), "procedure_report", report.id, fhir_json, datetime.utcnow)
        return report
    
    async def list_reports(self):
        return await self.repo.get_all()

    async def get_report(self, report_id):
        return await self.repo.get(report_id)