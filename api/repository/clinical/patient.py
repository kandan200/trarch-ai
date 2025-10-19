from schema.clinical.patient import PatientCreate
from models.clinical.patient import Patient
from repository.base_repo import BaseRepository
class PatientRepository(BaseRepository):
    model = Patient

    async def create(self, data: PatientCreate):
        patient = Patient(**data.dict())
        self.db.add(patient)
        await self.db.commit()
        await self.db.refresh(patient)
        return patient