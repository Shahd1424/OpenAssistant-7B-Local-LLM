from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from core.config import MODEL_PATH, TEMPERATURE, MAX_TOKENS

class LocalLLM:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
        self.model = AutoModelForCausalLM.from_pretrained(MODEL_PATH, device_map="auto")
        self.temperature = TEMPERATURE
        self.max_tokens = MAX_TOKENS

    def generate_response(self, prompt: str, context: dict = None):
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
        outputs = self.model.generate(
            **inputs,
            max_new_tokens=self.max_tokens,
            temperature=self.temperature
        )
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)