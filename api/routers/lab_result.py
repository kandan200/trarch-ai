from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud

router = APIRouter(prefix="/lab_results", tags=["Lab Results"])

@router.post("/")
def create_lab_result(lab: dict, db: Session = Depends(get_db)):
    return crud.create_lab_result(db, lab)