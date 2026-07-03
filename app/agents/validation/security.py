import logging
import re

logger = logging.getLogger(__name__)

def scan_for_vulnerabilities(code: str) -> bool:
    """Scan generated scripts for security vulnerabilities (e.g. hardcoded secrets, injection, eval)."""
    logger.info("Validation tool checking security patterns...")
    # Return True if issues found, False if safe
    patterns = [r"eval\(", r"exec\(", r"os\.system\(", r"secret_key\s*=\s*['\"].*['\"]"]
    for pattern in patterns:
        if re.search(pattern, code, re.IGNORECASE):
            logger.warning(f"Vulnerability match found for pattern: '{pattern}'")
            return True
    return False
