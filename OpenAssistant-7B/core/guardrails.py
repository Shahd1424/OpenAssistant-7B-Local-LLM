def validate_output(text: str):
    disallowed_keywords = ["diagnosis", "treatment", "prescription", "emergency"]
    for word in disallowed_keywords:
        text = text.replace(word, "[REDACTED]")
    return text

def inject_disclaimer(text: str):
    disclaimer = "\n\nThis information is for educational purposes only and not medical advice."
    return text + disclaimer