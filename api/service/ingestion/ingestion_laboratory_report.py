# services/ingestion_laboratory_report_service.py
from repository.ingestion.ingestion_laboratory_report import IngestionLaboratoryReportRepository
from schema.ingestion.ingestion_laboratory_report import IngestionLaboratoryReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy


class IngestionLaboratoryReportService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionLaboratoryReportRepository(db)
        self.db = db

    async def create_ingestion_laboratory_report(self, data: IngestionLaboratoryReportCreate):
        lab = await self.repo.create(data)
        fhir_json = {
            "resourceType": "DiagnosticReport",
            "id": str(lab.id),
            "status": lab.status,
            "category": [{"text": "laboratory"}],
            "code": {"text": lab.test_name},
            "subject": {"reference": f"Patient/{lab.patient_id}"},
            "result": [{"reference": f"Observation/{lab.observation_id}"}],
        }
        await save_fhir_copy(self.db, "DiagnosticReport", str(lab.id), "ingestion_laboratory_report", lab.id, fhir_json)
        return lab
    
    async def list_laboratory_reports(self):
        return await self.repo.get_all()

    async def get_laboratory_report(self, report_id):
        return await self.repo.get(report_id)