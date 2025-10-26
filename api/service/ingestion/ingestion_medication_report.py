# services/ingestion_medication_report_service.py
from repository.ingestion.ingestion_medication_report import IngestionMedicationReportRepository
from schema.ingestion.ingestion_medication_report import IngestionMedicationReportCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class IngestionMedicationReportService:
    def __init__(self, db: AsyncSession):
        self.repo = IngestionMedicationReportRepository(db)
        self.db = db

    async def create_ingestion_medication_report(self, data: IngestionMedicationReportCreate):
        report = await self.repo.create(data)
        fhir_json = {
            "resourceType": "MedicationStatement",
            "id": str(report.id),
            # "status": report.status,
            "medicationCodeableConcept": {"text": report.medication_name},
            "subject": {"reference": f"Patient/{report.patient_id}"},
            "dosage": [{"text": report.dose}],
        }
        await save_fhir_copy(self.db, "MedicationStatement", str(report.id), "ingestion_medication_report", report.id, fhir_json, datetime.utcnow)
        return report
    
    async def list_medication_reports(self):
        return await self.repo.get_all()

    async def get_medication_report(self, report_id):
        return await self.repo.get(report_id)