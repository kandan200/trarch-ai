# services/diagnostic_report_service.py
from repository.report.diagnostic_report import DiagnosticReportRepository
from schema.report.diagnostic_report import DiagnosticReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy

class DiagnosticReportService:
    def __init__(self, db: AsyncSession):
        self.repo = DiagnosticReportRepository(db)
        self.db = db

    async def create_diagnostic_report(self, data: DiagnosticReportCreate):
        report = await self.repo.create(data)
        fhir_json = {
            "resourceType": "DiagnosticReport",
            "id": str(report.id),
            "status": report.status,
            "code": {"text": report.report_type},
            "subject": {"reference": f"Patient/{report.patient_id}"},
            "conclusion": report.conclusion
        }
        await save_fhir_copy(self.db, "DiagnosticReport", str(report.id), "diagnostic_report", report.id, fhir_json)
        return report
    
    async def list_reports(self):
        return await self.repo.get_all()

    async def get_report(self, report_id):
        return await self.repo.get(report_id)