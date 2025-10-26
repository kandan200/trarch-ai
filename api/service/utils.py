# services.py
from models.fhir.fhir_resource import FHIRResource
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from datetime import datetime
from repository.fhir.fhir_resource import FHIRResourceRepository
from datetime import datetime

async def save_fhir_copy(db: AsyncSession, resource_type: str, resource_id: str, source_table: str, source_record_id: uuid.UUID, fhir_json: dict, last_updated_at: datetime):
    fhir_entry = FHIRResource(
        resource_type=resource_type,
        resource_id=resource_id,
        source_table=source_table,
        source_record_id=source_record_id,
        fhir_json=fhir_json,
        created_at=datetime.utcnow(),
        last_updated_at=last_updated_at
    )
    repo = FHIRResourceRepository(db)
    repo.create(data=fhir_entry)
