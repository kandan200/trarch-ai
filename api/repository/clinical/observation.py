from models.clinical.observation import Observation
from schema.clinical.observation import ObservationCreate
from repository.base_repo import BaseRepository

class ObservationRepository(BaseRepository):
    model = Observation

    async def create(self, data: ObservationCreate):
        obs = Observation(**data.dict())
        self.db.add(obs)
        await self.db.commit()
        await self.db.refresh(obs)
        return obs