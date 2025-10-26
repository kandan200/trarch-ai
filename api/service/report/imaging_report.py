# services/imaging_report_service.py
from repository.report.imaging_report import ImagingReportRepository
from schema.report.imaging_report import ImagingReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class ImagingReportService:
    def __init__(self, db: AsyncSession):
        self.repo = ImagingReportRepository(db)
        self.db = db

    async def create_imaging_report(self, data: ImagingReportCreate):
        report = await self.repo.create(data)
        fhir_json = {
            "resourceType": "DiagnosticReport",
            "id": str(report.id),
            "modality": report.modality,
            "category": [{"text": "imaging"}],
            "code": {"text": report.dcm_reference},
            "subject": {"reference": f"Patient/{report.patient_id}"},
            # "result": [{"reference": f"Observation/{report.observation_id}"}]
        }
        await save_fhir_copy(self.db, "DiagnosticReport", str(report.id), "imaging_report", report.id, fhir_json, datetime.utcnow)
        return report
    
    async def list_reports(self):
        return await self.repo.get_all()

    async def get_report(self, report_id):
        return await self.repo.get(report_id)