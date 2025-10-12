from sqlalchemy.orm import Session
import models

def create_patient(db: Session, patient_data: dict):
    patient = models.Patient(**patient_data)
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

def get_patient(db: Session, patient_id: str):
    return db.query(models.Patient).filter(models.Patient.id == patient_id).first()

def create_lab_result(db: Session, lab_data: dict):
    lab = models.LabResult(**lab_data)
    db.add(lab)
    db.commit()
    db.refresh(lab)
    return lab