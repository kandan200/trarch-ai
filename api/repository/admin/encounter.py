from schema.admin.encounter import EncounterCreate
from models.admin.encounter import Encounter
from repository.base_repo import BaseRepository
class EncounterRepository(BaseRepository):
    model = Encounter

    async def create(self, data: EncounterCreate):
        encounter = Encounter(**data.dict())
        self.db.add(encounter)
        await self.db.commit()
        await self.db.refresh(encounter)
        return encounter