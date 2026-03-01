from pydantic import BaseModel

class SymptomSchema(BaseModel):
    symptoms: str

class LabSchema(BaseModel):
    lab_result: str

class NextStepsSchema(BaseModel):
    symptoms: str