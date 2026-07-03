import re

def validate_email_format(email: str) -> bool:
    """Verifies that an email aligns with basic standards."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))

def validate_alphanumeric_dashed(text: str) -> bool:
    """Verifies a string contains only alphanumeric or dashes (ideal for IDs)."""
    pattern = r"^[\w-]+$"
    return bool(re.match(pattern, text))
