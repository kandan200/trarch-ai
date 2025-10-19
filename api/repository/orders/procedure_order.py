from schema.orders.procedure_order import ProcedureOrderCreate
from models.orders.procedure_order import ProcedureOrder
from repository.base_repo import BaseRepository
class ProcedureOrderRepository(BaseRepository):
    model = ProcedureOrder

    async def create(self, data: ProcedureOrderCreate):
        order = ProcedureOrder(**data.dict())
        self.db.add(order)
        await self.db.commit()
        await self.db.refresh(order)
        return order