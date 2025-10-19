from fastapi import FastAPI
from routes.clinical import condition, observation
from routes import (
    observation, condition, practitioner, allergy, patient, encounter,
    fhir_resources, provenance_event, ingestion_attachment, ingestion_document,
    ingestion_imaging_report, ingestion_laboratory_report, ingestion_medication_report,
    ingestion_outpatient_report, ingestion_output, ingestion_process, lab_order,
    medication_order, procedure_order, diagnostic_report, imaging_report,
    lab_result, procedure_report, report_attachment
)

app = FastAPI(title="Medical Record Transformation API")

for r in [
    observation.router, condition.router, practitioner.router, allergy.router,
    patient.router, encounter.router, fhir_resources.router, provenance_event.router,
    ingestion_attachment.router, ingestion_document.router, ingestion_imaging_report.router,
    ingestion_laboratory_report.router, ingestion_medication_report.router, ingestion_outpatient_report.router,
    ingestion_output.router, ingestion_process.router, lab_order.router, medication_order.router,
    procedure_order.router, diagnostic_report.router, imaging_report.router,
    lab_result.router, procedure_report.router, report_attachment.router,
]:
    app.include_router(r)

app = FastAPI(title="Medical Record Transformation API")

app.include_router(condition.router)
app.include_router(observation.router)

@app.get("/")
def root():
    return {"message": "Medical Record Transformation API is running"}