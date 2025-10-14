from sqlalchemy import (
    Column, String, JSON, TIMESTAMP
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database import Base

class FHIRResource(Base):
    __tablename__ = "fhir_resource"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    resource_type = Column(String(64), nullable=False)
    resource_id = Column(String(128))
    source_table = Column(String(64))
    source_record_id = Column(UUID(as_uuid=True))
    fhir_json = Column(JSON)
    created_at = Column(TIMESTAMP)