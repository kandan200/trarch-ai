# services/encounter_service.py
from repository.admin.encounter import EncounterRepository
from schema.admin.encounter import EncounterCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy

class EncounterService:
    def __init__(self, db: AsyncSession):
        self.repo = EncounterRepository(db)
        self.db = db

    async def create_encounter(self, data: EncounterCreate):
        encounter = await self.repo.create(data)
        fhir_json = {
            "resourceType": "Encounter",
            "id": str(encounter.id),
            "status": encounter.status,
            "class": {"code": encounter.class_type},
            "subject": {"reference": f"Patient/{encounter.patient_id}"},
            "period": {
                "start": str(encounter.start_time),
                "end": str(encounter.end_time)
            }
        }
        await save_fhir_copy(self.db, "Encounter", str(encounter.id), "encounter", encounter.id, fhir_json)
        return encounter
    
    async def list_encounters(self):
        return await self.repo.get_all()

    async def get_encounter(self, patient_id):
        return await self.repo.get(patient_id)