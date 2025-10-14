from sqlalchemy import (
    Column, String, Text, JSON, TIMESTAMP
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base

class ProcedureOrder(Base):
    __tablename__ = "procedure_order"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(String(128), unique=True)
    patient_id = Column(String(128))
    encounter_id = Column(String(128))
    procedure_code = Column(String(64))
    procedure_text = Column(Text)
    requested_datetime = Column(TIMESTAMP)
    status = Column(String(32), default="requested")
    provenance = Column(JSON)
    fhir_path = Column(Text, default="ServiceRequest")
    created_at = Column(TIMESTAMP)