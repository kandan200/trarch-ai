# services/lab_order_service.py
from repository.orders.lab_order import LabOrderRepository
from schema.orders.lab_order import LabOrderCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy

class LabOrderService:
    def __init__(self, db: AsyncSession):
        self.repo = LabOrderRepository(db)
        self.db = db

    async def create_lab_order(self, data: LabOrderCreate):
        order = await self.repo.create(data)
        fhir_json = {
            "resourceType": "ServiceRequest",
            "id": str(order.id),
            "status": order.status,
            "code": {"text": order.test_name},
            "subject": {"reference": f"Patient/{order.patient_id}"},
            "requester": {"reference": f"Practitioner/{order.practitioner_id}"}
        }
        await save_fhir_copy(self.db, "ServiceRequest", str(order.id), "lab_order", order.id, fhir_json)
        return order
    
    async def list_orders(self):
        return await self.repo.get_all()

    async def get_order(self, order_id):
        return await self.repo.get(order_id)