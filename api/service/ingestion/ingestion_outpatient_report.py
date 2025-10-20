# services/ingestion_outpatient_report_service.py
from repository.ingestion.ingestion_outpatient_report import IngestionOutpatientReportRepository
from schema.ingestion.ingestion_outpatient_report import IngestionOutpatientReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy


class IngestionOutpatientReportService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionOutpatientReportRepository(db)
        self.db = db

    async def create_ingestion_outpatient_report(self, data: IngestionOutpatientReportCreate):
        report = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Encounter",
            "id": str(report.id),
            "status": report.status,
            "class": {"code": "outpatient"},
            "subject": {"reference": f"Patient/{report.patient_id}"},
            "period": {
                "start": str(report.start_date),
                "end": str(report.end_date)
            },
        }
        await save_fhir_copy(self.db, "Encounter", str(report.id), "ingestion_outpatient_report", report.id, fhir_json)
        return report
    
    async def list_outpatient_reports(self):
        return await self.repo.get_all()

    async def get_outpatient_report(self, report_id):
        return await self.repo.get(report_id)