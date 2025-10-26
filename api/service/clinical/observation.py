# services.py
from repository.clinical.observation import ObservationRepository
from schema.clinical.observation import ObservationCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class ObservationService:
    def __init__(self, db: AsyncSession):
        self.repo = ObservationRepository(db)
        self.db = db

    async def create_observation(self, data: ObservationCreate):
        obs = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Observation",
            "id": str(obs.id),
            "status": obs.status,
            "code": {"text": obs.code},
            "valueQuantity": {"value": obs.value_quantity, "unit": obs.value_unit},
            "subject": {"reference": f"Patient/{obs.patient_id}"}
        }
        await save_fhir_copy(self.db, "Observation", str(obs.id), "observation", obs.id, fhir_json, datetime.utcnow)
        return obs

    async def list_observation(self):
        return await self.repo.get_all()

    async def get_observation(self, practitioner_id):
        return await self.repo.get(practitioner_id)
