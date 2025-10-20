from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from service.report.report_attachment import ReportAttachmentService
from schema.report.report_attachment import ReportAttachmentCreate, ReportAttachmentRead
import uuid

router = APIRouter(prefix="/api", tags=["Reports"])

@router.post("/report-attachment", response_model=ReportAttachmentRead)
async def create_report_attachment(payload: ReportAttachmentCreate, db: AsyncSession = Depends(get_db)):
    service = ReportAttachmentService(db)
    return await service.create_report_attachment(payload)

@router.get("/report-attachment/{id}", response_model=ReportAttachmentRead)
async def get_report_attachment(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ReportAttachmentService(db)
    result = await service.get_attachment(id)
    if not result:
        raise HTTPException(status_code=404, detail="Report attachment not found")
    return result

@router.get("/report-attachment", response_model=list[ReportAttachmentRead])
async def list_report_attachments(db: AsyncSession = Depends(get_db)):
    service = ReportAttachmentService(db)
    return await service.list_attachments()

@router.delete("/report-attachment/{id}")
async def delete_report_attachment(id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    service = ReportAttachmentService(db)
    return await service.repo.delete(id)