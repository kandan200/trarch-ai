from schema.clinical.allergy import AllergyCreate
from models.clinical.allergy import Allergy
from repository.base_repo import BaseRepository
class AllergyRepository(BaseRepository):
    model = Allergy

    async def create(self, data: AllergyCreate):
        allergy = Allergy(**data.dict())
        self.db.add(allergy)
        await self.db.commit()
        await self.db.refresh(allergy)
        return allergy