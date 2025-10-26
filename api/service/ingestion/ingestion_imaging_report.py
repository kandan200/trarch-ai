# services/ingestion_imaging_report_service.py
from repository.ingestion.ingestion_imaging_report import IngestionImagingReportRepository
from schema.ingestion.ingestion_imaging_report import IngestionImagingReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class IngestionImagingReportService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionImagingReportRepository(db)
        self.db = db

    async def create_ingestion_imaging_report(self, data: IngestionImagingReportCreate):
        report = await self.repo.create(data)
        fhir_json = {
            "resourceType": "DiagnosticReport",
            "id": str(report.id),
            # "status": report.modality,
            "category": [{"text": "imaging"}],
            "code": {"text": report.modality},
            "subject": {"reference": f"Patient/{report.patient_id}"},
            "conclusion": report.impression_text,
        }
        await save_fhir_copy(self.db, "DiagnosticReport", str(report.id), "ingestion_imaging_report", report.id, fhir_json, datetime.utcnow)
        return report
    
    async def list_imaging_reports(self):
        return await self.repo.get_all()

    async def get_imaging_report(self, report_id):
        return await self.repo.get(report_id)