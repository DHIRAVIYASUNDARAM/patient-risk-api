from pydantic import BaseModel, Field


class PatientInput(BaseModel):
    age: float = Field(..., gt=0, lt=120, description="Patient age (must be between 0 and 120)")
    bp: float = Field(..., gt=0, description="Blood pressure (must be greater than 0)")
    chol: float = Field(..., gt=0, description="Cholesterol level (must be greater than 0)")
