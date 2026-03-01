import os

MODEL_PATH = os.getenv("MODEL_PATH", "models/OpenAssistant-7B")
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 150))