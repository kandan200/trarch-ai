from repository.clinical.patient import PatientRepository
from schema.clinical.patient import PatientCreate
from sqlalchemy.ext.asyncio import AsyncSession
from service.utils import save_fhir_copy
from datetime import datetime


class PatientService:
    def __init__(self, db: AsyncSession):
        self.repo = PatientRepository(db)
        self.db = db

    async def create_patient(self, data: PatientCreate):
        patient = await self.repo.create(data)

        # Construct FHIR-compliant JSON
        fhir_json = {
            "resourceType": "Patient",
            "id": str(patient.id),
            "name": [{"text": f"{patient.name}"}],
            "gender": patient.gender,
            "birthDate": str(patient.birth_date) if patient.birth_date else None,
            "address": [{"text": patient.address}],
            "telecom": [{"system": "phone", "value": patient.telecom}],
        }

        await save_fhir_copy(
            self.db,
            "Patient",
            patient.id,   #placeHolder
            "patient",
            patient.id,
            fhir_json,
            datetime.utcnow
        )
        return patient

    async def list_patients(self):
        return await self.repo.get_all()

    async def get_patient(self, patient_id):
        return await self.repo.get(patient_id)