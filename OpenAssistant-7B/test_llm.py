from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_path = "models/OpenAssistant-7B"

tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path, device_map="auto")

prompt = "Explain mild headache symptoms."

inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

outputs = model.generate(**inputs, max_new_tokens=150, temperature=0.7)

response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(">>>", prompt)
print(response)