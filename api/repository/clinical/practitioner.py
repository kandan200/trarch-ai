from schema.clinical.practitioner import PractitionerCreate
from models.clinical.practitioner import Practitioner
from repository.base_repo import BaseRepository
class PractitionerRepository(BaseRepository):
    model = Practitioner

    async def create(self, data: PractitionerCreate):
        practitioner = Practitioner(**data.dict())
        self.db.add(practitioner)
        await self.db.commit()
        await self.db.refresh(practitioner)
        return practitioner