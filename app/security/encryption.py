import logging
import base64
from cryptography.fernet import Fernet
from app.utils.config import settings

logger = logging.getLogger(__name__)

class SymmetricDataEncryptor:
    """Implements AES-256 Fernet symmetric cryptography for protecting stored database credentials."""
    def __init__(self):
        # Derive key or create dynamic secret key
        # Fernet requires 32 urlsafe base64-encoded bytes
        raw_key = settings.SECRET_KEY[:32].encode("utf-8")
        encoded_key = base64.urlsafe_b64encode(raw_key.ljust(32, b"0"))
        self._cipher = Fernet(encoded_key)
        logger.info("Symmetric encryption engine initialized successfully.")

    def encrypt_string(self, text: str) -> str:
        """Encrypt plain text to secure cipher token string."""
        cipher_bytes = self._cipher.encrypt(text.encode("utf-8"))
        return cipher_bytes.decode("utf-8")

    def decrypt_string(self, cipher_text: str) -> str:
        """Decrypt cipher token string back to plain text."""
        plain_bytes = self._cipher.decrypt(cipher_text.encode("utf-8"))
        return plain_bytes.decode("utf-8")

data_encryptor = SymmetricDataEncryptor()
