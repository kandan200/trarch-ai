from schema.clinical.condition import ConditionCreate
from models.clinical.condition import Condition
from repository.base_repo import BaseRepository

class ConditionRepository(BaseRepository):
    model = Condition

    async def create(self, data: ConditionCreate):
        cond = Condition(**data.dict())
        self.db.add(cond)
        await self.db.commit()
        await self.db.refresh(cond)
        return cond
