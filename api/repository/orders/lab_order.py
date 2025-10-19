from schema.orders.lab_order import LabOrderCreate
from models.orders.lab_order import LabOrder
from repository.base_repo import BaseRepository
class LabOrderRepository(BaseRepository):
    model = LabOrder

    async def create(self, data: LabOrderCreate):
        order = LabOrder(**data.dict())
        self.db.add(order)
        await self.db.commit()
        await self.db.refresh(order)
        return order