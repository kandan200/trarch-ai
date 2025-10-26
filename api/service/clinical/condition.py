# services.py
from repository.clinical.condition import ConditionRepository
from schema.clinical.condition import ConditionCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime


class ConditionService:
    def __init__(self, db: AsyncSession):
        self.repo = ConditionRepository(db)
        self.db = db

    async def create_condition(self, data: ConditionCreate):
        cond = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Condition",
            "id": str(cond.id),
            "clinicalStatus": {"text": cond.clinical_status},
            "verificationStatus": {"text": cond.verification_status},
            "code": {"text": cond.code},
            "subject": {"reference": f"Patient/{cond.patient_id}"}
        }
        await save_fhir_copy(self.db, "Condition", str(cond.id), "condition", cond.id, fhir_json, datetime.utcnow)
        return cond
