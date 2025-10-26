# services/medication_order_service.py
from repository.orders.medication_order import MedicationOrderRepository
from schema.orders.medication_order import MedicationOrderCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime

class MedicationOrderService:
    def __init__(self, db: AsyncSession):
        self.repo = MedicationOrderRepository(db)
        self.db = db

    async def create_medication_order(self, data: MedicationOrderCreate):
        order = await self.repo.create(data)
        fhir_json = {
            "resourceType": "MedicationRequest",
            "id": str(order.id),
            "status": order.status,
            "medicationCodeableConcept": {"text": order.medication_name},
            "subject": {"reference": f"Patient/{order.patient_id}"},
            "dosageInstruction": [{"text": order.dose}],
        }
        await save_fhir_copy(self.db, "MedicationRequest", str(order.id), "medication_order", order.id, fhir_json, datetime.utcnow)
        return order
    
    async def list_orders(self):
        return await self.repo.get_all()

    async def get_order(self, order_id):
        return await self.repo.get(order_id)