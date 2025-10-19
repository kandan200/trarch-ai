from schema.orders.medication_order import MedicationOrderCreate
from models.orders.medication_order import MedicationOrder
from repository.base_repo import BaseRepository
class MedicationOrderRepository(BaseRepository):
    model = MedicationOrder

    async def create(self, data: MedicationOrderCreate):
        order = MedicationOrder(**data.dict())
        self.db.add(order)
        await self.db.commit()
        await self.db.refresh(order)
        return order