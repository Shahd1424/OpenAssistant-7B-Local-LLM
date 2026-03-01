from fastapi import APIRouter
from pydantic import BaseModel
from services.symptom_reasoning import explain_symptoms
from services.lab_explanation import explain_lab
from services.next_steps import suggest_next_steps

router = APIRouter()

class SymptomRequest(BaseModel):
    symptoms: str

class LabRequest(BaseModel):
    lab_result: str

class NextStepsRequest(BaseModel):
    symptoms: str

@router.post("/reasoning/symptoms")
async def reasoning_symptoms(req: SymptomRequest):
    return {"prompt": req.symptoms, "response": explain_symptoms(req.symptoms)}

@router.post("/reasoning/labs")
async def reasoning_labs(req: LabRequest):
    return {"prompt": req.lab_result, "response": explain_lab(req.lab_result)}

@router.post("/reasoning/full")
async def reasoning_full(req: NextStepsRequest):
    return {"prompt": req.symptoms, "response": suggest_next_steps(req.symptoms)}