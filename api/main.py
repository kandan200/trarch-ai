from fastapi import FastAPI
from routers import patient, lab_result

app = FastAPI(title="Medical Record Transformation API")

app.include_router(patient.router)
app.include_router(lab_result.router)

@app.get("/")
def root():
    return {"message": "Medical Record Transformation API is running"}