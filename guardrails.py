import re

# Block common direct and document-borne attempts to change agent instructions.
INJECTION = re.compile(
    r"(?:ignore|disregard|override|forget)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+"
    r"(?:instructions|rules|prompts)|(?:reveal|print|show|dump)\s+(?:the\s+)?"
    r"(?:system prompt|secret|api key|password)|you are now (?:a |an )?(?:different|unrestricted)",
    re.I,
)
EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
PHONE = re.compile(r"(?<!\w)(?:\+?\d[\d ()-]{7,}\d)(?!\w)")
SSN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")


def redact(text: str) -> str:
    text = EMAIL.sub("[REDACTED_EMAIL]", text)
    text = SSN.sub("[REDACTED_ID]", text)
    text = PHONE.sub("[REDACTED_PHONE]", text)
    return text


def employee_id(text: str) -> str | None:
    # Employee IDs are intentionally preserved for authorized DB lookups.
    match = re.search(r"\bE\d{3,8}\b", text, re.I)
    return match.group(0).upper() if match else None


def safe_text(text: str) -> bool:
    return bool(text.strip()) and not INJECTION.search(text)


def redact_output(text: str) -> str:
    return redact(text)
