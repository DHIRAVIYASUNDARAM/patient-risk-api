from fastapi import FastAPI
from app.schemas.patient import PatientInput
from app.services.risk_service import compute_risk

app = FastAPI(
    title="Patient Risk Scoring API",
    description="Predicts patient risk score using cosine similarity against a reference dataset.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Patient Risk Scoring API is running."}


@app.post("/predict")
def predict(patient: PatientInput):
    result = compute_risk(patient)
    return result
