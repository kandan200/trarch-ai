# repositories.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
import uuid

class BaseRepository:
    model = None

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get(self, id: uuid.UUID):
        result = await self.db.execute(select(self.model).where(self.model.id == id))
        return result.scalar_one_or_none()

    async def get_all(self, limit: int = 100):
        result = await self.db.execute(select(self.model).limit(limit))
        return result.scalars().all()

    async def delete(self, id: uuid.UUID):
        await self.db.execute(delete(self.model).where(self.model.id == id))
        await self.db.commit()
        return {"deleted": True}
