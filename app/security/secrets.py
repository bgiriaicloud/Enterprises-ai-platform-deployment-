import logging
import os
from typing import str

logger = logging.getLogger(__name__)

class SecretsVaultClient:
    """Simulates interactions with HashiCorp Vault / AWS Secrets Manager to retrieve keys securely."""
    def __init__(self):
        logger.info("Connected to enterprise secret vault.")

    def get_secret(self, key: str, fallback_value: str = "") -> str:
        """Resolve secret keys, falling back to local environment variables."""
        val = os.environ.get(key)
        if val:
            logger.debug(f"Resolved secret parameter '{key}' from environment.")
            return val
        logger.warning(f"Secret parameter '{key}' not set in Vault or Environment. Using default fallback.")
        return fallback_value

secrets_vault = SecretsVaultClient()
