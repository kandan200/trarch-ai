from schema.report.lab_result import LabResultCreate
from models.report.lab_result import LabResult
from repository.base_repo import BaseRepository
class LabResultRepository(BaseRepository):
    model = LabResult

    async def create(self, data: LabResultCreate):
        result = LabResult(**data.dict())
        self.db.add(result)
        await self.db.commit()
        await self.db.refresh(result)
        return result