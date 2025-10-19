# services/allergy_service.py
from repository.clinical.allergy import AllergyRepository
from schema.clinical.allergy import AllergyCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy


class AllergyService:
    def __init__(self, db: AsyncSession):
        self.repo = AllergyRepository(db)
        self.db = db

    async def create_allergy(self, data: AllergyCreate):
        allergy = await self.repo.create(data)

        # Map to FHIR AllergyIntolerance
        fhir_json = {
            "resourceType": "AllergyIntolerance",
            "id": str(allergy.id),
            "clinicalStatus": {"text": allergy.clinical_status},
            "verificationStatus": {"text": allergy.verification_status},
            "code": {"text": allergy.allergen},
            "patient": {"reference": f"Patient/{allergy.patient_id}"},
            "reaction": [{"manifestation": [{"text": allergy.reaction}]}]
            if allergy.reaction
            else [],
        }

        await save_fhir_copy(
            self.db,
            "AllergyIntolerance",
            str(allergy.id),
            "allergy",
            allergy.id,
            fhir_json,
        )
        return allergy

    async def list_allergies(self):
        return await self.repo.get_all()

    async def get_allergy(self, allergy_id):
        return await self.repo.get(allergy_id)