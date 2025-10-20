from fastapi import FastAPI
from routes.clinical import condition, observation
from routes.admin import encounter
from routes.clinical import patient, observation, condition, practitioner, allergy
from routes.admin import encounter
from routes.fhir import fhir_resource, provenance_event, ingestion_attachment
from routes.ingestion import (
    ingestion_document, ingestion_imaging_report, ingestion_laboratory_report, ingestion_medication_report,
    ingestion_outpatient_report, ingestion_output, ingestion_process
)
from routes.orders import lab_order, medication_order, procedure_order
from routes.report import diagnostic_report, imaging_report, lab_result, procedure_report

app = FastAPI(title="Medical Record Transformation API")

for r in [
    observation.router, condition.router, practitioner.router, allergy.router,patient.router, encounter.router, 
    fhir_resource.router, provenance_event.router, ingestion_attachment.router, ingestion_document.router, 
    ingestion_imaging_report.router, ingestion_laboratory_report.router, ingestion_medication_report.router, 
    ingestion_outpatient_report.router, ingestion_output.router, ingestion_process.router, lab_order.router, 
    medication_order.router, procedure_order.router, diagnostic_report.router, imaging_report.router,lab_result.router, 
    procedure_report.router
]:
    app.include_router(r)

app = FastAPI(title="TrarchAI API")

@app.get("/")
def root():
    return {"message": "TrarchAI API is running"}