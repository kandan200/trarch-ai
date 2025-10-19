from sqlalchemy import (
    Column, String, Text, JSON, TIMESTAMP, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from database import Base

class ProcedureReport(Base):
    __tablename__ = "procedure_report"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    procedure_order_id = Column(UUID(as_uuid=True), ForeignKey("procedure_order.id"))
    performed_datetime = Column(TIMESTAMP)
    outcome_text = Column(Text)
    outcome_code = Column(String(64))
    provenance = Column(JSON)
    fhir_path = Column(Text, default="Observation")
    created_at = Column(TIMESTAMP)