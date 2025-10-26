# services/lab_result_service.py
from repository.report.lab_result import LabResultRepository
from schema.report.lab_result import LabResultCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class LabResultService:
    def __init__(self, db: AsyncSession):
        self.repo = LabResultRepository(db)
        self.db = db

    async def create_lab_result(self, data: LabResultCreate):
        result = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Observation",
            "id": str(result.id),
            "status": result.result_status,
            "code": {"text": result.loinc_code},
            "valueQuantity": {"value": result.result_value, "unit": result.unit},
            "subject": {"reference": f"Patient/{result.patient_id}"}
        }
        await save_fhir_copy(self.db, "Observation", str(result.id), "lab_result", result.id, fhir_json, datetime.utcnow)
        return result

    async def list_lab_results(self):
        return await self.repo.get_all()

    async def get_lab_result(self, result_id):
        return await self.repo.get(result_id)