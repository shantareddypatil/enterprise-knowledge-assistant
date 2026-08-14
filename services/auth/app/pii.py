import re


PII_PATTERNS = {
    "[EMAIL]": r"\b[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
    "[PHONE]": r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b",
    "[SSN]": r"\b\d{3}-\d{2}-\d{4}\b",
}


def mask_pii(text: str) -> str:
    for label, pattern in PII_PATTERNS.items():
        text = re.sub(pattern, label, text)
    return text

