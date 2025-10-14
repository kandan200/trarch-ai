# api/crud.py (append these at the bottom)

from models import Document, ExtractedNote, LabResult, MedicationOrder, Allergy
import uuid

def create_extracted_note(db, document_id, patient_id, encounter_id, section_json, model_version):
    note = ExtractedNote(
        document_id=document_id,
        patient_id=patient_id,
        encounter_id=encounter_id,
        section="full_note",
        extracted_json=section_json,
        model_version=model_version,
    )
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def create_lab_results(db, lab_items, patient_id, encounter_id, extracted_note_id):
    created = []
    for item in lab_items:
        result = LabResult(
            id=uuid.uuid4(),
            extracted_note_id=extracted_note_id,
            patient_id=patient_id,
            encounter_id=encounter_id,
            test_name=item.test_name,
            loinc_code=item.loinc_code,
            result_value=item.result_value,
            result_text=item.result_text,
            unit=item.unit,
            reference_range=item.reference_range,
            abnormal_flag=item.abnormal_flag,
            specimen_datetime=item.specimen_datetime,
        )
        db.add(result)
        created.append(result)
    db.commit()
    return created

def create_medications(db, meds, patient_id, encounter_id, extracted_note_id):
    created = []
    for med in meds:
        med_order = MedicationOrder(
            id=uuid.uuid4(),
            extracted_note_id=extracted_note_id,
            patient_id=patient_id,
            encounter_id=encounter_id,
            medication_name=med.medication_name,
            dose=med.dose,
            route=med.route,
            frequency=med.frequency,
            start_date=med.start_date,
            end_date=med.end_date,
            status=med.status,
        )
        db.add(med_order)
        created.append(med_order)
    db.commit()
    return created

def create_allergies(db, allergies, patient_id, extracted_note_id):
    created = []
    for al in allergies:
        allergy = Allergy(
            id=uuid.uuid4(),
            extracted_note_id=extracted_note_id,
            patient_id=patient_id,
            substance=al.substance,
            reaction=al.reaction,
            severity=al.severity,
            status=al.status,
        )
        db.add(allergy)
        created.append(allergy)
    db.commit()
    return created