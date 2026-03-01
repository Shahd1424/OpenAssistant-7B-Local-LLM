from core.llm_client import LocalLLM
from core.prompts import LAB_PROMPT
from core.guardrails import validate_output, inject_disclaimer

llm = LocalLLM()

def explain_lab(lab_result: str):
    prompt = LAB_PROMPT.format(lab_result)
    response = llm.generate_response(prompt)
    response = validate_output(response)
    return inject_disclaimer(response)