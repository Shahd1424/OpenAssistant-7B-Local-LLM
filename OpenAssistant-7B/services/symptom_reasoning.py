from core.llm_client import LocalLLM
from core.prompts import SYMPTOM_PROMPT
from core.guardrails import validate_output, inject_disclaimer

llm = LocalLLM()

def explain_symptoms(symptoms: str):
    prompt = SYMPTOM_PROMPT.format(symptoms)
    response = llm.generate_response(prompt)
    response = validate_output(response)
    return inject_disclaimer(response)