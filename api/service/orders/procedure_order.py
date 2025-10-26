# services/procedure_order_service.py
from repository.orders.procedure_order import ProcedureOrderRepository
from schema.orders.procedure_order import ProcedureOrderCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class ProcedureOrderService:
    def __init__(self, db: AsyncSession):
        self.repo = ProcedureOrderRepository(db)
        self.db = db

    async def create_procedure_order(self, data: ProcedureOrderCreate):
        order = await self.repo.create(data)
        fhir_json = {
            "resourceType": "ServiceRequest",
            "id": str(order.id),
            "status": order.status,
            "code": {"text": order.procedure_code},
            "subject": {"reference": f"Patient/{order.patient_id}"},
        }
        await save_fhir_copy(self.db, "ServiceRequest", str(order.id), "procedure_order", order.id, fhir_json, datetime.utcnow)
        return order
    
    async def list_orders(self):
        return await self.repo.get_all()

    async def get_order(self, order_id):
        return await self.repo.get(order_id)