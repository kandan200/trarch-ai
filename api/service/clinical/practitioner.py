from repository.clinical.practitioner import PractitionerRepository
from schema.clinical.practitioner import PractitionerCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime


class PractitionerService:
    def __init__(self, db: AsyncSession):
        self.repo = PractitionerRepository(db)
        self.db = db

    async def create_practitioner(self, data: PractitionerCreate):
        prac = await self.repo.create(data)

        fhir_json = {
            "resourceType": "Practitioner",
            "id": str(prac.id),
            "name": [{"text": f"{prac.name}"}],
            "qualification": [{"code": {"text": prac.role}}],
            "telecom": [{"system": "phone", "value": prac.telecom}],
        }

        await save_fhir_copy(
            self.db,
            "Practitioner",
            str(prac.id),
            "practitioner",
            prac.id,
            fhir_json,
            datetime.utcnow
        )
        return prac

    async def list_practitioners(self):
        return await self.repo.get_all()

    async def get_practitioner(self, practitioner_id):
        return await self.repo.get(practitioner_id)
